---
topic: Data Streaming
links:
  - {title: "Introdução ao Apache Kafka (em inglês)", url: "https://kafka.apache.org/intro"}
  - {title: "Processamento de streams e tempo (Apache Flink, em inglês)", url: "https://nightlies.apache.org/flink/flink-docs-stable/docs/concepts/time/"}
---
Data streaming é a captura, o transporte e o processamento contínuos de registros à medida que são produzidos, em vez de reuni-los em lotes periódicos. Ele encurta o tempo entre um evento e a ação ou o relatório que depende dele, o que importa em monitoramento, detecção de fraudes, dashboards operacionais e sincronização entre sistemas. Um pipeline típico tem produtores que publicam eventos, um log durável, como o Apache Kafka, que os armazena, e consumidores que os validam, transformam e carregam em um banco de dados, data warehouse ou data lake, por conta própria ou com um motor como Apache Flink ou Spark Structured Streaming.

A parte difícil é manter os dados corretos quando algo falha. O consumidor registra a sua posição no stream, e a ordem em que salva os dados e a posição decide se uma queda perde ou repete registros. As soluções comuns são escritas idempotentes ou gravar os resultados e o offset na mesma transação, para que cada registro tenha efeito uma única vez. Outros conceitos importantes são o particionamento, que define os limites de ordenação e paralelismo, o controle de fluxo quando os consumidores se atrasam, o tratamento de registros inválidos e a diferença entre o tempo do evento e o tempo de processamento, com marcas de progresso para dados atrasados. Operar streaming custa mais do que operar lotes, então ele compensa quando ter dados recentes tem valor real.
