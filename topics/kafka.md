---
topic: Kafka
logo: logos/apache-kafka.svg
links:
  - {title: "Apache Kafka documentation", url: "https://kafka.apache.org/documentation/"}
---
Apache Kafka is an open-source distributed event streaming platform. At its core is a partitioned, replicated commit log: producers append records to topics, each topic is split into partitions spread across brokers, and consumers read those partitions at their own pace by tracking offsets. Because records are retained for a configurable period rather than deleted on delivery, many independent consumers can read the same stream, replay history or catch up after a failure. Consumer groups divide partitions among instances to scale reading horizontally.

In data and backend architectures, Kafka decouples services through events, feeds change data capture streams from databases via Kafka Connect and tools such as Debezium, and moves data into lakes, warehouses and stream processors such as Kafka Streams, Apache Flink or Spark Structured Streaming. Since Kafka 4.0, released in 2025, clusters run only in KRaft mode, with metadata managed by Kafka's own Raft-based controllers, and ZooKeeper is no longer supported. Practitioners must choose partition keys carefully, since ordering is guaranteed only within a partition, and understand delivery semantics, from at-least-once to exactly-once with idempotent producers and transactions.
