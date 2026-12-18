---
topic: Medallion Architecture
links:
  - {title: "¿Qué es la arquitectura medallion del lakehouse? (Databricks, en inglés)", url: "https://docs.databricks.com/aws/en/lakehouse/medallion"}
---
La medallion architecture es un patrón de diseño de datos para organizar un lakehouse en capas de calidad creciente, normalmente llamadas bronze, silver y gold. La capa bronze almacena los datos crudos tal como se ingieren desde fuentes como bases de datos, archivos, API y streams de eventos, conservados cerca de su forma original para poder reprocesarlos o auditarlos. La capa silver contiene datos limpios, validados, deduplicados y homologados, y la capa gold reúne tablas curadas, a menudo agregadas, diseñadas para usos de negocio específicos, como reportes, analítica y features de machine learning.

El patrón fue popularizado por Databricks, pero es un enfoque general que funciona con cualquier formato de tabla o motor de lakehouse, y se parece a las antiguas capas de staging, integración y presentación de los data warehouses. Su valor está en los contratos claros entre capas, el procesamiento incremental y la posibilidad de reconstruir las tablas posteriores a partir del historial crudo. Conviene tratar las tres capas como una guía y no como una regla: algunos pipelines necesitan pasos intermedios adicionales, mientras que una separación rígida en todas partes puede aumentar el costo de almacenamiento, la latencia y la lógica duplicada.
