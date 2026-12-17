---
topic: Delta Live Tables
logo: logos/databricks.svg
links:
  - {title: "Lakeflow pipelines (Databricks documentation)", url: "https://docs.databricks.com/aws/en/ldp/"}
  - {title: "Spark Declarative Pipelines programming guide", url: "https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html"}
---
Delta Live Tables (DLT) is the declarative pipeline framework that Databricks introduced for building batch and streaming data pipelines. Databricks has since renamed it, first to Lakeflow Declarative Pipelines and Lakeflow Spark Declarative Pipelines, and its documentation now calls it Lakeflow pipelines; existing DLT code keeps working without migration. Instead of writing the order of steps, engineers declare datasets in SQL or Python, as streaming tables or materialized views, and the framework infers the dependency graph, provisions compute, handles checkpoints and retries, and refreshes each dataset incrementally where possible.

A distinguishing feature is expectations: data quality rules attached to a dataset that can log, drop or fail on invalid rows, with the results recorded in an event log. The framework is commonly used to implement medallion architectures and change data capture with the AUTO CDC (formerly APPLY CHANGES) API. In 2025 Databricks contributed the core of the framework to Apache Spark, where it shipped as Spark Declarative Pipelines in Spark 4.1, so the same declarative model is now available outside Databricks. The trade-off is less fine-grained control over execution in exchange for less orchestration code.
