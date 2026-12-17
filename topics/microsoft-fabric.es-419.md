---
topic: Microsoft Fabric
links:
  - {title: "¿Qué es Microsoft Fabric?", url: "https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview"}
---
Microsoft Fabric es una plataforma de analítica ofrecida como software como servicio, disponible de forma general desde noviembre de 2023, que reúne integración, ingeniería de datos, data warehouse, ciencia de datos, analítica en tiempo real e inteligencia de negocios en un solo entorno, con capacidad, seguridad y gobernanza compartidas. Sus cargas de trabajo incluyen Data Factory, Data Engineering con Apache Spark, Data Warehouse, Data Science, Real-Time Intelligence, bases de datos y Power BI, todas sobre los mismos datos en lugar de servicios separados que hay que conectar entre sí.

En el centro está OneLake, un data lake lógico único por tenant, construido sobre Azure Data Lake Storage Gen2, donde las tablas se guardan en el formato abierto Delta Lake para que Spark, SQL y Power BI lean la misma copia. Los accesos directos (shortcuts) exponen datos de ADLS, Amazon S3 o Google Cloud Storage sin moverlos, y la replicación (mirroring) copia bases de datos operativas a OneLake. Conviene entender el modelo de precios basado en capacidad, en el que todas las cargas consumen un pool compartido de unidades de cómputo, y el modelo de workspaces que controla el acceso y el ciclo de vida.
