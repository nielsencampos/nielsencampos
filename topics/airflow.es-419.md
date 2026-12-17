---
topic: Airflow
links:
  - {title: "Documentación de Apache Airflow", url: "https://airflow.apache.org/docs/apache-airflow/stable/"}
---
Apache Airflow es una plataforma de código abierto para crear, programar y monitorear workflows como código. Un workflow es un DAG (grafo acíclico dirigido) definido en Python, cuyas tareas se construyen con operators, sensores o funciones de Python decoradas. Un scheduler decide cuándo debe ejecutarse cada tarea, los executors envían el trabajo a los workers y una interfaz web muestra ejecuciones, logs y reintentos. Un amplio ecosistema de paquetes de providers conecta Airflow con bases de datos, servicios en la nube, Spark, dbt, Snowflake, Databricks y muchos otros sistemas.

En las plataformas de datos, Airflow funciona sobre todo como orquestador: coordina etapas de ingesta, transformación y publicación que se ejecutan en otros sistemas, en lugar de procesar grandes volúmenes de datos por sí mismo, y poner procesamiento pesado dentro de las tareas es un antipatrón común. Airflow 3, lanzado en 2025, cambió el nombre de datasets a assets y amplió la programación orientada a datos y a eventos, de modo que un DAG puede ejecutarse cuando se actualiza un asset de origen, y no solo en un horario fijo; además incorporó una nueva interfaz, el versionado de DAG y un Task SDK cuya interfaz de ejecución desacopla a los workers de la base de metadatos. Las tareas idempotentes y un manejo cuidadoso de las fechas lógicas y los backfills siguen siendo prácticas esenciales.
