---
topic: MySQL
links:
  - {title: "Documentação do MySQL", url: "https://dev.mysql.com/doc/"}
---
O MySQL é um sistema de gerenciamento de banco de dados relacional de código aberto, desenvolvido pela Oracle, com uma edição comercial enterprise ao lado do servidor community licenciado sob a GPL. Ele se tornou um dos bancos de dados mais usados na web como parte da clássica stack LAMP e continua sendo uma escolha comum para backends transacionais de aplicações, graças à operação simples, ao amplo suporte de hospedagem e à replicação madura. Seu storage engine padrão, o InnoDB, oferece transações ACID, bloqueio no nível de linha, MVCC e um índice clusterizado pela chave primária, o que torna o desenho da chave primária importante para o desempenho.

No backend e em dados, o MySQL costuma guardar os dados operacionais de que as plataformas analíticas precisam: seu binary log alimenta ferramentas de change data capture como o Debezium, que enviam as mudanças para o Kafka, data lakes e data warehouses. Os padrões de escala incluem réplicas de leitura, Group Replication e InnoDB Cluster para alta disponibilidade, e sharding por camadas externas como o Vitess. Ofertas gerenciadas como Amazon RDS e Aurora, Azure Database for MySQL e Google Cloud SQL são muito difundidas. O MariaDB nasceu como um fork do MySQL e continua amplamente compatível, embora os dois tenham se distanciado com o tempo.
