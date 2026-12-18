---
topic: Technical Documentation
links:
  - {title: "Diátaxis", url: "https://diataxis.fr/"}
  - {title: "Docs as Code, Write the Docs", url: "https://www.writethedocs.org/guide/docs-as-code/"}
---
La documentación técnica es el material escrito que explica cómo funciona un sistema, cómo usarlo y por qué se construyó de esa manera: README, referencias de API, tutoriales, runbooks, visiones generales de arquitectura y registros de decisiones. Su propósito es transferir conocimiento sin requerir la presencia del autor, lo que reduce el tiempo de incorporación, la carga de soporte y el riesgo de que el conocimiento quede solo en la cabeza de unas pocas personas.

Dos prácticas muy difundidas dan forma a la documentación moderna. El framework Diátaxis separa el contenido en cuatro tipos con propósitos distintos, a saber tutoriales, guías prácticas, referencia y explicación, para que cada página atienda una sola necesidad en lugar de mezclarlas. El enfoque docs as code mantiene la documentación en formatos de texto plano, como Markdown, en el mismo repositorio que el software, revisada en pull requests, verificada por linters y publicada por CI. Los Architecture Decision Records registran el contexto y las consecuencias de las decisiones importantes en archivos breves y fechados. El principal compromiso es el mantenimiento: la documentación que no se actualiza junto con el código termina engañando, por lo que poca documentación, con un responsable claro, suele valer más que mucha.
