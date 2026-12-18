---
topic: Snowflake Cortex Code
links:
  - {title: "Documentación de Cortex Code (en inglés)", url: "https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code"}
---
Snowflake Cortex Code es el agente de programación con IA de Snowflake para ingeniería de datos, analítica, machine learning y construcción de agentes. Disponible de forma general desde comienzos de 2026, funciona en Snowsight, la interfaz web de Snowflake, dentro de Workspaces y de las páginas de administración; como aplicación de escritorio; y como agente de línea de comandos que se ejecuta en una terminal local y se conecta a una cuenta de Snowflake. Lo que lo distingue es que conoce el contexto de la cuenta, como bases de datos, esquemas, tablas y modelos semánticos, y no solo el código de un repositorio.

Las tareas típicas incluyen generar y explicar SQL y Python, optimizar consultas lentas, construir notebooks y pipelines, responder preguntas de administración de la cuenta y explorar datos. En la terminal también ejecuta SQL, usa comandos de shell y git, sigue archivos de instrucciones del repositorio y puede extenderse con herramientas propias y servidores MCP. Como actúa a través del rol del usuario en Snowflake, hereda el control de acceso basado en roles, así que lo que puede leer o modificar queda limitado por los grants existentes. Como con cualquier agente de código, los cambios propuestos deben revisarse antes de aplicarse, sobre todo los que afectan objetos de producción o generan costos de cómputo.
