---
topic: Airflow
logo: logos/apache-airflow.svg
links:
  - {title: "Apache Airflow documentation", url: "https://airflow.apache.org/docs/apache-airflow/stable/"}
---
Apache Airflow is an open-source platform for authoring, scheduling and monitoring workflows as code. A workflow is a DAG (directed acyclic graph) defined in Python, whose tasks are built from operators, sensors or decorated Python functions. A scheduler decides when each task should run, executors dispatch the work to workers, and a web interface shows runs, logs and retries. A large ecosystem of provider packages connects Airflow to databases, cloud services, Spark, dbt, Snowflake, Databricks and many other systems.

In data platforms, Airflow is mostly an orchestrator: it coordinates ingestion, transformation and publishing steps that run elsewhere, rather than processing large volumes of data itself, and heavy work inside tasks is a common antipattern. Airflow 3, released in 2025, renamed datasets to assets and expanded data-aware and event-driven scheduling, so a DAG can run when an upstream asset is updated instead of only on a time schedule; it also introduced a new UI, DAG versioning and a Task SDK whose execution interface decouples workers from the metadata database. Idempotent tasks and clear handling of logical dates and backfills remain essential practices.
