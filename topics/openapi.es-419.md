---
topic: OpenAPI
links:
  - {title: "Especificación OpenAPI", url: "https://spec.openapis.org/oas/latest.html"}
---
La OpenAPI Specification es un estándar neutral respecto de los proveedores e independiente del lenguaje para describir API HTTP en un documento YAML o JSON legible por máquina. La descripción enumera las rutas, operaciones, parámetros, cuerpos de solicitud y respuesta, esquemas de autenticación y modelos de datos de una API, estos últimos expresados con JSON Schema. Surgió de la especificación Swagger y la mantiene la OpenAPI Initiative, bajo la Linux Foundation; a fines de 2026, la versión publicada más reciente es la 3.2.1, una versión de corrección de la 3.2.

En el backend, un documento OpenAPI funciona como contrato entre quienes producen y quienes consumen la API. Los equipos lo escriben primero y generan a partir de él stubs de servidor y SDK de cliente, o lo generan a partir del código, como hacen frameworks como FastAPI con base en las anotaciones de tipo. El mismo documento alimenta documentación interactiva como Swagger UI, servidores de mock, pruebas de contrato y API gateways. El compromiso central está entre los flujos design-first y code-first: el primero mejora la revisión y el trabajo en paralelo, mientras que el segundo mantiene la descripción más cerca de la implementación, pero corre el riesgo de exponer detalles accidentales.
