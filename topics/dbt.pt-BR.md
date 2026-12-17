---
topic: dbt
links:
  - {title: "O que é o dbt?", url: "https://docs.getdbt.com/docs/about/overview"}
---
O dbt (data build tool) é um framework de transformação para analytics engineering. Cada modelo é uma instrução SELECT, escrita em SQL com templates Jinja, e o dbt compila esses modelos em tabelas ou views dentro do data warehouse, resolvendo as dependências entre eles por meio da função `ref` para montar um grafo acíclico dirigido. Ele cuida do T do ELT: os dados chegam brutos a uma plataforma como Snowflake, BigQuery, Databricks ou PostgreSQL, e o dbt os transforma em modelos testados e documentados. Junto vêm práticas de engenharia de software: controle de versão, revisão de código, testes automatizados, ambientes separados e documentação gerada com linhagem.

O projeto existe em várias formas. O dbt Core é a ferramenta de linha de comando original, de código aberto e sob a licença Apache 2.0; a dbt platform, antes chamada dbt Cloud, é o serviço gerenciado que acrescenta IDE web, agendamento de jobs, CI e recursos de governança; e o dbt Fusion engine é uma reescrita em Rust que compila o SQL localmente, detectando consultas inválidas antes que cheguem ao data warehouse, e atingiu disponibilidade geral como dbt v2 em setembro de 2026. Em junho de 2026, a dbt Labs concluiu a fusão com a Fivetran. Quem trabalha com dbt precisa dominar as materializações (view, table, incremental, ephemeral), já que os modelos incrementais trocam simplicidade por um custo menor em tabelas grandes.
