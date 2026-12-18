---
topic: Delta Live Tables
links:
  - {title: "Lakeflow pipelines (documentação da Databricks)", url: "https://docs.databricks.com/aws/en/ldp/"}
  - {title: "Guia de programação do Spark Declarative Pipelines", url: "https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html"}
---
O Delta Live Tables (DLT) é o framework de pipelines declarativos que a Databricks lançou para construir pipelines de dados em batch e streaming. Desde então, a Databricks mudou o nome dele, primeiro para Lakeflow Declarative Pipelines e Lakeflow Spark Declarative Pipelines, e sua documentação agora o chama de Lakeflow pipelines; o código DLT existente continua funcionando sem migração. Em vez de escrever a ordem dos passos, os engenheiros declaram datasets em SQL ou Python, como streaming tables ou materialized views, e o framework deduz o grafo de dependências, provisiona a computação, cuida de checkpoints e novas tentativas e atualiza cada dataset de forma incremental sempre que possível.

Um recurso marcante são as expectations: regras de qualidade de dados associadas a um dataset, que podem registrar, descartar ou falhar diante de linhas inválidas, com os resultados gravados em um log de eventos. O framework é muito usado para implementar arquiteturas medalhão e change data capture com a API AUTO CDC (antes APPLY CHANGES). Em 2025, a Databricks doou o núcleo do framework ao Apache Spark, onde ele foi lançado como Spark Declarative Pipelines no Spark 4.1, de modo que o mesmo modelo declarativo agora existe fora da Databricks. O trade-off é ter menos controle fino sobre a execução em troca de menos código de orquestração.
