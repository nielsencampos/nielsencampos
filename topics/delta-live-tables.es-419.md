---
topic: Delta Live Tables
links:
  - {title: "Lakeflow pipelines (documentación de Databricks)", url: "https://docs.databricks.com/aws/en/ldp/"}
  - {title: "Guía de programación de Spark Declarative Pipelines", url: "https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html"}
---
Delta Live Tables (DLT) es el framework de pipelines declarativos que Databricks presentó para construir pipelines de datos en batch y streaming. Desde entonces, Databricks le cambió el nombre, primero a Lakeflow Declarative Pipelines y Lakeflow Spark Declarative Pipelines, y su documentación ahora lo llama Lakeflow pipelines; el código DLT existente sigue funcionando sin migración. En lugar de escribir el orden de los pasos, los ingenieros declaran datasets en SQL o Python, como streaming tables o materialized views, y el framework deduce el grafo de dependencias, aprovisiona el cómputo, maneja los checkpoints y los reintentos, y actualiza cada dataset de forma incremental siempre que es posible.

Una característica distintiva son las expectations: reglas de calidad de datos asociadas a un dataset que pueden registrar, descartar o fallar ante filas inválidas, con los resultados guardados en un log de eventos. El framework se usa mucho para implementar arquitecturas medallón y change data capture con la API AUTO CDC (antes APPLY CHANGES). En 2025, Databricks donó el núcleo del framework a Apache Spark, donde se lanzó como Spark Declarative Pipelines en Spark 4.1, de modo que el mismo modelo declarativo ahora existe fuera de Databricks. La contrapartida es tener menos control detallado sobre la ejecución a cambio de menos código de orquestación.
