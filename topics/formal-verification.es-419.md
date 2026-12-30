---
topic: Formal Verification
links:
  - {title: "Verificación formal (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Formal_verification"}
  - {title: "Las pruebas de seL4 (en inglés)", url: "https://sel4.systems/Verification/proofs.html"}
---
La verificación formal usa demostraciones matemáticas para mostrar que un programa o un diseño cumple una especificación precisa. Una prueba de software revisa las entradas que alguien eligió; una demostración cubre todas las entradas y los estados que la especificación describe. Los enfoques principales son la verificación deductiva, en la que el programador escribe contratos e invariantes que revisa un programa de resolución lógica o un asistente de demostración, y el model checking, en el que una herramienta explora los estados alcanzables de un modelo. Entre los resultados conocidos están un núcleo de sistema operativo y compiladores optimizadores, con demostraciones verificadas por máquina.

En datos y backend, es más útil donde un error poco frecuente cuesta caro y es difícil de reproducir: protocolos de consenso y replicación, manejo de transacciones, lectura de bytes no confiables, criptografía y reglas de acceso. Los lenguajes de especificación se usan para revisar el diseño de sistemas distribuidos antes de que exista el código. Una demostración vale tanto como su especificación: no dice nada sobre un requisito que nadie escribió y depende de supuestos sobre el compilador, el sistema operativo y el hardware. Como las demostraciones también exigen un esfuerzo considerable, los equipos suelen demostrar un núcleo crítico pequeño y mantener a su alrededor pruebas de integración, inyección de fallas y revisión.
