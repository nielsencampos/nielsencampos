---
topic: MCP
links:
  - {title: "Model Context Protocol (en inglés)", url: "https://modelcontextprotocol.io/"}
  - {title: "Especificación de MCP (en inglés)", url: "https://modelcontextprotocol.io/specification/latest"}
---
El Model Context Protocol (MCP) es un protocolo abierto que estandariza cómo las aplicaciones de IA se conectan con herramientas y datos externos. Presentado por Anthropic a fines de 2024, cumple un papel similar al del Language Server Protocol: en lugar de que cada asistente necesite una integración propia para cada sistema, una aplicación host usa clientes MCP para comunicarse con servidores MCP que exponen capacidades en un formato común. En diciembre de 2025, MCP fue donado a la Agentic AI Foundation, un fondo dirigido de la Linux Foundation, y sus mantenedores conservan las decisiones técnicas.

Los mensajes usan JSON-RPC 2.0 y viajan por dos transportes estándar: stdio, para servidores locales iniciados como subprocesos, y Streamable HTTP, para servidores remotos. Los servidores ofrecen tres primitivas: tools, funciones que el modelo puede invocar; resources, datos que la aplicación puede leer como contexto; y prompts, plantillas reutilizables. Los clientes pueden admitir elicitation, que permite al servidor pedirle más información al usuario. En el trabajo de datos, los servidores MCP suelen envolver bases de datos, data warehouses, catálogos y API internas. Como las tools equivalen a ejecución arbitraria de código, los hosts deben obtener el consentimiento del usuario, limitar las credenciales y tratar las descripciones y salidas de servidores no confiables como entrada no confiable.
