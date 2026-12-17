---
topic: Snowflake
links:
  - {title: "Documentación de Snowflake", url: "https://docs.snowflake.com/"}
---
Snowflake es una plataforma de datos en la nube que se ofrece como servicio totalmente administrado en AWS, Azure y Google Cloud. Su núcleo es un data warehouse SQL cuya arquitectura separa el almacenamiento del cómputo: los datos residen en un repositorio central, columnar y comprimido, mientras que las consultas se ejecutan en virtual warehouses independientes que se pueden redimensionar, suspender y reanudar según la demanda. Esto elimina gran parte del ajuste, la creación de índices y la planificación de capacidad que exigían los data warehouses tradicionales, y permite que varios equipos consulten los mismos datos sin competir por recursos.

En la ingeniería de datos, Snowflake suele ocupar el centro de un stack ELT: las herramientas de ingesta o Snowpipe cargan los datos crudos, dbt o tareas SQL los transforman dentro de la plataforma y las herramientas de BI leen las tablas modeladas. Funciones como Time Travel, la clonación sin copia (zero-copy cloning), el uso compartido seguro de datos, los datos semiestructurados en columnas VARIANT y Snowpark para Python amplían su uso más allá del SQL puro. La principal consideración es el control de costos: el cómputo se factura por segundo de warehouse encendido, por lo que el tamaño de los warehouses, la suspensión automática y la eficiencia de las consultas determinan directamente la factura.
