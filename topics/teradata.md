---
topic: Teradata
logo: logos/teradata.svg
links:
  - {title: "Teradata documentation", url: "https://docs.teradata.com/"}
  - {title: "Teradata platform overview", url: "https://www.teradata.com/Platform"}
---
Teradata is a relational database and analytics platform designed from its origins for massively parallel processing (MPP) of very large data warehouses. Its shared-nothing architecture spreads each table's rows across many parallel units of work, called AMPs, by hashing the primary index, so that scans, joins and aggregations run in parallel on every unit. For decades, it has been a common choice of enterprise data warehouse in banking, telecommunications, retail and airlines, where many concurrent users run complex SQL over integrated historical data, with workload management to balance their competing queries.

Today Teradata runs on premises and as managed cloud offerings on the major hyperscalers, and in July 2026 the company made its Autonomous Knowledge Platform generally available across cloud and on-premises deployments, positioning the database as a governed foundation for AI workloads. For practitioners, performance depends on choosing primary indexes that distribute data evenly and let joins run locally, collecting statistics that help the optimizer pick good plans, and avoiding skew, which leaves most of the work to a few AMPs. Many modernization projects involve migrating Teradata SQL, BTEQ scripts and load utilities to cloud lakehouses.
