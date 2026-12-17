---
topic: REST
links:
  - {title: "Tesis de Fielding, capítulo 5: REST", url: "https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm"}
  - {title: "REST en Wikipedia", url: "https://es.wikipedia.org/wiki/Transferencia_de_Estado_Representacional"}
---
REST, sigla de Representational State Transfer, es un estilo arquitectónico para sistemas distribuidos de hipermedia descrito por Roy Fielding en su tesis doctoral de 2000. Define un conjunto de restricciones, entre ellas la separación entre cliente y servidor, interacciones sin estado, respuestas cacheables, un sistema en capas y una interfaz uniforme, bajo las cuales los clientes manipulan recursos identificados por URI mediante representaciones como documentos JSON. La propia web es el ejemplo de referencia de este estilo.

En el trabajo de backend y de datos, REST es el enfoque habitual para diseñar API HTTP: los recursos son sustantivos en la URL, los métodos HTTP estándar expresan la intención (GET lee, POST crea, PUT y PATCH actualizan, DELETE elimina) y los códigos de estado informan el resultado. La ausencia de estado significa que cada solicitud lleva todo lo que el servidor necesita, lo que facilita el escalado horizontal y el uso de caché. Conviene saber qué métodos son seguros e idempotentes, porque eso define la política de reintentos, y que muchas API llamadas RESTful omiten la restricción de hipermedia; alternativas como GraphQL y gRPC cambian parte de la simplicidad de REST por consultas flexibles o contratos binarios eficientes.
