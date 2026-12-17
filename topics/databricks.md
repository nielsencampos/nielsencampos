---
topic: Databricks
logo: logos/databricks.svg
links:
  - {title: "Databricks documentation", url: "https://docs.databricks.com/"}
---
Databricks is a cloud data and AI platform, available on AWS, Azure and Google Cloud, built by the original creators of Apache Spark. It popularized the lakehouse architecture, which keeps data in open formats such as Delta Lake and Apache Iceberg on cheap object storage while adding the transactions, schema enforcement and performance that used to require a separate data warehouse. On top of that storage layer it offers managed Spark clusters and serverless compute, SQL warehouses, notebooks, job orchestration, streaming and machine learning tooling in a single workspace.

Data engineers use Databricks to build ingestion and transformation pipelines, often organized in bronze, silver and gold layers (the medallion architecture), and to serve the same tables to analysts through Databricks SQL and to data scientists through notebooks and MLflow. Unity Catalog provides central governance across workspaces, and Lakeflow covers ingestion, declarative pipelines and job orchestration. The main trade-offs involve cost and operational choices: picking between classic clusters and serverless compute, sizing them correctly, and keeping table layout healthy through compaction and clustering so that queries stay fast and inexpensive.
