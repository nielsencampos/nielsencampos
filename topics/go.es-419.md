---
topic: Go
links:
  - {title: "Documentación de Go", url: "https://go.dev/doc/"}
---
Go es un lenguaje de programación de código abierto, compilado y de tipado estático, creado en Google y lanzado en 2009. Prioriza un lenguaje pequeño y deliberadamente simple, compilación rápida, recolección de basura y una biblioteca estándar sólida, y genera programas como binarios estáticos únicos, fáciles de distribuir en contenedores. Buena parte del ecosistema cloud native, incluidos Docker, Kubernetes y Terraform, está escrita en Go.

Su rasgo más distintivo es la concurrencia integrada en el lenguaje: las goroutines son hilos livianos gestionados por el runtime, y los channels pasan valores entre ellas, lo que se adapta bien a servidores de red, proxies, CLI y servicios de ingesta de datos que manejan muchas conexiones simultáneas. Las interfaces se satisfacen de forma implícita, y los errores son valores de retorno comunes que se verifican explícitamente en lugar de excepciones. En el trabajo de backend y de datos, Go suele impulsar API de alto rendimiento, consumidores de streaming y herramientas de infraestructura, junto a código analítico en Python. El compromiso es la expresividad: los genéricos llegaron recién en la versión 1.18 y siguen siendo modestos, así que Go cambia abstracción por legibilidad, rendimiento predecible y una incorporación sencilla.
