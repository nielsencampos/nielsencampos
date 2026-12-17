---
topic: Data Engineering
links:
  - {title: "Ingeniería de datos (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Data_engineering"}
---
La ingeniería de datos es la práctica de diseñar, construir y mantener los sistemas que llevan los datos crudos desde donde se producen hasta donde pueden analizarse y usarse. Los ingenieros de datos escriben pipelines que extraen datos de bases de datos, API, archivos y streams de eventos, los transforman en datasets limpios y bien modelados y los cargan en data warehouses, data lakes o lakehouses para analítica, reportes y machine learning. La disciplina se ubica entre la ingeniería de software y la analítica, y existe porque los datos útiles rara vez están en el formato, el lugar o la calidad adecuados en el momento en que se necesitan.

El trabajo típico combina SQL y un lenguaje de propósito general, como Python o Scala, con orquestadores como Airflow o Dagster, motores de procesamiento como Spark, herramientas de transformación como dbt y plataformas de streaming como Kafka. Las preocupaciones centrales incluyen jobs idempotentes y reejecutables, carga incremental, evolución de esquemas, controles de calidad, linaje y control de costos. Un trade-off recurrente es entre ETL, que transforma los datos antes de cargarlos, y ELT, que carga primero los datos crudos y los transforma dentro del sistema de destino, el enfoque dominante en los data warehouses modernos en la nube.
