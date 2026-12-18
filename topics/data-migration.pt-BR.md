---
topic: Data Migration
links:
  - {title: "Migração de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_migration"}
---
Migração de dados é o processo de mover dados de um sistema, formato ou local para outro, por exemplo, de um banco on-premises para a nuvem, entre engines de banco de dados, de uma aplicação legada para uma nova ou de um data warehouse antigo para um lakehouse. Em geral, faz parte de um esforço maior de modernização ou consolidação, e é arriscada porque as operações do negócio dependem de os dados estarem completos, corretos e disponíveis durante toda a mudança. Além de copiar bytes, uma migração costuma envolver o mapeamento de schemas, a conversão de tipos e codificações, a limpeza dos dados e a reescrita das consultas e pipelines que dependem deles.

Estratégias comuns incluem a virada única (big bang) durante uma janela de indisponibilidade planejada e as migrações em fases ou contínuas, em que uma carga inicial em massa é seguida de replicação contínua, muitas vezes via change data capture, até que o destino possa assumir com indisponibilidade mínima. Os resultados são validados com contagens de linhas, checksums e reconciliação de métricas de negócio, os sistemas antigo e novo rodam em paralelo sempre que possível e existe um plano de rollback. O trade-off central é entre a simplicidade de uma virada única e o menor risco e indisponibilidade de uma abordagem incremental, que é mais complexa de operar.
