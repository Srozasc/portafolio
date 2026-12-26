---
slug: proj-flashdrop
title_es: FlashDrop
title_en: FlashDrop
year: 2026
role_es: Team Leader & Backend / CI-CD Engineer
role_en: Team Leader & Backend / CI-CD Engineer
client: GessofDev
tags:
  - microservices
  - java
  - spring-boot
  - typescript
  - react
  - ci-cd
  - docker
  - postgresql
  - redis
  - prometheus
  - github-actions
stack_es:
  - Java 21 + Spring Boot 3 (arquitectura hexagonal)
  - Gradle (Kotlin DSL) + Maven (orders-service) + OpenAPI
  - Fastify 5 + TypeScript (API Gateway)
  - React 19 + Vite 8 + Tailwind CSS v4 (apps/web y apps/support-portal)
  - PostgreSQL 16 (5 bases aisladas) + SQLite (support-portal)
  - Redis 7 (caché / rate-limiting)
  - Prometheus + Grafana + Dozzle + Pino / Logback (shared-observability)
  - GitHub Actions (CI/CD por servicio con deploy reutilizable y rollback)
  - Docker multi-stage (Eclipse Temurin 21) + FloCI (ECS, RDS, Secrets Manager, S3)
stack_en:
  - Java 21 + Spring Boot 3 (hexagonal architecture)
  - Gradle (Kotlin DSL) + Maven (orders-service) + OpenAPI
  - Fastify 5 + TypeScript (API Gateway)
  - React 19 + Vite 8 + Tailwind CSS v4 (apps/web & apps/support-portal)
  - PostgreSQL 16 (5 isolated databases) + SQLite (support-portal)
  - Redis 7 (cache / rate-limiting)
  - Prometheus + Grafana + Dozzle + Pino / Logback (shared-observability)
  - GitHub Actions (per-service CI/CD with reusable deploy & rollback)
  - Multi-stage Docker (Eclipse Temurin 21) + FloCI (ECS, RDS, Secrets Manager, S3)
summary_es: "Plataforma de delivery migrada de monolito Node.js a 5 microservicios Spring Boot con arquitectura hexagonal, API Gateway Fastify/TypeScript y dos apps React 19 (web y portal de soporte OPS V1), con observabilidad Prometheus/Grafana y CI/CD con migraciones verificadas y rollback automático."
summary_en: "Delivery platform migrated from a Node.js monolith to 5 hexagonal Spring Boot microservices with a Fastify/TypeScript API Gateway and two React 19 apps (web & OPS V1 support portal), backed by Prometheus/Grafana observability and CI/CD with verified migrations and automatic rollback."
impact_es:
  - "Liderazgo técnico (Team Leader) en la migración de monolito Node.js hacia 5 microservicios hexagonales (auth, catalog, orders, delivery y reviews) con módulo shared-observability"
  - "Diseño e implementación de workflows CI/CD en GitHub Actions por servicio y app (incluyendo support-portal y deploy S3 de web) con workflow reutilizable deploy.yml"
  - "Deploy confiable por SHA exacto probado en CI, aplicación/verificación de migraciones en cada despliegue y rollback automático ante fallas de health check o esquema"
  - "Desarrollo de delivery-service y reviews-service (Java 21, Spring Boot 3, Gradle Kotlin DSL, OpenAPI) con bases PostgreSQL aisladas y least-privilege"
  - "Estandarización de builds Docker multi-stage, observabilidad (Prometheus, Grafana, Dozzle, X-Request-Id) y operación sobre FloCI (ECS, RDS, Secrets Manager)"
impact_en:
  - "Technical leadership (Team Leader) migrating a Node.js monolith to 5 hexagonal microservices (auth, catalog, orders, delivery, reviews) plus a shared-observability module"
  - "Designed and implemented per-service/app GitHub Actions CI/CD workflows (including support-portal and S3 web deploy) powered by reusable deploy.yml"
  - "Reliable CI-verified SHA deployments with automated schema migration checks and rollback on health-check or schema failure"
  - "Built delivery-service and reviews-service (Java 21, Spring Boot 3, Gradle Kotlin DSL, OpenAPI) with isolated least-privilege PostgreSQL databases"
  - "Standardized multi-stage Docker builds, observability (Prometheus, Grafana, Dozzle, X-Request-Id), and deployment on FloCI (ECS, RDS, Secrets Manager)"
links:
  repo: https://github.com/GessofDev/Flashdrop
  demo: null
  case_study: null
