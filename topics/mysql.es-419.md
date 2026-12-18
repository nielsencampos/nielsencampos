---
topic: MySQL
links:
  - {title: "Documentación de MySQL", url: "https://dev.mysql.com/doc/"}
---
MySQL es un sistema de gestión de bases de datos relacionales de código abierto, desarrollado por Oracle, con una edición comercial enterprise junto al servidor community con licencia GPL. Se convirtió en una de las bases de datos más usadas en la web como parte del clásico stack LAMP y sigue siendo una opción común para backends transaccionales de aplicaciones, gracias a su operación sencilla, su amplio soporte de hosting y su replicación madura. Su motor de almacenamiento predeterminado, InnoDB, ofrece transacciones ACID, bloqueo a nivel de fila, MVCC y un índice agrupado por la clave primaria, lo que vuelve importante el diseño de la clave primaria para el rendimiento.

En el backend y en el trabajo con datos, MySQL suele guardar los datos operativos que necesitan las plataformas analíticas: su binary log alimenta herramientas de change data capture como Debezium, que envían los cambios a Kafka, data lakes y data warehouses. Los patrones de escalamiento incluyen réplicas de lectura, Group Replication e InnoDB Cluster para alta disponibilidad, y sharding mediante capas externas como Vitess. Las ofertas administradas como Amazon RDS y Aurora, Azure Database for MySQL y Google Cloud SQL están muy extendidas. MariaDB nació como un fork de MySQL y sigue siendo ampliamente compatible, aunque ambos se han ido distanciando con el tiempo.
