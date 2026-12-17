---
topic: Microsoft Fabric
logo: logos/blocks.svg
links:
  - {title: "What is Microsoft Fabric?", url: "https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview"}
---
Microsoft Fabric is a software-as-a-service analytics platform, generally available since November 2023, that brings data integration, engineering, warehousing, data science, real-time analytics and business intelligence into one environment with shared capacity, security and governance. Its workloads include Data Factory, Data Engineering with Apache Spark, Data Warehouse, Data Science, Real-Time Intelligence, databases and Power BI, all working over the same data instead of separate services that must be wired together.

At its core is OneLake, a single tenant-wide logical data lake built on Azure Data Lake Storage Gen2, where tables are stored in the open Delta Lake format so that Spark, SQL and Power BI read the same copy. Shortcuts expose data in ADLS, Amazon S3 or Google Cloud Storage without moving it, and mirroring replicates operational databases into OneLake. Practitioners should understand the capacity-based pricing model, in which all workloads draw from a shared pool of compute units, and the workspace model that governs access and lifecycle.
