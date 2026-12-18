---
topic: CI/CD
links:
  - {title: "CI/CD (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/CI/CD"}
  - {title: "Continuous Integration (Martin Fowler, en inglés)", url: "https://martinfowler.com/articles/continuousIntegration.html"}
---
CI/CD significa integración continua y entrega o despliegue continuos, un conjunto de prácticas que automatiza el camino entre un cambio en el código y un sistema en ejecución. La integración continua consiste en integrar cambios pequeños a una rama compartida con frecuencia, con cada cambio compilado y probado de forma automática para que los defectos aparezcan en minutos. La entrega continua mantiene la rama principal siempre lista para publicar mediante un pipeline automatizado, y el despliegue continuo va un paso más allá al llevar a producción, sin aprobación manual, todo cambio que supera el pipeline.

Un pipeline típico ejecuta linting, verificación de tipos, pruebas unitarias y de integración, análisis de seguridad, builds de imágenes o paquetes y despliegues a entornos sucesivos, en plataformas como GitHub Actions, GitLab CI, Jenkins o Azure Pipelines. En el trabajo de datos, las mismas ideas aplican a modelos SQL y dbt, código de pipelines, migraciones de esquema e infraestructura como código, a menudo con pruebas de calidad de datos sobre muestras o entornos de staging. El equilibrio está entre velocidad y seguridad: suites de pruebas rápidas y confiables, artefactos inmutables promovidos entre entornos y rollback o feature flags importan más que la herramienta.
