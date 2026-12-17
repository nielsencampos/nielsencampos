---
topic: PostgreSQL
links:
  - {title: "Documentação do PostgreSQL", url: "https://www.postgresql.org/docs/current/"}
---
O PostgreSQL é um sistema de banco de dados objeto-relacional de código aberto, conhecido pela aderência a padrões, pela confiabilidade e pela extensibilidade. Ele oferece transações ACID completas, controle de concorrência multiversão (MVCC), para que leituras e escritas não bloqueiem umas às outras, um dialeto SQL rico com funções de janela e common table expressions, e tipos de dados que vão além do relacional básico, como JSONB, arrays, intervalos (ranges) e busca textual. Seu mecanismo de extensões permite que projetos como o PostGIS, para dados geoespaciais, e o pgvector, para busca por similaridade vetorial, acrescentem novos tipos, índices e funções.

No backend, o PostgreSQL é uma escolha padrão comum para bancos transacionais de aplicações e é oferecido como serviço gerenciado por todos os grandes provedores de nuvem. Em dados, ele serve como sistema de origem para change data capture por meio da replicação lógica, como banco de metadados de ferramentas como o Airflow e como banco analítico de pequeno porte. É importante entender como o MVCC deixa versões mortas de linhas que o autovacuum precisa limpar, como ler planos de consulta com EXPLAIN ANALYZE, como escolher entre índices B-tree, GIN, GiST e BRIN e quando adotar um pool de conexões.
