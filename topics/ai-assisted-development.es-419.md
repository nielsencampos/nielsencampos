---
topic: AI-Assisted Development
links:
  - {title: "Buenas prácticas de Claude Code (en inglés)", url: "https://code.claude.com/docs/en/best-practices"}
  - {title: "Investigación de DORA (en inglés)", url: "https://dora.dev/research/"}
---
El desarrollo asistido por IA es la práctica de construir software con modelos de lenguaje como parte del flujo de trabajo, desde el autocompletado y el chat hasta los agentes de código que leen un repositorio, editan archivos, ejecutan comandos y abren pull requests. El trabajo del ingeniero pasa de escribir cada línea a definir el alcance, dar contexto, tomar las decisiones de diseño y evaluar el resultado. Esto reduce el tiempo dedicado a código repetitivo, migraciones, pruebas y código desconocido, y permite que una persona dirija varias líneas de trabajo en paralelo.

El riesgo principal es un código que parece correcto y no lo es, producido más rápido de lo que las personas pueden revisarlo. Los equipos responden con los controles que la buena ingeniería ya usa, aplicados con más rigor: tareas pequeñas con criterios de aceptación explícitos, convenciones y decisiones de arquitectura escritas donde el agente las lee, pruebas automatizadas, análisis estático y verificaciones obligatorias de CI, además de revisión humana antes del merge. Las pruebas de mutación, es decir, plantar defectos a propósito, muestran si las verificaciones notarían un error, y una revisión en un contexto separado evita heredar los supuestos de quien escribió el código. Los permisos y los sandboxes limitan lo que un agente puede modificar. La responsabilidad por el resultado sigue siendo de las personas que lo aprueban.
