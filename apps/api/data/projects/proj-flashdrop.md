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
  - ci-cd
  - docker
  - postgresql
  - github-actions
stack_es:
  - Java 21 + Spring Boot 3 (arquitectura hexagonal)
  - Gradle (Kotlin DSL) + OpenAPI
  - Fastify 5 + TypeScript (API Gateway)
  - PostgreSQL 16 (bases aisladas por servicio)
  - Redis 7
  - GitHub Actions (CI/CD por servicio)
  - Docker multi-stage (Eclipse Temurin 21)
  - FloCI (ECS, RDS, Secrets Manager)
stack_en:
  - Java 21 + Spring Boot 3 (hexagonal architecture)
  - Gradle (Kotlin DSL) + OpenAPI
  - Fastify 5 + TypeScript (API Gateway)
  - PostgreSQL 16 (isolated database per service)
  - Redis 7
  - GitHub Actions (per-service CI/CD)
  - Multi-stage Docker (Eclipse Temurin 21)
  - FloCI (ECS, RDS, Secrets Manager)
summary_es: "Plataforma de delivery migrada de monolito Node.js a microservicios Spring Boot con arquitectura hexagonal y API Gateway Fastify/TypeScript. Participación como Team Leader, diseñando los pipelines de CI/CD y desarrollando los microservicios de delivery y reviews."
summary_en: "Delivery platform migrated from a Node.js monolith to hexagonal Spring Boot microservices with a Fastify/TypeScript API Gateway. Led the team as Team Leader, building the CI/CD pipelines and developing the delivery and reviews microservices."
impact_es:
  - "Liderazgo técnico (Team Leader) en la migración de monolito Node.js hacia arquitectura de microservicios hexagonales"
  - "Diseño e implementación de workflows CI/CD en GitHub Actions por servicio (auth, catalog, orders, delivery, reviews, gateway y web)"
  - "Desarrollo del microservicio delivery-service (Java 21, Spring Boot 3, Gradle, OpenAPI) con base PostgreSQL dedicada"
  - "Desarrollo del microservicio reviews-service (Java 21, Spring Boot 3, Gradle, OpenAPI) desacoplado del resto de dominios"
  - "Estandarización de builds Docker multi-stage y despliegue sobre entorno FloCI (ECS, RDS, Secrets Manager)"
impact_en:
  - "Technical leadership (Team Leader) during the migration from a Node.js monolith to hexagonal microservices"
  - "Designed and implemented per-service GitHub Actions CI/CD workflows (auth, catalog, orders, delivery, reviews, gateway, and web)"
  - "Built delivery-service (Java 21, Spring Boot 3, Gradle, OpenAPI) with a dedicated PostgreSQL database"
  - "Built reviews-service (Java 21, Spring Boot 3, Gradle, OpenAPI) decoupled from other domains"
  - "Standardized multi-stage Docker builds and deployment integration on FloCI (ECS, RDS, Secrets Manager)"
links:
  repo: https://github.com/GessofDev/Flashdrop
  demo: null
  case_study: null
---

# FlashDrop — Plataforma de Delivery en Microservicios

**FlashDrop** es una plataforma de delivery refactorizada desde un monolito en Node.js hacia una arquitectura distribuida de microservicios en **Java 21 / Spring Boot 3** (arquitectura hexagonal) detrás de un **API Gateway en Fastify + TypeScript**, con bases de datos **PostgreSQL 16** independientes por dominio, **Redis 7** para caché/rate-limiting y despliegue contenerizado sobre **FloCI** (emulador local de AWS: ECS, RDS y Secrets Manager).

---

## Mi participación

### Team Leader
- Coordinación técnica del equipo en la transición desde el monolito original hacia servicios desacoplados por dominio, manteniendo contratos claros entre gateway, endpoints públicos (`/api/<servicio>/*`) y comunicación interna (`/api/internal/*`).

### Pipelines de CI/CD (GitHub Actions)
- Creación y estandarización de los jobs de **CI y CD** en `.github/workflows/` para cada componente del monorepo (`auth-service`, `catalog-service`, `orders-service`, `delivery-service`, `reviews-service`, `gateway`, `web` y `deploy-scripts`), además del workflow reutilizable `deploy.yml`.

### Microservicios de Delivery y Reviews
- **`delivery-service`**: microservicio en Spring Boot 3 + Gradle (Kotlin DSL) con arquitectura hexagonal, contrato `openapi.yaml`, `Dockerfile` multi-stage y persistencia aislada en PostgreSQL.
- **`reviews-service`**: microservicio independiente en Spring Boot 3 + Gradle (Kotlin DSL) con arquitectura hexagonal, especificación `openapi.yaml` y contenerización dedicada.
