---
topic: Spark
links:
  - {title: "Documentación de Apache Spark", url: "https://spark.apache.org/docs/latest/"}
---
Apache Spark es un motor distribuido de código abierto para el procesamiento de datos a gran escala. Un programa driver convierte el código escrito con la API de DataFrames o con Spark SQL en un plan de ejecución optimizado, mediante el optimizador Catalyst, y lo divide en etapas y tareas que los executors ejecutan en paralelo en el clúster, manteniendo los datos intermedios en memoria siempre que es posible. Hay API para Python (PySpark), Scala, Java, R y SQL, y el mismo motor cubre el procesamiento en batch, Structured Streaming, el machine learning con MLlib y las cargas de trabajo de grafos.

En la ingeniería de datos, Spark es el motor detrás de muchos pipelines de lakehouse y data lake: lee y escribe Parquet, Delta Lake, Apache Iceberg y otros formatos en almacenamiento de objetos, se ejecuta en Kubernetes, YARN o servicios administrados como Databricks, Amazon EMR y Google Dataproc, y suele programarse con un orquestador como Airflow. Spark Connect separa a los clientes livianos del clúster, y las versiones recientes incorporaron pipelines declarativos. El rendimiento depende de entender la evaluación diferida (lazy evaluation), el particionamiento y los shuffles: las transformaciones amplias, como los joins y las agregaciones, mueven datos por la red, por lo que el sesgo de datos (skew), el tamaño de las particiones y los broadcast joins son temas recurrentes de ajuste.
