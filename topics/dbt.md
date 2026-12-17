---
topic: dbt
logo: logos/workflow.svg
links:
  - {title: "What is dbt?", url: "https://docs.getdbt.com/docs/about/overview"}
---
dbt (data build tool) is a transformation framework for analytics engineering. Each model is a SELECT statement, written in SQL with Jinja templating, and dbt compiles the models into tables or views inside the warehouse, resolving dependencies between them through the `ref` function to build a directed acyclic graph. It covers the T in ELT: data is loaded raw into a platform such as Snowflake, BigQuery, Databricks or PostgreSQL, and dbt turns it into tested, documented models. Software engineering practices come with it: version control, code review, automated tests, environments and generated documentation with lineage.

The project ships in several forms. dbt Core is the original open-source command-line tool, released under the Apache 2.0 license; the dbt platform, formerly called dbt Cloud, is the managed service that adds a web IDE, job scheduling, CI and governance features; and the dbt Fusion engine is a rewrite in Rust that compiles SQL locally, catching invalid queries before they reach the warehouse, and reached general availability as dbt v2 in September 2026. In June 2026 dbt Labs completed its merger with Fivetran. Practitioners should understand materializations (view, table, incremental, ephemeral), since incremental models trade simplicity for lower cost on large tables.
