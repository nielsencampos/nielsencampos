---
topic: PostgreSQL
links:
  - {title: "Documentación de PostgreSQL", url: "https://www.postgresql.org/docs/current/"}
---
PostgreSQL es un sistema de base de datos objeto-relacional de código abierto, conocido por su apego a los estándares, su confiabilidad y su extensibilidad. Ofrece transacciones ACID completas, control de concurrencia multiversión (MVCC), para que las lecturas y las escrituras no se bloqueen entre sí, un dialecto SQL completo con funciones de ventana y common table expressions, y tipos de datos que van más allá de lo relacional básico, como JSONB, arreglos, rangos y búsqueda de texto completo. Su mecanismo de extensiones permite que proyectos como PostGIS, para datos geoespaciales, y pgvector, para búsqueda por similitud vectorial, agreguen nuevos tipos, índices y funciones.

En el backend, PostgreSQL es una opción predeterminada habitual para las bases de datos transaccionales de aplicaciones, y todos los grandes proveedores de nube lo ofrecen como servicio administrado. En el trabajo con datos, funciona como sistema de origen para change data capture mediante la replicación lógica, como base de metadatos de herramientas como Airflow y como base analítica de pequeña escala. Conviene entender cómo el MVCC deja versiones muertas de filas que el autovacuum debe limpiar, cómo leer planes de consulta con EXPLAIN ANALYZE, cómo elegir entre índices B-tree, GIN, GiST y BRIN, y cuándo agregar un pool de conexiones.