diagrams:
  - title: "Arquitectura de Microservicios FlashDrop"
    src: "/diagrams/flashdrop.architecture.html"
    caption: "App móvil, apps/web y Support Portal OPS V1 sobre API Gateway Fastify, 5 microservicios hexagonales Spring Boot, Redis 7, PostgreSQL 16 (RDS) y observabilidad en FloCI."
  - title: "Flujo CI/CD con deploy.yml y Rollback Automático"
    src: "/diagrams/flashdrop-cicd.workflow.html"
    caption: "17 workflows de GitHub Actions con filtros por paths, despliegue del SHA exacto probado por CI, verificación de migraciones/health check y rollback automático."
---

# FlashDrop — Plataforma de Delivery en Microservicios

**FlashDrop** es una plataforma de delivery refactorizada desde un monolito en Node.js hacia una arquitectura distribuida de **5 microservicios en Java 21 / Spring Boot 3** (arquitectura hexagonal) detrás de un **API Gateway en Fastify + TypeScript**, acompañada por dos frontends en **React 19** (`apps/web` y `apps/support-portal`), bases **PostgreSQL 16** independientes por dominio, **Redis 7** para caché/rate-limiting y despliegue contenerizado sobre **FloCI** (emulador local de AWS: ECS, RDS, Secrets Manager y S3).

---

## Arquitectura actual del repositorio

- **API Gateway (`gateway/`, `:3000`)**: Fastify 5 + TypeScript; reverse proxy con validación JWT vía JWKS, CORS, rate-limiting, circuit breakers, health check agregado (`GET /health`) y métricas Prometheus (`GET /metrics`).
- **Microservicios (`services/`)**:
  - `auth-service` (`:8081`, Gradle)
  - `catalog-service` (`:8082`, Gradle)
  - `orders-service` (`:8083`, Maven) — incluye endpoints internos de soporte (`/api/internal/support/*`)
  - `delivery-service` (`:8084`, Gradle)
  - `reviews-service` (`:8085`, Gradle)
  - `shared-observability` — módulo Gradle compartido (logging estructurado, tracing con `X-Request-Id` y catálogo de errores)
- **Aplicaciones web (`apps/`)**:
  - `apps/web` — app React 19 + Vite 8 + Tailwind CSS v4 (Cliente, Mi Tienda y Repartidor) publicada en S3
  - `apps/support-portal` — portal de administración y soporte (**OPS V1**) en React 19 + Express + SQLite local, con búsqueda de pedidos/repartidores/restaurantes, bloqueo de repartidores, liberación de pedidos, pausas de restaurantes, métricas de rechazo, historial de estados y auditoría con filtros/paginación/exportación
- **Observabilidad y seguridad**:
  - Stack con Prometheus, Grafana y Dozzle en `docker-compose.stack.yml`; logs JSON vía Pino (gateway) y Logback (Spring Boot).
  - Endpoints internos protegidos con `X-Internal-Api-Key` (Secrets Manager), usuarios PostgreSQL de mínimo privilegio (`<servicio>_app` en FloCI) y red interna `floci_default`.

---

## Mi participación

### Team Leader
- Coordinación técnica del equipo en la transición desde el monolito original hacia servicios desacoplados por dominio, manteniendo contratos claros entre gateway, endpoints públicos (`/api/<servicio>/*`) y comunicación interna (`/api/internal/*`).

### Pipelines de CI/CD (GitHub Actions)
- Creación y estandarización de los workflows de **CI y CD** en `.github/workflows/` para cada componente del monorepo (`auth`, `catalog`, `orders`, `delivery`, `reviews`, `gateway`, `web`, `support-portal` y `deploy-scripts`), con filtros de `paths` por servicio.
- Workflow reutilizable `deploy.yml` que despliega el **SHA exacto probado por la CI**, registra despliegues en el environment `dev`, aplica y verifica migraciones y ejecuta **rollback automático** si falla el health check o la verificación del esquema.

### Microservicios de Delivery y Reviews
- **`delivery-service`**: microservicio en Spring Boot 3 + Gradle (Kotlin DSL) con arquitectura hexagonal, contrato `openapi.yaml`, `Dockerfile` multi-stage y persistencia aislada en PostgreSQL.
- **`reviews-service`**: microservicio independiente en Spring Boot 3 + Gradle (Kotlin DSL) con arquitectura hexagonal, especificación `openapi.yaml` y contenerización dedicada.
