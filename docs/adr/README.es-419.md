# Decisiones

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español (Latinoamérica)**

Un ADR (architecture decision record, registro de decisión de arquitectura) es una nota breve
sobre una decisión: el contexto, las opciones, la elegida y lo que cuesta. El código muestra *qué*
se hizo; estas páginas guardan el *porqué*.

| | Decisión | En una frase |
|---|---|---|
| 1 | [El motor del PDF es WeasyPrint](0001-pdf-engine.es-419.md) | HTML y CSS, la cantidad de páginas conocida antes de escribir, y texto libre que nunca se convierte en marcado |
| 2 | [La versión es el momento del build](0002-version-by-timestamp.es-419.md) | `YYYYMMDD.HHMMSS.TZ`, porque el lector pregunta qué tan reciente es, no si algo se rompe |
| 3 | [El schema de data.yml](0003-the-schema.es-419.md) | Pydantic, identificadores estables, tamaños que se anidan, traducciones en sus propios archivos |
| 4 | [La generación es local](0004-generation-is-local.es-419.md) | Los datos reales nunca llegan a git ni al CI; el CI verifica y publica lo que está en los commits |
| 5 | [Los PDF públicos van adjuntos al release](0005-public-pdfs-are-release-assets.es-419.md) | Ningún binario en git; el sitio y el README enlazan el último release |
| 6 | [Dónde vive la documentación de la plantilla](0006-where-the-template-docs-live.es-419.md) | En `docs/` y en el sitio, porque el README de la raíz es generado |
| 7 | [Las explicaciones de los temas](0007-topic-explanations.es-419.md) | Archivos públicos en `topics/`, copiados a `content/` por el build, porque son conocimiento general |

Una decisión puede cambiar. En ese caso, la página antigua se queda, dice cuál la reemplazó, y la
nueva recibe el número siguiente.
