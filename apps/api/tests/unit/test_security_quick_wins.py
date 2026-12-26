"""Tests for chatbot security quick wins.

Covers:
  1. Schema input caps (question, history length, turn content, session_id, project_slug).
  2. LLMClient explicit timeout and max_tokens enforcement.
  3. Sliding-window rate limiter on chat endpoints (429 RATE_LIMITED + Retry-After).
  4. Restricted CORS methods and headers on FastAPI app.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import ValidationError

from backend.api.errors import register_exception_handlers
from backend.api.rate_limit import SlidingWindowRateLimiter
from backend.api.routes.chat import _get_chat_rate_limiter, _get_chat_service
from backend.api.routes.chat import router as chat_router
from backend.api.schemas import (
    MAX_HISTORY_CONTENT_LENGTH,
    MAX_HISTORY_TURNS,
    MAX_PROJECT_SLUG_LENGTH,
    MAX_QUESTION_LENGTH,
    MAX_SESSION_ID_LENGTH,
    ChatRequest,
    ChatTurn,
    ProjectsChatRequest,
)
from backend.rag.llm_client import LLMClient
from backend.rag.vector_store import VectorStore
from backend.services.chat_service import ChatService

# ---------------------------------------------------------------------------
# 1. Schema validation limits
# ---------------------------------------------------------------------------


class TestChatSchemaLimits:
    """Pydantic schemas enforce upper bounds on user-controlled fields."""

    def test_chat_request_accepts_question_at_max_length(self):
        req = ChatRequest(question="a" * MAX_QUESTION_LENGTH)
        assert len(req.question) == MAX_QUESTION_LENGTH

    def test_chat_request_rejects_question_over_max_length(self):
        with pytest.raises(ValidationError):
            ChatRequest(question="a" * (MAX_QUESTION_LENGTH + 1))

    def test_projects_chat_request_rejects_question_over_max_length(self):
        with pytest.raises(ValidationError):
            ProjectsChatRequest(question="a" * (MAX_QUESTION_LENGTH + 1))

    def test_chat_turn_rejects_content_over_max_length(self):
        with pytest.raises(ValidationError):
            ChatTurn(role="user", content="x" * (MAX_HISTORY_CONTENT_LENGTH + 1))

    def test_projects_chat_request_rejects_history_over_max_turns(self):
        turns = [ChatTurn(role="user", content="hi") for _ in range(MAX_HISTORY_TURNS + 1)]
        with pytest.raises(ValidationError):
            ProjectsChatRequest(question="hola", history=turns)

    def test_projects_chat_request_rejects_session_id_over_max_length(self):
        with pytest.raises(ValidationError):
            ProjectsChatRequest(question="hola", session_id="s" * (MAX_SESSION_ID_LENGTH + 1))

    def test_projects_chat_request_rejects_invalid_project_slug(self):
        with pytest.raises(ValidationError):
            ProjectsChatRequest(question="hola", project_slug="../etc/passwd")

    def test_projects_chat_request_rejects_project_slug_over_max_length(self):
        with pytest.raises(ValidationError):
            ProjectsChatRequest(question="hola", project_slug="p" * (MAX_PROJECT_SLUG_LENGTH + 1))

    def test_projects_chat_request_accepts_valid_project_slug(self):
        req = ProjectsChatRequest(question="hola", project_slug="proj-data-pipeline")
        assert req.project_slug == "proj-data-pipeline"


# ---------------------------------------------------------------------------
# 2. LLMClient timeout and max_tokens
# ---------------------------------------------------------------------------


class TestLLMClientLimits:
    """LLMClient enforces explicit timeout and max_tokens."""

    def test_stream_chat_passes_default_max_tokens_and_timeout(self):
        mock_instance = MagicMock()
        mock_instance.chat.completions.create.return_value = [
            MagicMock(choices=[MagicMock(delta=MagicMock(content="ok"))])
        ]
        mock_openai_cls = MagicMock(return_value=mock_instance)

        with patch("openai.OpenAI", mock_openai_cls):
            client = LLMClient(
                base_url="https://api.example.com/v1",
                api_key="test-key",
                model="test-model",
                default_max_tokens=256,
                timeout=15.0,
            )
            tokens = list(client.stream_chat("sys", "usr"))

        assert tokens == ["ok"]
        mock_openai_cls.assert_called_once_with(
            base_url="https://api.example.com/v1",
            api_key="test-key",
            timeout=15.0,
        )
        mock_instance.chat.completions.create.assert_called_once_with(
            model="test-model",
            messages=[
                {"role": "system", "content": "sys"},
                {"role": "user", "content": "usr"},
            ],
            stream=True,
            max_tokens=256,
        )


# ---------------------------------------------------------------------------
# 3. Rate limiting on chat endpoints
# ---------------------------------------------------------------------------


class _FakeLLM:
    def stream_chat(self, system: str, user: str) -> Iterator[str]:
        yield "ok"


class _FakeRetriever:
    def __init__(self, store: VectorStore):
        self._store = store

    def retrieve(self, question: str, collection: str, **kwargs):
        return []


def _make_rate_limited_app(tmp_path: Path, max_requests: int = 2) -> TestClient:
    app = FastAPI()
    register_exception_handlers(app)
    store = VectorStore(str(tmp_path))
    service = ChatService(retriever=_FakeRetriever(store), llm=_FakeLLM())
    limiter = SlidingWindowRateLimiter(max_requests=max_requests, window_seconds=60)
    app.state.chat_service = service
    app.state.chat_rate_limiter = limiter
    app.dependency_overrides[_get_chat_service] = lambda: service
    app.dependency_overrides[_get_chat_rate_limiter] = lambda: limiter
    app.include_router(chat_router)
    return TestClient(app, raise_server_exceptions=False)


class TestChatRateLimiting:
    """Rate limiter blocks excess requests with 429 RATE_LIMITED."""

    def test_exceeding_limit_returns_429_with_retry_after(self, tmp_path: Path):
        client = _make_rate_limited_app(tmp_path, max_requests=2)

        r1 = client.post("/api/chat/stream", json={"question": "q1"})
        r2 = client.post("/api/chat/stream", json={"question": "q2"})
        r3 = client.post("/api/chat/stream", json={"question": "q3"})

        assert r1.status_code == 200
        assert r2.status_code == 200
        assert r3.status_code == 429
        assert r3.json()["error"] == "RATE_LIMITED"
        assert "retry-after" in {k.lower() for k in r3.headers}

    def test_limiter_resets_after_window(self):
        now = [1000.0]
        limiter = SlidingWindowRateLimiter(max_requests=1, window_seconds=10, clock=lambda: now[0])

        allowed1, retry1 = limiter.allow("1.2.3.4")
        allowed2, retry2 = limiter.allow("1.2.3.4")
        now[0] = 1011.0
        allowed3, retry3 = limiter.allow("1.2.3.4")

        assert (allowed1, retry1) == (True, 0)
        assert allowed2 is False
        assert retry2 >= 1
        assert (allowed3, retry3) == (True, 0)


# ---------------------------------------------------------------------------
# 4. CORS restrictions
# ---------------------------------------------------------------------------


class TestMainCorsRestrictions:
    """CORSMiddleware does not allow wildcard methods or headers."""

    def test_cors_middleware_restricts_methods_and_headers(self):
        from backend.main import app

        cors_middlewares = [m for m in app.user_middleware if m.cls.__name__ == "CORSMiddleware"]
        assert len(cors_middlewares) == 1
        kwargs = cors_middlewares[0].kwargs
        assert kwargs["allow_methods"] == ["GET", "POST", "OPTIONS"]
        assert kwargs["allow_headers"] == ["Content-Type"]


# ---------------------------------------------------------------------------
# 5. Admin & debug route protections
# ---------------------------------------------------------------------------


class TestAdminAndDebugGuards:
    """debug routes disabled by default; /api/ingest fails closed without ADMIN_API_KEY."""

    def test_debug_routes_not_mounted_by_default(self):
        from backend.main import app

        paths = {route.path for route in app.routes if hasattr(route, "path")}
        assert "/api/_debug/retrieve" not in paths
        assert "/api/_debug/prompt" not in paths

    def test_ingest_disabled_when_admin_key_unset(self, tmp_path: Path, monkeypatch):
        from backend.api.routes.ingest import _get_ingest_service
        from backend.api.routes.ingest import router as ingest_router

        monkeypatch.delenv("ADMIN_API_KEY", raising=False)
        monkeypatch.setenv("DATA_DIR", str(tmp_path))

        app = FastAPI()
        register_exception_handlers(app)
        app.dependency_overrides[_get_ingest_service] = lambda: MagicMock()
        app.include_router(ingest_router)
        client = TestClient(app, raise_server_exceptions=False)

        response = client.post("/api/ingest", json={"file_path": str(tmp_path / "doc.md")})
        assert response.status_code == 403
        assert response.json()["error"] == "INGEST_DISABLED"

    def test_ingest_rejects_wrong_admin_key(self, tmp_path: Path, monkeypatch):
        from backend.api.routes.ingest import _get_ingest_service
        from backend.api.routes.ingest import router as ingest_router

        monkeypatch.setenv("ADMIN_API_KEY", "super-secret")
        monkeypatch.setenv("DATA_DIR", str(tmp_path))

        app = FastAPI()
        register_exception_handlers(app)
        app.dependency_overrides[_get_ingest_service] = lambda: MagicMock()
        app.include_router(ingest_router)
        client = TestClient(app, raise_server_exceptions=False)

        response = client.post(
            "/api/ingest",
            json={"file_path": str(tmp_path / "doc.md")},
            headers={"X-Admin-Key": "wrong-key"},
        )
        assert response.status_code == 401
        assert response.json()["error"] == "UNAUTHORIZED"
