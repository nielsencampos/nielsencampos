---
topic: PostgreSQL
logo: logos/postgresql.svg
links:
  - {title: "PostgreSQL documentation", url: "https://www.postgresql.org/docs/current/"}
---
PostgreSQL is an open-source object-relational database system known for standards compliance, reliability and extensibility. It provides full ACID transactions, multiversion concurrency control (MVCC) so readers and writers do not block each other, a rich SQL dialect with window functions and common table expressions, and data types that go beyond the relational basics, such as JSONB, arrays, ranges and full-text search. Its extension mechanism allows projects such as PostGIS for geospatial data and pgvector for vector similarity search to add new types, indexes and functions.

In backend work, PostgreSQL is a common default for transactional application databases, and it is offered as a managed service by every major cloud provider. In data work it serves as a source system for change data capture through logical replication, as a metadata store for tools such as Airflow, and as a small analytical database. Practitioners should understand how MVCC leaves dead row versions that autovacuum must clean up, how to read query plans with EXPLAIN ANALYZE, how to choose among B-tree, GIN, GiST and BRIN indexes, and when to add connection pooling.
