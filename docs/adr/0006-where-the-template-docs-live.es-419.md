# ADR 0006: dónde vive la documentación de la plantilla

[English](0006-where-the-template-docs-live.md) · [Português (Brasil)](0006-where-the-template-docs-live.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 8 (documentación y plantilla)

## Contexto

Este repositorio es dos cosas: el currículum del dueño y una plantilla para el de cualquier otra
persona. El README de su raíz es el perfil de GitHub del dueño, escrito por `cv build` a partir de
`data.yml` en tres idiomas; cualquier edición a mano desaparece en el siguiente build. La guía
sobre cómo usar la plantilla, y el resto de la documentación, necesitan otro hogar, uno que quien
visita el perfil todavía pueda encontrar.

## Opciones

- **Una sección escrita a mano en el README**, conservada por el generador. Mezcla un manual con un
  currículum en la página del perfil, y el generador tendría que cargar con un texto que no es
  suyo.
- **Un `TEMPLATE.md` en la raíz**, en tres idiomas. Fácil de encontrar en la lista de archivos, pero
  son tres archivos más en la raíz de un repositorio de perfil, separados del resto de la
  documentación.
- **`docs/template.md`**, en tres idiomas, junto a las otras páginas, con el mismo nombre que usan
  los otros repositorios de plantilla del dueño; se muestra en el sitio como una página propia y
  se enlaza desde una línea que el generador escribe en cada README.

## Decisión

`docs/template.md` y sus traducciones. `site/prepare.mjs` lo convierte en la página `template/`
del sitio, en el idioma de cada página (los enlaces a otros archivos llevan a GitHub). `cv build`
termina cada README del perfil con una línea traducida, "Este currículum está hecho como código.
Haz el tuyo a partir de este repositorio.", que enlaza ese documento en GitHub en el idioma del
README (`src/cv/readme.py`). El índice de la documentación es `docs/README.md`.

## Consecuencias

- El perfil sigue siendo un currículum, con una línea discreta al final.
- La guía se escribe una vez por idioma y se muestra en dos lugares, sin ninguna copia que se
  vuelva obsoleta.
- `docs/` es trilingüe como el resto; `scripts/check_docs.py` exige las traducciones.
