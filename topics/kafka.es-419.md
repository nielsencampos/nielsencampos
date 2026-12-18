---
topic: Kafka
links:
  - {title: "Documentación de Apache Kafka", url: "https://kafka.apache.org/documentation/"}
---
Apache Kafka es una plataforma distribuida de código abierto para streaming de eventos. Su núcleo es un log de commits particionado y replicado: los producers agregan registros a tópicos, cada tópico se divide en particiones distribuidas entre los brokers, y los consumers leen esas particiones a su propio ritmo, controlando los offsets. Como los registros se conservan durante un período configurable, en lugar de borrarse al entregarse, muchos consumidores independientes pueden leer el mismo stream, reprocesar el historial o ponerse al día después de una falla. Los consumer groups reparten las particiones entre instancias para escalar la lectura horizontalmente.

En las arquitecturas de datos y de backend, Kafka desacopla servicios mediante eventos, recibe streams de change data capture desde bases de datos con Kafka Connect y herramientas como Debezium, y lleva datos a data lakes, data warehouses y procesadores de streams como Kafka Streams, Apache Flink o Spark Structured Streaming. Desde Kafka 4.0, lanzado en 2025, los clústeres funcionan solo en modo KRaft, con los metadatos administrados por los propios controllers de Kafka basados en Raft, y ZooKeeper ya no es compatible. Hay que elegir con cuidado las claves de partición, ya que el orden solo se garantiza dentro de una partición, y entender las semánticas de entrega, desde at-least-once hasta exactly-once con producers idempotentes y transacciones.
