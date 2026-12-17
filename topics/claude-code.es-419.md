---
topic: Claude Code
links:
  - {title: "Descripción general de Claude Code (en inglés)", url: "https://code.claude.com/docs/en/overview"}
---
Claude Code es la herramienta de programación agéntica de Anthropic. A partir de una tarea en lenguaje natural, lee la base de código, edita archivos, ejecuta comandos como pruebas y builds y trabaja con git, repitiendo ese ciclo hasta que el cambio está terminado y verificado. Está disponible como herramienta de línea de comandos en la terminal, como extensión para VS Code y los IDE de JetBrains, en una app de escritorio y en el navegador, y también puede ejecutarse de forma no interactiva en scripts y pipelines de CI; todas estas interfaces comparten el mismo motor y la misma configuración de proyecto.

Su comportamiento se define con algunos conceptos. Un archivo CLAUDE.md contiene instrucciones del proyecto, como convenciones, comandos y notas de arquitectura, que se cargan al inicio de cada sesión. Las skills empaquetan workflows repetibles que se invocan a demanda, los hooks ejecutan comandos de shell antes o después de acciones específicas para asegurar formato, linting o políticas, y los subagentes se encargan de subtareas delegadas en su propio contexto. Los servidores MCP lo conectan con sistemas externos, como bases de datos, gestores de issues o documentación. Un sistema de permisos controla qué herramientas y comandos pueden ejecutarse sin confirmación, y es la principal palanca para equilibrar autonomía y seguridad.
