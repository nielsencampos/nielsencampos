---
topic: Data Streaming
links:
  - {title: "Introducción a Apache Kafka (en inglés)", url: "https://kafka.apache.org/intro"}
  - {title: "Procesamiento de streams y tiempo (Apache Flink, en inglés)", url: "https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/"}
---
Data streaming es la captura, el transporte y el procesamiento continuos de registros a medida que se producen, en lugar de reunirlos en lotes periódicos. Acorta el tiempo entre un evento y la acción o el informe que depende de él, lo que importa en el monitoreo, la detección de fraudes, los tableros operativos y la sincronización entre sistemas. Un pipeline típico tiene productores que publican eventos, un log durable, como Apache Kafka, que los almacena, y consumidores que los validan, transforman y cargan en una base de datos, un data warehouse o un data lake, por su cuenta o con un motor como Apache Flink o Spark Structured Streaming.

Lo difícil es mantener los datos correctos cuando algo falla. El consumidor registra su posición en el stream, y el orden en que guarda los datos y la posición decide si una caída pierde o repite registros. Las soluciones comunes son las escrituras idempotentes o guardar los resultados y el offset en la misma transacción, para que cada registro tenga efecto una sola vez. Otros conceptos importantes son el particionamiento, que define los límites del orden y del paralelismo, el control de flujo cuando los consumidores se atrasan, el manejo de registros inválidos y la diferencia entre el tiempo del evento y el tiempo de procesamiento, con marcas de progreso para los datos tardíos. Operar streaming cuesta más que operar lotes, así que conviene cuando tener datos recientes aporta un valor real.
