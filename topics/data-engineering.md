---
topic: Data Engineering
logo: logos/database.svg
links:
  - {title: "Data engineering (Wikipedia)", url: "https://en.wikipedia.org/wiki/Data_engineering"}
---
Data engineering is the practice of designing, building and maintaining the systems that move raw data from where it is produced to where it can be analyzed and used. Data engineers write pipelines that extract data from databases, APIs, files and event streams, transform it into clean and well-modeled datasets, and load it into warehouses, lakes or lakehouses for analytics, reporting and machine learning. The field sits between software engineering and analytics, and it exists because useful data is rarely in the right shape, place or quality at the moment it is needed.

Typical work combines SQL and a general-purpose language such as Python or Scala with orchestrators like Airflow or Dagster, processing engines like Spark, transformation tools like dbt, and streaming platforms like Kafka. Core concerns include idempotent and restartable jobs, incremental loading, schema evolution, data quality checks, lineage and cost control. A recurring trade-off is between ETL, which transforms data before loading, and ELT, which loads raw data first and transforms it inside the target system, the dominant approach on modern cloud warehouses.
