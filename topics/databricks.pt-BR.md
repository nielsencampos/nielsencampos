---
topic: Databricks
links:
  - {title: "Documentação da Databricks", url: "https://docs.databricks.com/"}
---
A Databricks é uma plataforma de dados e IA em nuvem, disponível na AWS, no Azure e no Google Cloud, criada pelos autores originais do Apache Spark. Ela popularizou a arquitetura lakehouse, que mantém os dados em formatos abertos, como Delta Lake e Apache Iceberg, em armazenamento de objetos de baixo custo, ao mesmo tempo que oferece transações, validação de esquema e desempenho que antes exigiam um data warehouse separado. Sobre essa camada de armazenamento, ela reúne em um único workspace clusters Spark gerenciados e computação serverless, SQL warehouses, notebooks, orquestração de jobs, streaming e ferramentas de machine learning.

Engenheiros de dados usam a Databricks para construir pipelines de ingestão e transformação, muitas vezes organizados nas camadas bronze, silver e gold (a arquitetura medalhão), e para disponibilizar as mesmas tabelas a analistas pelo Databricks SQL e a cientistas de dados por meio de notebooks e do MLflow. O Unity Catalog oferece governança centralizada entre workspaces, e o Lakeflow cobre ingestão, pipelines declarativos e orquestração de jobs. Os principais trade-offs envolvem custo e operação: escolher entre clusters clássicos e computação serverless, dimensioná-los corretamente e manter a organização física das tabelas saudável, com compactação e clustering, para que as consultas continuem rápidas e baratas.
