---
topic: Change Data Capture
logo: logos/history.svg
links:
  - {title: "Change data capture (Wikipedia)", url: "https://en.wikipedia.org/wiki/Change_data_capture"}
  - {title: "Debezium documentation", url: "https://debezium.io/documentation/"}
---
Change data capture (CDC) is a set of techniques for detecting the inserts, updates and deletes made to a database and delivering them as a stream of change events to other systems. It solves the problem of keeping warehouses, lakes, search indexes, caches and microservices in sync with an operational database without repeatedly copying entire tables, which is slow, costly and puts load on the source. CDC is a common foundation for near-real-time analytics, event-driven architectures, replication and incremental data migrations.

There are two main approaches. Query-based CDC periodically polls tables for rows whose timestamp or version column has changed; it is simple but misses hard deletes, adds load to the source and depends on reliable change columns. Log-based CDC reads the database's own transaction log, such as the MySQL binlog or the PostgreSQL write-ahead log, capturing every committed change in order with low overhead. Debezium is a widely used open-source log-based tool, typically publishing events to Kafka. Practitioners must handle initial snapshots, schema changes, ordering, and at-least-once delivery that requires idempotent consumers.
