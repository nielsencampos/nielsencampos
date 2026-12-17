---
topic: Medallion Architecture
logo: logos/medal.svg
links:
  - {title: "What is the medallion lakehouse architecture? (Databricks)", url: "https://docs.databricks.com/aws/en/lakehouse/medallion"}
---
The medallion architecture is a data design pattern for organizing a lakehouse into layers of increasing quality, usually named bronze, silver and gold. The bronze layer stores raw data as ingested from sources such as databases, files, APIs and event streams, kept close to its original form so it can be replayed or audited. The silver layer holds cleaned, validated, deduplicated and conformed data, and the gold layer contains curated, often aggregated tables shaped for specific business uses such as reporting, analytics and machine learning features.

The pattern was popularized by Databricks, but it is a general approach that works with any lakehouse table format or engine, and it resembles the older staging, integration and presentation layers of data warehousing. Its value lies in clear contracts between layers, incremental processing and the ability to rebuild downstream tables from raw history. Practitioners should treat the three layers as a guideline rather than a rule: some pipelines need extra intermediate steps, while strict layering everywhere can add storage cost, latency and duplicated logic.
