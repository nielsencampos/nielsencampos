---
topic: Data Architecture
links:
  - {title: "Arquitectura de datos (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Data_architecture"}
  - {title: "DAMA-DMBOK", url: "https://www.dama.org/cpages/body-of-knowledge"}
---
La arquitectura de datos es el conjunto de modelos, políticas, estándares y decisiones estructurales que define cómo se recopilan, almacenan, integran, mueven y consumen los datos en una organización. Describe el estado objetivo del ecosistema de datos y cómo se conectan sistemas como bases de datos operacionales, streams de eventos, data lakes, data warehouses y lakehouses, junto con los flujos entre ellos. Una buena arquitectura de datos alinea las decisiones técnicas con las necesidades del negocio, de modo que los datos sean consistentes, fáciles de encontrar, seguros y útiles tanto para fines operativos como analíticos.

En la práctica, los arquitectos eligen y combinan patrones como el data warehouse empresarial centralizado, el data lake y el lakehouse, la integración orientada a eventos y enfoques descentralizados como data mesh, que asigna la responsabilidad de los productos de datos a los dominios de negocio. Las decisiones clave incluyen integración en batch o en streaming, dónde se ejecutan las transformaciones, qué sistema es la fuente de verdad de cada entidad y cómo se gestionan los metadatos, el linaje y el control de acceso. Cada decisión equilibra latencia, costo, consistencia, autonomía de los equipos y complejidad operativa, por lo que la arquitectura se documenta y se revisa a medida que cambian los requisitos y la escala.
