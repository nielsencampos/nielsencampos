---
topic: Data Streaming
logo: logos/workflow.svg
links:
  - {title: "Introduction to Apache Kafka", url: "https://kafka.apache.org/intro"}
  - {title: "Timely stream processing (Apache Flink)", url: "https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/"}
---
Data streaming is the continuous capture, transport and processing of records as they are produced, instead of collecting them into periodic batches. It shortens the time between an event and the action or report that depends on it, which matters for monitoring, fraud detection, operational dashboards and keeping systems in sync. A typical pipeline has producers that publish events, a durable log such as Apache Kafka that stores them, and consumers that validate, transform and load them into a database, warehouse or lake, on their own or through an engine such as Apache Flink or Spark Structured Streaming.

The hard part is correctness when something fails. A consumer records its position in the stream, and the order in which it saves data and position decides whether a crash loses or repeats records. Common answers are idempotent writes, or storing the results and the offset in the same transaction, so that each record takes effect once. Other concepts to know are partitioning, which sets the limits of ordering and parallelism, flow control when consumers fall behind, handling of invalid records, and the difference between event time and processing time, with progress markers for late data. Streaming costs more to operate than batch, so it is worth it when the freshness of the data has real value.
