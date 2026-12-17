---
topic: Data Migration
links:
  - {title: "Migración de datos (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Data_migration"}
---
La migración de datos es el proceso de mover datos de un sistema, formato o ubicación a otro, por ejemplo de una base de datos on-premises a la nube, entre motores de bases de datos, de una aplicación heredada a una nueva o de un data warehouse antiguo a un lakehouse. Por lo general forma parte de un esfuerzo mayor de modernización o consolidación, y es riesgosa porque las operaciones del negocio dependen de que los datos estén completos, correctos y disponibles durante todo el traslado. Además de copiar bytes, una migración suele implicar el mapeo de esquemas, la conversión de tipos y codificaciones, la limpieza de datos y la reescritura de las consultas y pipelines que dependen de ellos.

Las estrategias comunes incluyen el corte único (big bang) durante una ventana de inactividad planificada y las migraciones por fases o continuas, en las que una carga masiva inicial va seguida de replicación continua, a menudo mediante change data capture, hasta que el destino puede asumir la operación con una inactividad mínima. Los resultados se validan con conteos de filas, checksums y conciliación de métricas de negocio, los sistemas anterior y nuevo se ejecutan en paralelo cuando es posible y se mantiene un plan de reversión. El trade-off central está entre la simplicidad de un corte único y el menor riesgo e inactividad de un enfoque incremental, que es más complejo de operar.
