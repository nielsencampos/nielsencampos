---
topic: Change Data Capture
links:
  - {title: "Change data capture (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Change_data_capture"}
  - {title: "Documentación de Debezium (en inglés)", url: "https://debezium.io/documentation/"}
---
Change data capture (CDC) es un conjunto de técnicas para detectar las inserciones, actualizaciones y eliminaciones realizadas en una base de datos y entregarlas como un stream de eventos de cambio a otros sistemas. Resuelve el problema de mantener data warehouses, data lakes, índices de búsqueda, cachés y microservicios sincronizados con una base de datos operacional sin copiar tablas completas una y otra vez, lo cual es lento, costoso y sobrecarga el origen. CDC es una base común para la analítica casi en tiempo real, las arquitecturas orientadas a eventos, la replicación y las migraciones de datos incrementales.

Existen dos enfoques principales. El CDC basado en consultas revisa periódicamente las tablas en busca de filas cuya columna de timestamp o de versión cambió; es simple, pero no detecta eliminaciones físicas, agrega carga al origen y depende de columnas de control confiables. El CDC basado en logs lee el propio log de transacciones de la base de datos, como el binlog de MySQL o el write-ahead log de PostgreSQL, y captura cada cambio confirmado, en orden y con bajo overhead. Debezium es una herramienta open source muy utilizada de CDC basado en logs, que normalmente publica los eventos en Kafka. Hay que manejar snapshots iniciales, cambios de esquema, orden y entrega at-least-once, que exige consumidores idempotentes.
