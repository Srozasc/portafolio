---
slug: proj-rag-bancario-cdet
title_es: Asistente RAG Bancario — Cartera Deteriorada (CDET)
title_en: Banking RAG Assistant — Impaired Portfolio (CDET)
year: 2025
role_es: Diseñador y Desarrollador AI / RAG
role_en: AI / RAG Designer & Developer
client: BCI (Prototipo)
tags:
  - rag
  - n8n
  - postgresql
  - pgvector
  - supabase
  - openai
  - fintech
stack_es:
  - n8n (workflows de ingesta, consulta y diagnóstico)
  - PostgreSQL + pgvector (Supabase)
  - OpenAI (embeddings 1536d + gpt-4o-mini)
  - SQL híbrido (búsqueda exacta por RUT + vectorial ivfflat)
  - HTML / JS (interfaz web de chat)
stack_en:
  - n8n (ingestion, query, and diagnostic workflows)
  - PostgreSQL + pgvector (Supabase)
  - OpenAI (1536d embeddings + gpt-4o-mini)
  - Hybrid SQL (exact RUT lookup + ivfflat vector search)
  - HTML / JS (web chat interface)
summary_es: "Prototipo de asistente RAG bancario diseñado y desarrollado para consultar en lenguaje natural y por RUT las reglas y estados de Cartera Deteriorada (CDET) en BCI, combinando búsqueda SQL exacta y búsqueda vectorial en pgvector orquestadas con n8n."
summary_en: "Banking RAG assistant prototype designed and built to query Impaired Portfolio (CDET) rules and customer statuses at BCI using natural language and RUT lookups, combining exact SQL queries and pgvector semantic search orchestrated via n8n."
impact_es:
  - "Diseño e implementación integral del flujo RAG híbrido: búsqueda exacta por RUT en clientes_raw combinada con búsqueda vectorial en documents_clients y documents_rules (pgvector, 1536 dimensiones)"
  - "Orquestación en n8n de pipelines de ingesta (Carga Rag), consulta conversacional con memoria en PostgreSQL, exportación a CSV y workflows de diagnóstico"
  - "Modelado de reglas de negocio bancarias (segmentos Individual y Grupal, LIR, Cartera Vencida, Crédito Renegociado, Curse bajo Mora y saldos IFRS)"
  - "Desarrollo de interfaz web de chat, diagrama de arquitectura y demo funcional"
impact_en:
  - "End-to-end design and implementation of a hybrid RAG pipeline: exact RUT lookup in clientes_raw combined with pgvector semantic search over documents_clients and documents_rules (1536 dimensions)"
  - "n8n orchestration for ingestion pipelines (Carga Rag), conversational query with PostgreSQL chat memory, CSV export, and diagnostic workflows"
  - "Modeling of banking risk rules (Individual and Group segments, LIR, Past-Due Portfolio, Renegotiated Credit, Lending under Arrears, and IFRS balances)"
  - "Built web chat interface, architecture diagram, and functional demo"
links:
  repo: null
  demo: null
  case_study: null
---

# Asistente RAG Bancario — Cartera Deteriorada (CDET)

Prototipo diseñado y desarrollado en 2025 para consultar de forma conversacional las reglas de entrada/salida y el estado de clientes en **Cartera Deteriorada (CDET)** dentro del contexto bancario (**BCI**), integrando datos estructurados y búsqueda semántica.

---

## Arquitectura del sistema

### 1. Base de datos híbrida (`PostgreSQL` + `pgvector` en Supabase)
- **Búsqueda semántica:** tablas `documents_clients` y `documents_rules` con embeddings `vector(1536)` e índices `ivfflat` (`vector_cosine_ops`).
- **Búsqueda exacta:** tabla estructurada `clientes_raw` indexada por `rut_cliente` para consultar operaciones, criterios de entrada/salida, fechas de mora, calificaciones de riesgo y saldos IFRS sin alucinaciones.

### 2. Orquestación en `n8n`
- **Ingesta (`Carga Rag`):** vectorización de reglas de negocio (`reglas_entrada_cartera.txt`), códigos de deterioro y registros de clientes desde CSV/Excel hacia Supabase y `clientes_raw`.
- **Consulta (`Consulta-cardet` / `Consulta-Unificada`):** webhook con extracción automática de RUT, memoria conversacional en PostgreSQL, AI Agent con OpenAI (`gpt-4o-mini`) y comandos de exportación a CSV.
- **Diagnóstico (`Diagnostico-Chat` / `Test-Simple-Chat`):** workflows dedicados para validar conectividad entre webhook, OpenAI y Supabase.
