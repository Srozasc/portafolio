---
slug: proj-etl-sorter-cch
title_es: ETL Sorter — Carga y Normalización de Logs
title_en: Sorter ETL — Log Ingestion & Normalization
year: 2020
role_es: Data Engineer / Desarrollador ETL
role_en: Data Engineer / ETL Developer
client: Correos de Chile (CCh)
tags:
  - ssis
  - sql-server
  - etl
  - t-sql
  - data-warehouse
  - batch
stack_es:
  - SQL Server Integration Services (SSIS)
  - SQL Server (T-SQL / Stored Procedures)
  - Data Warehouse (DWH_SORTER_CCH)
  - Windows Batch (.bat)
  - Modelado BPMN
stack_en:
  - SQL Server Integration Services (SSIS)
  - SQL Server (T-SQL / Stored Procedures)
  - Data Warehouse (DWH_SORTER_CCH)
  - Windows Batch (.bat)
  - BPMN Process Modeling
summary_es: "Pipeline ETL construido de punta a punta en SQL Server Integration Services (SSIS) y T-SQL para Correos de Chile, encargado de extraer, normalizar y auditar logs diarios de máquinas clasificadoras (Sorters) en el Data Warehouse DWH_SORTER_CCH."
summary_en: "End-to-end ETL pipeline built in SQL Server Integration Services (SSIS) and T-SQL for Correos de Chile to extract, normalize, and audit daily sorting machine (Sorter) logs into the DWH_SORTER_CCH Data Warehouse."
impact_es:
  - "Diseño y construcción completa del flujo ETL (extracción batch, paquetes SSIS y stored procedures en T-SQL) para tres líneas operativas: Cajas CEP, Sobres CEP y Sobres NPI"
  - "Validación y normalización de códigos postales (CP_ENVIO contra Cod_Post_Reg) y clasificación automática de incidencias de lectura (Sin Lectura, Doble Codigo, Admisión_UPU y derivación a REPROCESO)"
  - "Trazabilidad de cada ejecución en TB_Registro_LOG con control de estado (NOOK → OK) y conteo de registros procesados"
  - "Implementación de paquetes de reproceso dedicados por sorter (ETL_Reproceso_Sorter_B, _C, _S) para recuperación ante fallas o reprocesos puntuales"
impact_en:
  - "End-to-end design and implementation of the ETL pipeline (batch extraction, SSIS packages, and T-SQL stored procedures) across three operational streams: Cajas CEP, Sobres CEP, and Sobres NPI"
  - "Postal code validation and normalization (CP_ENVIO against Cod_Post_Reg) plus automated read-error classification (Sin Lectura, Doble Codigo, Admisión_UPU, and REPROCESO routing)"
  - "Per-run auditability in TB_Registro_LOG tracking execution status (NOOK → OK) and processed record counts"
  - "Dedicated reprocessing SSIS packages per sorter (ETL_Reproceso_Sorter_B, _C, _S) for operational recovery"
links:
  repo: null
  demo: null
  case_study: null
diagrams:
  - title: "Flujo de Datos: ETL Sorter Logs"
    src: "/diagrams/etl-sorter.dataflow.html"
    caption: "Trazabilidad del log diario D-1 desde 10.88.23.27 hasta TB_Sorter_TMP y SP_Ins_Sorter en DWH_SORTER_CCH, incluyendo la discrepancia de rutas detectada."
---

# ETL Sorter — Carga y Normalización de Logs (CCh)

Proyecto ETL construido para **Correos de Chile** con el objetivo de centralizar, normalizar y auditar en el Data Warehouse **`DWH_SORTER_CCH`** los logs diarios generados por las máquinas clasificadoras (**Sorters**) de envíos postales y paquetería.

---

## Arquitectura del flujo

### 1. Extracción automatizada (`BAT/Ext_Arch.bat`)
- Script batch invocado desde SSIS que calcula la fecha del día anterior (contemplando cambios de mes y años bisiestos), resuelve la ruta de red al servidor del equipo (`\\<host>\Logs\Export\HOST_REPORT_FTP_NUEVO_<DD>.log`) y copia el archivo plano al área de carga local.

### 2. Orquestación en SSIS (`Etl_Sorter_Carga_Logs`)
- **`ETL_Sorter_carga_Logs.dtsx`**: paquete principal que trunca la tabla temporal `TB_Sorter_TMP` y coordina extracción, carga (*Data Flow Tasks*) y ejecución de Stored Procedures para tres flujos:
  - **Cajas CEP** (`DT_Cajas_Cep` → `SP_Ins_Sorter_Ctp`)
  - **Sobres NPI** (`DT_Sobres_NPI` → `SP_Ins_Sorter_Npi`)
  - **Sobres CEP** (`DT_Sobres_Cep` → `SP_Ins_Sorter_Cdp`)
- **Paquetes de reproceso**: `ETL_Reproceso.dtsx`, `ETL_Reproceso_Sorter.dtsx`, `ETL_Reproceso_Sorter_B.dtsx`, `ETL_Reproceso_Sorter_C.dtsx` y `ETL_Reproceso_Sorter_S.dtsx` para reprocesar corridas específicas.

### 3. Reglas de negocio y transformación (`SP_Ins_Sorter_Cdp.sql`)
- Registra el inicio de la corrida en `TB_Registro_LOG` (`STATUS = 'NOOK'`) y lo actualiza a `'OK'` al finalizar.
- Inserta los registros válidos (`VW_Sorter_TMP where Val_Fec = 0`) en `TB_Sorter_FINAL`.
- Cruza en tabla temporal (`#tmp_Sorter_1`) contra `TB_Servicio`, `TB_Matriz_Incidencias` y `Cod_Post_Reg` para clasificar lecturas erróneas (`Sin Lectura`, `Doble Codigo`, `Admisión_UPU`), validar el código postal (`Normalizado OK`, `No Normalizado RM`, `NO NORMALIZABLE CP NO EXISTE`) y marcar casos para `REPROCESO` antes de cargar `TB_Sorter_ADICIONAL`.
