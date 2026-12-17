---
topic: dbt
links:
  - {title: "¿Qué es dbt?", url: "https://docs.getdbt.com/docs/about/overview"}
---
dbt (data build tool) es un framework de transformación para analytics engineering. Cada modelo es una sentencia SELECT, escrita en SQL con plantillas Jinja, y dbt compila esos modelos en tablas o vistas dentro del data warehouse, resolviendo las dependencias entre ellos mediante la función `ref` para construir un grafo acíclico dirigido. Se encarga de la T de ELT: los datos llegan crudos a una plataforma como Snowflake, BigQuery, Databricks o PostgreSQL, y dbt los convierte en modelos probados y documentados. Con él llegan prácticas de ingeniería de software: control de versiones, revisión de código, pruebas automatizadas, entornos separados y documentación generada con linaje.

El proyecto existe en varias formas. dbt Core es la herramienta de línea de comandos original, de código abierto y bajo la licencia Apache 2.0; la dbt platform, antes llamada dbt Cloud, es el servicio administrado que agrega un IDE web, programación de jobs, CI y funciones de gobernanza; y el dbt Fusion engine es una reescritura en Rust que compila el SQL localmente, detectando consultas inválidas antes de que lleguen al data warehouse, y alcanzó disponibilidad general como dbt v2 en septiembre de 2026. En junio de 2026, dbt Labs completó su fusión con Fivetran. Quienes trabajan con dbt deben dominar las materializaciones (view, table, incremental, ephemeral), ya que los modelos incrementales sacrifican simplicidad a cambio de un menor costo en tablas grandes.
