---
topic: Data Engineering
links:
  - {title: "Engenharia de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_engineering"}
---
Engenharia de dados é a prática de projetar, construir e manter os sistemas que levam os dados brutos de onde são produzidos até onde podem ser analisados e usados. Engenheiros de dados escrevem pipelines que extraem dados de bancos, APIs, arquivos e streams de eventos, transformam esses dados em datasets limpos e bem modelados e os carregam em data warehouses, data lakes ou lakehouses para analytics, relatórios e machine learning. A área fica entre a engenharia de software e a análise de dados, e existe porque dados úteis raramente estão no formato, no lugar ou na qualidade certos no momento em que são necessários.

O trabalho típico combina SQL e uma linguagem de uso geral, como Python ou Scala, com orquestradores como Airflow ou Dagster, engines de processamento como Spark, ferramentas de transformação como dbt e plataformas de streaming como Kafka. As preocupações centrais incluem jobs idempotentes e reexecutáveis, carga incremental, evolução de schema, checagens de qualidade, linhagem e controle de custos. Um trade-off recorrente é entre ETL, que transforma os dados antes de carregá-los, e ELT, que carrega os dados brutos primeiro e os transforma dentro do sistema de destino, a abordagem dominante nos data warehouses modernos em nuvem.
