---
topic: Unity Catalog
links:
  - {title: "¿Qué es Unity Catalog? (Databricks)", url: "https://docs.databricks.com/aws/en/data-governance/unity-catalog/"}
  - {title: "Proyecto de código abierto Unity Catalog", url: "https://www.unitycatalog.io/"}
---
Unity Catalog es una capa unificada de gobernanza para activos de datos e IA, creada por Databricks. Organiza tablas, vistas, volúmenes para archivos no estructurados, funciones y modelos de machine learning en un espacio de nombres de tres niveles (catálogo, esquema, objeto) y aplica control de acceso, auditoría, linaje y descubrimiento a todos ellos desde un solo lugar, en todos los workspaces conectados al mismo metastore. Reemplazó el Hive metastore por workspace y las ACL de tablas que usaban las implementaciones anteriores de Databricks.

En la práctica, los equipos de plataforma usan Unity Catalog para otorgar privilegios a grupos con SQL estándar, definir filtros de filas y máscaras de columnas para datos sensibles, administrar ubicaciones externas y credenciales de almacenamiento, y rastrear el linaje a nivel de columna desde el origen hasta el dashboard. En junio de 2024, Databricks liberó el código de Unity Catalog bajo la licencia Apache 2.0 y lo donó a la LF AI & Data Foundation; el servidor de código abierto implementa su propia API y la API REST de catálogo de Apache Iceberg, lo que permite que otros motores lean las mismas tablas gobernadas. La versión administrada en Databricks aún ofrece funciones que el proyecto abierto no tiene.
