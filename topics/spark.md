---
topic: Spark
logo: logos/apache-spark.svg
links:
  - {title: "Apache Spark documentation", url: "https://spark.apache.org/docs/latest/"}
---
Apache Spark is an open-source distributed engine for large-scale data processing. A driver program turns code written with the DataFrame API or Spark SQL into an optimized execution plan, using the Catalyst optimizer, and splits it into stages and tasks that executors run in parallel across a cluster, keeping intermediate data in memory where possible. APIs exist for Python (PySpark), Scala, Java, R and SQL, and the same engine covers batch processing, Structured Streaming, machine learning with MLlib and graph workloads.

In data engineering, Spark is the workhorse behind many lakehouse and data lake pipelines: it reads and writes Parquet, Delta Lake, Apache Iceberg and other formats on object storage, runs on Kubernetes, YARN or managed services such as Databricks, Amazon EMR and Google Dataproc, and is typically scheduled by an orchestrator such as Airflow. Spark Connect separates thin clients from the cluster, and recent releases added declarative pipelines. Performance depends on understanding lazy evaluation, partitioning and shuffles: wide transformations such as joins and aggregations move data across the network, so data skew, partition sizing and broadcast joins are recurring tuning topics.
