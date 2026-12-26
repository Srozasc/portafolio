"""In-memory sliding-window rate limiter for public chat endpoints.

Zero external dependencies. Keyed by client IP (`request.client.host`).
State lives per instance on `app.state.chat_rate_limiter`, so tests get
isolated limiters automatically.
"""

from __future__ import annotations

import math
import threading
import time
from collections import deque
from collections.abc import Callable


class SlidingWindowRateLimiter:
    """Thread-safe sliding-window rate limiter keyed by an opaque string."""

    def __init__(
        self,
        max_requests: int = 15,
        window_seconds: float = 60.0,
        clock: Callable[[], float] | None = None,
    ) -> None:
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")
        self._max_requests = max_requests
        self._window_seconds = window_seconds
        self._clock = clock or time.monotonic
        self._lock = threading.Lock()
        self._hits: dict[str, deque[float]] = {}

    def allow(self, key: str) -> tuple[bool, int]:
        """Record a request for `key` if under the limit.

        Returns ``(allowed, retry_after_seconds)``. When ``allowed`` is
        False, ``retry_after_seconds`` is at least 1.
        """
        now = self._clock()
        cutoff = now - self._window_seconds

        with self._lock:
            bucket = self._hits.get(key)
            if bucket is None:
                bucket = deque()
                self._hits[key] = bucket

            while bucket and bucket[0] <= cutoff:
                bucket.popleft()

            if len(bucket) >= self._max_requests:
                retry_after = max(1, math.ceil(self._window_seconds - (now - bucket[0])))
                return False, retry_after

            bucket.append(now)
            return True, 0
