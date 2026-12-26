---
slug: proj-etl-pda-cch
title_es: ETL PDA — Ingesta de Entregas y Devoluciones
title_en: PDA ETL — Delivery & Return Log Ingestion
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
  - sftp
stack_es:
  - SQL Server Integration Services (SSIS)
  - SQL Server (T-SQL / Vistas y Stored Procedures)
  - Data Warehouse (DWH_PDA_CCH)
  - SFTP / FTP (SISVE - PDA)
stack_en:
  - SQL Server Integration Services (SSIS)
  - SQL Server (T-SQL / Views & Stored Procedures)
  - Data Warehouse (DWH_PDA_CCH)
  - SFTP / FTP (SISVE - PDA)
summary_es: "Pipeline ETL construido de punta a punta en SSIS y T-SQL para Correos de Chile, encargado de ingestar archivos de ancho fijo desde SFTP generados por terminales PDA (entregas y devoluciones de SISVE y ALERTRAN) hacia el Data Warehouse DWH_PDA_CCH."
summary_en: "End-to-end ETL pipeline built in SSIS and T-SQL for Correos de Chile to ingest fixed-width files over SFTP from mobile PDA terminals (deliveries and returns from SISVE and ALERTRAN) into the DWH_PDA_CCH Data Warehouse."
impact_es:
  - "Construcción completa de los paquetes SSIS para entregas (ETL_Archivos_Ent_PDA) y devoluciones (ETL_Archivos_Dev_PDA)"
  - "Automatización de transferencia desde SFTP (SISVE - PDA) con respaldo remoto, limpieza local y control de duplicados por lote (TB_PDA_Registro_LOG)"
  - "Parseo posicional de archivos planos de ancho fijo (~38 campos en vista VW_Pda_Tmp) incluyendo geolocalización GPS, IMEI, datos de recepción y evidencia fotográfica"
  - "Validación en staging (TB_PDA_Temporal / TB_PDA_Rechazo) y consolidación mediante Stored Procedures dedicados (SP_Carga_temp_PDA, SP_Carga_Entregas_PDA, SP_Carga_Devoluciones_PDA)"
impact_en:
  - "End-to-end implementation of SSIS packages for deliveries (ETL_Archivos_Ent_PDA) and returns (ETL_Archivos_Dev_PDA)"
  - "Automated SFTP ingestion (SISVE - PDA) with remote backup, local cleanup, and per-batch duplicate control (TB_PDA_Registro_LOG)"
  - "Positional parsing of fixed-width flat files (~38 fields via VW_Pda_Tmp) covering GPS coordinates, IMEI, recipient details, and photo evidence"
  - "Staging validation (TB_PDA_Temporal / TB_PDA_Rechazo) and consolidation through dedicated stored procedures (SP_Carga_temp_PDA, SP_Carga_Entregas_PDA, SP_Carga_Devoluciones_PDA)"
links:
  repo: null
  demo: null
  case_study: null
diagrams:
  - title: "Flujo de Datos: ETL PDA Entregas y Devoluciones"
    src: "/diagrams/etl-pda.dataflow.html"
    caption: "Ingesta SFTP de archivos de ancho fijo (SISVE y ALERTRAN), parseo en VW_Pda_Tmp, validación en staging y consolidación en DWH_PDA_CCH."
---

# ETL PDA — Ingesta de Entregas y Devoluciones (CCh)

Proyecto ETL construido para **Correos de Chile** para automatizar la ingesta, validación y consolidación en el Data Warehouse **`DWH_PDA_CCH`** de los registros generados en terreno por las terminales móviles (**PDA**) de carteros y transportistas.

---

## Arquitectura del flujo (`ETL_Archivos_PDA_V1.3`)

### 1. Transferencia SFTP y control de lotes
- Paquetes SSIS diferenciados para **Entregas** (`ETL_Archivos_Ent_PDA.dtsx`) y **Devoluciones** (`ETL_Archivos_Dev_PDA.dtsx`).
- Verificación y descarga desde el **SFTP de SISVE - PDA**, asignación de correlativo `CORR` y control de archivos ya procesados en `TB_PDA_Registro_LOG` (`Control Carga` / `Control Lote`), más respaldo/borrado remoto y limpieza local tras cada corrida.

### 2. Parseo de archivos de ancho fijo (`VW_Pda_Tmp`)
- Ingesta de archivos planos posicionales (`SISVE` y `ALERTRAN`) hacia `Tmp_Ent_Dev` y descomposición mediante la vista `VW_Pda_Tmp` (`SUBSTRING` posicionales) en ~38 campos: tipo de evento, origen, perfil (`CARTERO` / `TRANSPORTISTA`), IMEI del PDA, coordenadas GPS (`latitudUbicacion`, `longitudUbicacion`), fechas, número de envío, servicio, receptor, fotos de respaldo y delegación.

### 3. Validación y carga final (`T-SQL`)
- Limpieza de `TB_PDA_Temporal` y `TB_PDA_Rechazo`, carga temporal, validación con `SP_Carga_temp_PDA` y consolidación final vía `SP_Carga_Entregas_PDA` o `SP_Carga_Devoluciones_PDA`.
