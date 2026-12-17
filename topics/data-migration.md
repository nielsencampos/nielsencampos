---
topic: Data Migration
logo: logos/arrow-right-left.svg
links:
  - {title: "Data migration (Wikipedia)", url: "https://en.wikipedia.org/wiki/Data_migration"}
---
Data migration is the process of moving data from one system, format or location to another, for example from an on-premises database to the cloud, between database engines, from a legacy application to a new one, or from an old warehouse to a lakehouse. It is usually part of a larger modernization or consolidation effort, and it is risky because business operations depend on the data being complete, correct and available throughout the move. Beyond copying bytes, a migration often involves mapping schemas, converting types and encodings, cleaning data and rewriting the queries and pipelines that depend on it.

Common strategies include a big-bang cutover during a planned downtime window and phased or trickle migrations, where an initial bulk load is followed by continuous replication, often via change data capture, until the target can take over with minimal downtime. Practitioners validate results with row counts, checksums and reconciliation of business metrics, run old and new systems in parallel when possible, and keep a rollback plan. The key trade-off is between the simplicity of a single cutover and the lower risk and downtime of an incremental approach that is more complex to operate.
