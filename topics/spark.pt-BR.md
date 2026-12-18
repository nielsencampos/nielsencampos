---
topic: Spark
links:
  - {title: "Documentação do Apache Spark", url: "https://spark.apache.org/docs/latest/"}
---
O Apache Spark é um motor distribuído de código aberto para processamento de dados em larga escala. Um programa driver transforma o código escrito com a API de DataFrames ou com o Spark SQL em um plano de execução otimizado, usando o otimizador Catalyst, e o divide em estágios e tarefas que os executors rodam em paralelo pelo cluster, mantendo os dados intermediários em memória sempre que possível. Há APIs para Python (PySpark), Scala, Java, R e SQL, e o mesmo motor atende processamento em batch, Structured Streaming, machine learning com o MLlib e cargas de trabalho com grafos.

Na engenharia de dados, o Spark é o motor por trás de muitos pipelines de lakehouse e data lake: ele lê e grava Parquet, Delta Lake, Apache Iceberg e outros formatos em armazenamento de objetos, roda no Kubernetes, no YARN ou em serviços gerenciados como Databricks, Amazon EMR e Google Dataproc, e é normalmente agendado por um orquestrador como o Airflow. O Spark Connect separa clientes leves do cluster, e versões recentes trouxeram pipelines declarativos. O desempenho depende de entender a avaliação preguiçosa (lazy evaluation), o particionamento e os shuffles: transformações amplas, como joins e agregações, movem dados pela rede, então distorção de dados (skew), tamanho das partições e broadcast joins são temas recorrentes de ajuste.
