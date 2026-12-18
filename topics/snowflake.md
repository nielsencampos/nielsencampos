---
topic: Snowflake
logo: logos/snowflake.svg
links:
  - {title: "Snowflake documentation", url: "https://docs.snowflake.com/"}
---
Snowflake is a cloud data platform offered as a fully managed service on AWS, Azure and Google Cloud. Its core is a SQL data warehouse whose architecture separates storage from compute: data lives in a central, compressed columnar store, while queries run on independent virtual warehouses that can be resized, suspended and resumed on demand. This removes most of the tuning, indexing and capacity planning that traditional warehouses required, and lets several teams query the same data without competing for resources.

In data engineering work, Snowflake usually sits at the center of an ELT stack: ingestion tools or Snowpipe load raw data, dbt or SQL tasks transform it inside the platform, and BI tools read the modeled tables. Features such as Time Travel, zero-copy cloning, secure data sharing, semi-structured data in VARIANT columns and Snowpark for Python broaden its use beyond plain SQL. The key trade-off is cost control: compute is billed per second of warehouse uptime, so warehouse sizing, auto-suspend settings and query efficiency directly shape the bill.
