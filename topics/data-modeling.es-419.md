---
topic: Data Modeling
links:
  - {title: "Modelado de datos (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Data_modeling"}
  - {title: "Modelado dimensional (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Dimensional_modeling"}
---
El modelado de datos es el proceso de definir cómo se estructuran, relacionan y restringen los datos, para que los sistemas los almacenen de forma consistente y las personas puedan entenderlos y consultarlos. Los modelos suelen construirse en tres niveles: un modelo conceptual, que captura las entidades de negocio y sus relaciones; un modelo lógico, que agrega atributos, claves y reglas sin depender de un producto; y un modelo físico, que traslada todo a tablas, columnas, tipos, índices y particiones en una base de datos específica. Un buen modelo hace explícito el significado de los datos y evita ambigüedades mucho antes de escribir cualquier consulta.

Cada tipo de carga de trabajo pide un estilo distinto. Los sistemas operacionales suelen usar modelos normalizados, a menudo hasta la tercera forma normal, para evitar redundancia y anomalías de actualización. Los sistemas analíticos con frecuencia usan el modelado dimensional de la tradición Kimball, con tablas de hechos de eventos medibles rodeadas de tablas de dimensiones descriptivas en esquemas de estrella o de copo de nieve, incluidas dimensiones lentamente cambiantes para conservar el historial. Data Vault separa claves de negocio, relaciones y atributos descriptivos en hubs, links y satellites, y favorece la auditabilidad y la integración incremental de muchas fuentes. El trade-off siempre está entre la simplicidad de las consultas, la flexibilidad ante cambios y el costo de almacenamiento o procesamiento.
