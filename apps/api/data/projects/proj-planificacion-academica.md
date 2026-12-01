---
slug: proj-planificacion-academica
title_es: Sistema de Planificación Académica (DUOC UC)
title_en: Academic Planning System (DUOC UC)
year: 2026
role_es: Full-Stack Engineer (Ciclo de Vida Completo)
role_en: Full-Stack Engineer (End-to-End Lifecycle)
client: DUOC UC
tags:
  - typescript
  - nestjs
  - react
  - mysql
  - docker
  - ci-cd
  - fullstack
  - websockets
stack_es:
  - NestJS 9 + TypeScript
  - TypeORM + MySQL
  - React 18 + Vite + Tailwind CSS
  - Zustand + Socket.IO (tiempo real)
  - ExcelJS (carga masiva y exportación)
  - JWT + control de acceso por roles
  - Jest + Cypress (unitarias y E2E)
  - Docker + Nginx + GitHub Actions
stack_en:
  - NestJS 9 + TypeScript
  - TypeORM + MySQL
  - React 18 + Vite + Tailwind CSS
  - Zustand + Socket.IO (real-time)
  - ExcelJS (bulk import & export)
  - JWT + role-based access control
  - Jest + Cypress (unit & E2E)
  - Docker + Nginx + GitHub Actions
summary_es: "Sistema integral de planificación académica para DUOC UC desarrollado de punta a punta (diseño, arquitectura, backend, frontend, pruebas y despliegue). Permite gestionar horarios colaborativos en tiempo real, carga masiva desde Excel, reportes y flujos de aprobación."
summary_en: "End-to-end academic planning system for DUOC UC covering design, architecture, backend, frontend, testing, and deployment. Supports real-time collaborative scheduling, Excel bulk imports, custom reporting, and approval workflows."
impact_es:
  - "Responsable del ciclo de vida completo: diseño, modelado de base de datos, backend NestJS, frontend React, testing y despliegue en producción"
  - "Programación académica colaborativa en tiempo real con Socket.IO, validación de conflictos horarios y cálculo automático de horas"
  - "Carga masiva de datos en lotes con ExcelJS y exportación de reportes en Excel y PDF"
  - "Autenticación JWT con roles jerárquicos (Visualizador, Editor, Maestro) y auditoría de acciones"
  - "Cobertura superior al 85% entre backend y frontend con Jest y pruebas E2E en Cypress, más CI/CD con Docker y GitHub Actions"
impact_en:
  - "Owned the full software lifecycle: design, database modeling, NestJS backend, React frontend, testing, and production deployment"
  - "Real-time collaborative academic scheduling with Socket.IO, schedule conflict validation, and automatic hour calculation"
  - "Batched Excel bulk data import with ExcelJS and custom reporting exported to Excel and PDF"
  - "JWT authentication with hierarchical roles (Viewer, Editor, Master) and user action auditing"
  - "Over 85% test coverage across backend and frontend with Jest and Cypress E2E, plus Docker and GitHub Actions CI/CD"
links:
  repo: https://github.com/Matishac14/Campus_Virtual
  demo: null
  case_study: null
---

# Sistema de Planificación Académica (DUOC UC)

Plataforma web integral desarrollada para **DUOC UC** orientada a la gestión colaborativa de horarios académicos, administración de períodos (bimestres), carga masiva de planillas y generación de reportes. El proyecto fue ejecutado de principio a fin por un único desarrollador, abarcando desde el diseño inicial y la base de datos hasta las pruebas automatizadas y el despliegue.

---

## Arquitectura y funcionalidades principales

### Backend (`NestJS 9` + `TypeScript` + `TypeORM` + `MySQL`)
- **Autenticación y RBAC:** login con JWT (`@nestjs/jwt`), encriptación con `bcryptjs` y roles jerárquicos (*Visualizador*, *Editor*, *Maestro*).
- **Períodos y programación:** CRUD de bimestres académicos con validaciones de solapamiento de fechas, detección de conflictos horarios y cálculo automático de horas académicas.
- **Tiempo real y carga masiva:** sincronización colaborativa vía **Socket.IO**, procesamiento en lotes de planillas Excel con **ExcelJS** y logging estructurado con **Winston**.

### Frontend (`React 18` + `Vite` + `Tailwind CSS` + `Zustand`)
- **Calendario interactivo:** asignación de docentes y recursos con feedback inmediato y estado global liviano en Zustand.
- **Reportes y auditoría:** filtros avanzados, exportación en Excel/PDF y gestión de usuarios con historial de acciones.

### Calidad y Despliegue
- **Testing:** suites unitarias/integración con **Jest** y pruebas end-to-end con **Cypress** (>85% de cobertura reportada).
- **Infraestructura:** contenerización con **Docker**, servidor web **Nginx** y automatización **CI/CD** mediante **GitHub Actions**.
