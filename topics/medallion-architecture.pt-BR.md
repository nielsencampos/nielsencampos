---
topic: Medallion Architecture
links:
  - {title: "O que é a arquitetura medallion do lakehouse? (Databricks, em inglês)", url: "https://docs.databricks.com/aws/en/lakehouse/medallion"}
---
A medallion architecture é um padrão de design de dados para organizar um lakehouse em camadas de qualidade crescente, normalmente chamadas de bronze, silver e gold. A camada bronze armazena os dados brutos como foram ingeridos de fontes como bancos de dados, arquivos, APIs e streams de eventos, mantidos próximos do formato original para poderem ser reprocessados ou auditados. Na camada silver ficam os dados limpos, validados, deduplicados e padronizados, e a camada gold contém tabelas curadas, muitas vezes agregadas, moldadas para usos de negócio específicos, como relatórios, analytics e features de machine learning.

O padrão foi popularizado pela Databricks, mas é uma abordagem geral que funciona com qualquer formato de tabela ou engine de lakehouse, e lembra as antigas camadas de staging, integração e apresentação dos data warehouses. Seu valor está nos contratos claros entre as camadas, no processamento incremental e na possibilidade de reconstruir as tabelas a jusante a partir do histórico bruto. Quem trabalha com ele deve tratar as três camadas como uma diretriz, não como regra: alguns pipelines precisam de etapas intermediárias extras, enquanto uma divisão rígida em todo lugar pode aumentar o custo de armazenamento, a latência e a lógica duplicada.
