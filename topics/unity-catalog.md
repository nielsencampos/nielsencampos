---
topic: Unity Catalog
logo: logos/databricks.svg
links:
  - {title: "What is Unity Catalog? (Databricks)", url: "https://docs.databricks.com/aws/en/data-governance/unity-catalog/"}
  - {title: "Unity Catalog open-source project", url: "https://www.unitycatalog.io/"}
---
Unity Catalog is a unified governance layer for data and AI assets, created by Databricks. It organizes tables, views, volumes for unstructured files, functions and machine learning models in a three-level namespace (catalog, schema, object) and applies access control, auditing, lineage and discovery to all of them from one place, across every workspace attached to the same metastore. It replaced the per-workspace Hive metastore and table ACLs that earlier Databricks deployments relied on.

In practice, platform teams use Unity Catalog to grant privileges to groups with standard SQL, to define row filters and column masks for sensitive data, to manage external locations and storage credentials, and to trace column-level lineage from source to dashboard. In June 2024 Databricks open-sourced Unity Catalog under the Apache 2.0 license and contributed it to the LF AI & Data Foundation; the open-source server implements its own API and the Apache Iceberg REST catalog API, so other engines can read the same governed tables. The managed Databricks version still offers features that the open-source project does not.
