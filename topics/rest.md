---
topic: REST
logo: logos/globe.svg
links:
  - {title: "Fielding's dissertation, chapter 5: REST", url: "https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm"}
  - {title: "REST on Wikipedia", url: "https://en.wikipedia.org/wiki/REST"}
---
REST, short for Representational State Transfer, is an architectural style for distributed hypermedia systems described by Roy Fielding in his 2000 doctoral dissertation. It defines a set of constraints, including a client-server split, stateless interactions, cacheable responses, a layered system and a uniform interface, under which clients manipulate resources identified by URIs through representations such as JSON documents. The web itself is the reference example of the style.

In backend and data work, REST is the usual design approach for HTTP APIs: resources are nouns in the URL, standard HTTP methods express intent (GET reads, POST creates, PUT and PATCH update, DELETE removes), and status codes report outcomes. Statelessness means each request carries everything the server needs, which makes horizontal scaling and caching straightforward. Practitioners should know which methods are safe and idempotent, since that governs retries, and that many APIs called RESTful skip the hypermedia constraint; alternatives such as GraphQL and gRPC trade some of REST's simplicity for flexible queries or efficient binary contracts.
