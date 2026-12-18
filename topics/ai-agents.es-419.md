---
topic: AI Agents
links:
  - {title: "Building effective agents (Anthropic, en inglés)", url: "https://www.anthropic.com/engineering/building-effective-agents"}
  - {title: "Software agent (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Software_agent"}
---
Un agente de IA es un sistema en el que un modelo de lenguaje de gran tamaño dirige su propio trabajo: recibe un objetivo, decide qué herramientas llamar, observa los resultados y repite ese ciclo hasta completar la tarea o alcanzar una condición de parada. Las herramientas pueden ser cualquier cosa expuesta mediante una interfaz de funciones, como búsquedas, consultas SQL, ejecución de código, acceso a archivos o API internas. Esto se diferencia de un workflow fijo, en el que el código define cada paso y el modelo solo completa partes de él.

Los agentes prácticos combinan planificación, que divide la tarea en pasos, con memoria, que conserva el contexto relevante entre pasos y sesiones mediante resúmenes, archivos o recuperación, y guardrails, como verificaciones de permisos, sandboxes, límites de presupuesto y aprobación humana para acciones riesgosas. En datos y backend se usan para cambios de código, preguntas analíticas sobre data warehouses, triaje de incidentes y automatización operativa. Las principales desventajas son el costo, la latencia y la confiabilidad, por lo que se prefiere el diseño más simple que funcione, y los agentes se evalúan con tareas realistas y trazas registradas antes de darles acceso a producción.
