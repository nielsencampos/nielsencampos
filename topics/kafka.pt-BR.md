---
topic: Kafka
links:
  - {title: "Documentação do Apache Kafka", url: "https://kafka.apache.org/documentation/"}
---
O Apache Kafka é uma plataforma distribuída de código aberto para streaming de eventos. Seu núcleo é um log de commits particionado e replicado: os producers acrescentam registros a tópicos, cada tópico é dividido em partições distribuídas entre os brokers, e os consumers leem essas partições no próprio ritmo, controlando offsets. Como os registros ficam retidos por um período configurável, em vez de serem apagados na entrega, vários consumidores independentes podem ler o mesmo stream, reprocessar o histórico ou se recuperar depois de uma falha. Os consumer groups dividem as partições entre instâncias para escalar a leitura horizontalmente.

Em arquiteturas de dados e de backend, o Kafka desacopla serviços por meio de eventos, recebe streams de change data capture de bancos de dados pelo Kafka Connect e por ferramentas como o Debezium, e leva dados para data lakes, data warehouses e processadores de stream como Kafka Streams, Apache Flink ou Spark Structured Streaming. Desde o Kafka 4.0, lançado em 2025, os clusters rodam apenas no modo KRaft, com os metadados geridos pelos próprios controllers do Kafka baseados em Raft, e o ZooKeeper deixou de ser suportado. É preciso escolher as chaves de partição com cuidado, já que a ordem só é garantida por partição, e entender as semânticas de entrega, de at-least-once a exactly-once com producers idempotentes e transações.
