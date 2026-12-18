---
topic: REST
links:
  - {title: "Tese de Fielding, capítulo 5: REST", url: "https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm"}
  - {title: "REST na Wikipédia", url: "https://pt.wikipedia.org/wiki/REST"}
---
REST, sigla de Representational State Transfer, é um estilo arquitetural para sistemas distribuídos de hipermídia descrito por Roy Fielding em sua tese de doutorado de 2000. Ele define um conjunto de restrições, entre elas a separação entre cliente e servidor, interações sem estado, respostas cacheáveis, um sistema em camadas e uma interface uniforme, sob as quais os clientes manipulam recursos identificados por URIs por meio de representações como documentos JSON. A própria web é o exemplo de referência desse estilo.

Em trabalhos de backend e de dados, REST é a abordagem habitual para projetar APIs HTTP: os recursos são substantivos na URL, os métodos HTTP padrão expressam a intenção (GET lê, POST cria, PUT e PATCH atualizam, DELETE remove) e os códigos de status informam o resultado. A ausência de estado significa que cada requisição traz tudo de que o servidor precisa, o que facilita a escala horizontal e o cache. É importante saber quais métodos são seguros e idempotentes, pois isso define a política de novas tentativas, e que muitas APIs chamadas de RESTful ignoram a restrição de hipermídia; alternativas como GraphQL e gRPC trocam parte da simplicidade do REST por consultas flexíveis ou contratos binários eficientes.
