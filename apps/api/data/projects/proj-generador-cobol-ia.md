---
slug: proj-generador-cobol-ia
title_es: Generador COBOL IA (Multi-Agente)
title_en: AI COBOL Generator (Multi-Agent)
year: 2026
role_es: AI Engineer / Arquitecto y Desarrollador Principal
role_en: AI Engineer / Lead Architect & Developer
client: Side project — open source
tags:
  - python
  - langchain
  - langgraph
  - cobol
  - ai-agents
  - gemini
  - llm
stack_es:
  - Python 3.11+
  - LangChain + LangGraph
  - Gemini (OpenAI / Anthropic opcional)
  - COBOL
  - pytest + pre-commit + GitHub Actions
stack_en:
  - Python 3.11+
  - LangChain + LangGraph
  - Gemini (optional OpenAI / Anthropic)
  - COBOL
  - pytest + pre-commit + GitHub Actions
summary_es: "Herramienta multi-agente en Python con LangChain y LangGraph para generar, modificar y documentar código COBOL empresarial a partir de lenguaje natural, incorporando análisis de impacto y ciclo de autocorrección."
summary_en: "Multi-agent Python tool built with LangChain and LangGraph to generate, modify, and document enterprise COBOL code from natural language, featuring impact analysis and a self-correction loop."
impact_es:
  - "Arquitectura multi-agente orquestada con LangGraph: Agente Planificador, Agente Codificador y Agente Documentador"
  - "Modo creación y modo modificación sobre código COBOL legacy con análisis de impacto y preservación de estructura"
  - "Ciclo automático de validación y autocorrección (validators/mock_validator.py extensible a mainframe_validator.py)"
  - "Generación automática de cabeceras empresariales COBOL, extracción de PROGRAM-ID y exportación a archivos .cbl UTF-8"
  - "Suite de 72 pruebas automatizadas con 95% de cobertura reportada y hooks pre-commit"
impact_en:
  - "Multi-agent orchestration with LangGraph: Planner, Coder, and Documenter agents"
  - "Creation and modification modes for legacy COBOL code with impact analysis and structure preservation"
  - "Automated validation and self-correction loop (validators/mock_validator.py extensible to mainframe_validator.py)"
  - "Automated enterprise COBOL header generation, PROGRAM-ID extraction, and UTF-8 .cbl file export"
  - "Automated test suite with 72 passing tests, 95% reported coverage, and pre-commit hooks"
links:
  repo: https://github.com/Srozasc/generador-cobol-ia
  demo: null
  case_study: null
diagrams:
  - title: "Flujo Multi-Agente con LangGraph"
    src: "/diagrams/generador-cobol-ia.workflow.html"
    caption: "Orquestación en core/graph.py con los 4 modos de operación (generation, modification, correction, documentation), validación y ciclo de autocorrección."
---

# Generador COBOL IA

Herramienta CLI diseñada y construida en **Python 3.11+** con **LangChain** y **LangGraph** para asistir el desarrollo y mantenimiento de programas **COBOL** mediante agentes especializados con validación y autocorrección.

---

## Arquitectura multi-agente

### 1. Orquestación (`core/graph.py`)
- Grafo de estados en **LangGraph** que coordina la planificación, codificación, validación, autocorrección iterativa y documentación técnica.

### 2. Agentes especializados (`agents/`)
- **Planificador (`planner.py`):** traduce requerimientos en lenguaje natural a planes técnicos y detecta si la tarea es de creación o modificación (ejecutando análisis de impacto sobre programas existentes).
- **Codificador (`coder.py`):** genera o modifica programas COBOL respetando estándares y agregando cabeceras empresariales contextuales (sistema, subsistema, autor, fecha y objetivo).
- **Documentador (`documenter.py`):** produce documentación técnica estructurada del programa generado o modificado.

### 3. Validación y exportación (`validators/` + `run_prototype.py`)
- Capa de validación desacoplada (`mock_validator.py` para MVP y `mainframe_validator.py` para integración futura).
- Extracción automática de `PROGRAM-ID` y guardado en formato `.cbl` (UTF-8).
