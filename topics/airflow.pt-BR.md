---
topic: Airflow
links:
  - {title: "Documentação do Apache Airflow", url: "https://airflow.apache.org/docs/apache-airflow/stable/"}
---
O Apache Airflow é uma plataforma de código aberto para criar, agendar e monitorar workflows como código. Um workflow é uma DAG (grafo acíclico dirigido) definida em Python, cujas tarefas são construídas com operators, sensores ou funções Python decoradas. O scheduler decide quando cada tarefa deve rodar, os executors despacham o trabalho para os workers e uma interface web mostra execuções, logs e novas tentativas. Um grande ecossistema de pacotes de providers conecta o Airflow a bancos de dados, serviços de nuvem, Spark, dbt, Snowflake, Databricks e muitos outros sistemas.

Em plataformas de dados, o Airflow atua sobretudo como orquestrador: coordena etapas de ingestão, transformação e publicação que rodam em outros sistemas, em vez de processar grandes volumes de dados por conta própria, e colocar processamento pesado dentro das tarefas é um antipadrão comum. O Airflow 3, lançado em 2025, renomeou datasets para assets e ampliou o agendamento orientado a dados e a eventos, de modo que uma DAG pode rodar quando um asset de origem é atualizado, e não apenas em um horário fixo; ele também trouxe uma nova interface, versionamento de DAGs e um Task SDK cuja interface de execução desacopla os workers do banco de metadados. Tarefas idempotentes e um tratamento cuidadoso de datas lógicas e backfills continuam sendo práticas essenciais.
