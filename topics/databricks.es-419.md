---
topic: Databricks
links:
  - {title: "Documentación de Databricks", url: "https://docs.databricks.com/"}
---
Databricks es una plataforma de datos e IA en la nube, disponible en AWS, Azure y Google Cloud, creada por los autores originales de Apache Spark. Popularizó la arquitectura lakehouse, que mantiene los datos en formatos abiertos, como Delta Lake y Apache Iceberg, sobre almacenamiento de objetos de bajo costo, y a la vez aporta las transacciones, la validación de esquemas y el rendimiento que antes requerían un data warehouse aparte. Sobre esa capa de almacenamiento reúne en un solo workspace clústeres de Spark administrados y cómputo serverless, SQL warehouses, notebooks, orquestación de jobs, streaming y herramientas de machine learning.

Los ingenieros de datos usan Databricks para construir pipelines de ingesta y transformación, a menudo organizados en capas bronze, silver y gold (la arquitectura medallón), y para ofrecer las mismas tablas a los analistas mediante Databricks SQL y a los científicos de datos mediante notebooks y MLflow. Unity Catalog proporciona gobernanza centralizada entre workspaces, y Lakeflow abarca la ingesta, los pipelines declarativos y la orquestación de jobs. Las principales disyuntivas tienen que ver con el costo y la operación: elegir entre clústeres clásicos y cómputo serverless, dimensionarlos correctamente y mantener sana la organización física de las tablas, con compactación y clustering, para que las consultas sigan siendo rápidas y económicas.
