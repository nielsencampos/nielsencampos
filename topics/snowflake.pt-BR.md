---
topic: Snowflake
links:
  - {title: "Documentação do Snowflake", url: "https://docs.snowflake.com/"}
---
Snowflake é uma plataforma de dados em nuvem oferecida como serviço totalmente gerenciado na AWS, no Azure e no Google Cloud. Seu núcleo é um data warehouse SQL cuja arquitetura separa armazenamento de processamento: os dados ficam em um repositório central, colunar e comprimido, enquanto as consultas rodam em virtual warehouses independentes, que podem ser redimensionados, suspensos e retomados sob demanda. Isso elimina boa parte do ajuste fino, da criação de índices e do planejamento de capacidade exigidos pelos data warehouses tradicionais, e permite que várias equipes consultem os mesmos dados sem disputar recursos.

Na engenharia de dados, o Snowflake costuma ficar no centro de uma stack ELT: ferramentas de ingestão ou o Snowpipe carregam os dados brutos, o dbt ou tarefas SQL os transformam dentro da própria plataforma, e as ferramentas de BI leem as tabelas modeladas. Recursos como Time Travel, clonagem sem cópia (zero-copy cloning), compartilhamento seguro de dados, dados semiestruturados em colunas VARIANT e o Snowpark para Python ampliam seu uso além do SQL puro. O principal ponto de atenção é o controle de custos: o processamento é cobrado por segundo de warehouse ligado, então o dimensionamento, a suspensão automática e a eficiência das consultas definem diretamente a fatura.
