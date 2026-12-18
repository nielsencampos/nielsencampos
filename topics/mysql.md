---
topic: MySQL
logo: logos/mysql.svg
links:
  - {title: "MySQL documentation", url: "https://dev.mysql.com/doc/"}
---
MySQL is an open-source relational database management system developed by Oracle, with a commercial enterprise edition alongside the GPL-licensed community server. It became one of the most widely used databases on the web as part of the classic LAMP stack, and it remains a common choice for transactional application backends thanks to its simple operation, broad hosting support and mature replication. Its default storage engine, InnoDB, provides ACID transactions, row-level locking, MVCC and a clustered primary-key index, which makes primary-key design important for performance.

In backend and data work, MySQL often holds the operational data that analytical platforms need: its binary log feeds change data capture tools such as Debezium, which stream changes into Kafka, data lakes and warehouses. Scaling patterns include read replicas, Group Replication and InnoDB Cluster for high availability, and sharding through external layers such as Vitess. Managed offerings such as Amazon RDS and Aurora, Azure Database for MySQL and Google Cloud SQL are widespread. MariaDB began as a fork of MySQL and remains largely compatible, though the two have diverged over time.
