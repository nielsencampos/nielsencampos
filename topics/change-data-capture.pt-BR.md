---
topic: Change Data Capture
links:
  - {title: "Change data capture (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Change_data_capture"}
  - {title: "Documentação do Debezium (em inglês)", url: "https://debezium.io/documentation/"}
---
Change data capture (CDC) é um conjunto de técnicas para detectar as inserções, atualizações e exclusões feitas em um banco de dados e entregá-las como um stream de eventos de mudança para outros sistemas. Ele resolve o problema de manter data warehouses, data lakes, índices de busca, caches e microsserviços sincronizados com um banco operacional sem copiar tabelas inteiras repetidamente, o que é lento, caro e sobrecarrega a origem. O CDC é uma base comum para analytics quase em tempo real, arquiteturas orientadas a eventos, replicação e migrações de dados incrementais.

Há duas abordagens principais. O CDC baseado em consultas verifica periodicamente as tabelas em busca de linhas cuja coluna de timestamp ou de versão mudou; é simples, mas não enxerga exclusões físicas, gera carga na origem e depende de colunas de controle confiáveis. O CDC baseado em log lê o próprio log de transações do banco, como o binlog do MySQL ou o write-ahead log do PostgreSQL, capturando cada mudança confirmada, na ordem, com baixo overhead. Muito usado, o Debezium é uma ferramenta open source de CDC baseado em log que normalmente envia os eventos ao Kafka. É preciso lidar com snapshots iniciais, mudanças de schema, ordenação e entrega at-least-once, que exige consumidores idempotentes.
