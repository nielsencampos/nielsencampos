# ADR 0001: el motor del PDF es WeasyPrint

[English](0001-pdf-engine.md) · [Português (Brasil)](0001-pdf-engine.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 3 (el PDF)

## Contexto

El PDF es la única salida que lleva campos privados (elegidos con `--show`), así que se genera
localmente, a partir de la selección de la Fase 2 (`select()` → `Resume`). Tiene que ser:

- compatible con los ATS: una columna para el cuerpo, títulos de sección estándar, texto real que
  se puede seleccionar, en orden de lectura, y enlaces en los que se puede hacer clic;
- del mismo aspecto que el resto del proyecto (azules y grises claros, Inter);
- sujeto a límites de páginas: `short` cabe en 1 página A4, `medium` en 2, `extended` no tiene
  límite, y el build nunca achica las fuentes ni los márgenes para que quepa, así que tiene que
  saber cuántas páginas generó;
- trilingüe, con todo el texto tomado de `data.yml` y sus traducciones, que son texto libre escrito
  por una persona (con comillas, `#`, `*`, `$`, `@` y `_`).

Se evaluaron dos motores. Un prototipo (`build_preview.py`, Jinja2 + WeasyPrint + Inter) ya había
generado la versión `medium` en 2 páginas A4.

## Opciones

### WeasyPrint (HTML + CSS → PDF, Python)

- Una biblioteca de Python: se llama dentro del mismo proceso, se prueba con pytest, y no hay otra
  herramienta que instalar desde el lado de Python. Necesita Pango (y HarfBuzz, fontconfig) del
  sistema: vienen en todos los escritorios Linux comunes y en los runners Ubuntu de GitHub, y basta
  un `brew install pango` en macOS.
- HTML y CSS: el mismo conocimiento que el sitio (Fase 4), y Jinja2 escapa todo el texto por
  defecto, así que el texto libre nunca puede convertirse en marcado.
- `HTML(...).render()` devuelve las páginas antes de escribir: el límite de páginas se verifica
  sobre el diseño real, sin una segunda pasada.
- CSS Paged Media cubre lo que necesitaba el prototipo: márgenes con `@page`, un pie de página con
  `counter(page)/counter(pages)`, control con `break-inside`/`break-after`, grillas de dos
  columnas.
- Texto real, subconjuntos de la fuente incrustados, `<a href>` en los que se puede hacer clic,
  metadatos del PDF (título, autor, fechas) a partir de `<title>` y `<meta>`.
- Más lento que Typst (alrededor de un segundo por documento), y el motor de diseño es menos maduro
  que el de un navegador en los casos límite; ninguno de ellos importa para un currículum.

### Typst (marcado → PDF, Rust, también como el paquete de Python `typst`)

- Rápido, un solo binario (o un wheel con el compilador adentro), tipografía excelente, sin
  bibliotecas del sistema.
- Su propio lenguaje de marcado y de programación: un segundo lenguaje de plantillas al lado del HTML
  del sitio.
- El texto libre tiene que escaparse para el marcado de Typst (`#`, `*`, `_`, `$`, `@`, `<`, el
  acento grave, `\`) o pasarse como datos y leerse con `json()`; un caso olvidado rompe el diseño o
  ejecuta código. Jinja2 no trae de fábrica un escape para Typst.
- La cantidad de páginas sale del PDF (o de `query`), después de generado.
- No había nada hecho todavía: habría que rehacer el prototipo.

## Decisión

WeasyPrint, renderizado a partir de una plantilla Jinja2 que escapa todo el texto (autoescape).

Lo que enseñó el prototipo queda en la plantilla y en el CSS:

- Los saltos de página se permiten **dentro** de una experiencia; se evitan solo dentro de una
  viñeta y entre la fila del título de una entrada y su primera viñeta (y justo después de un
  título de sección). Mantener junta una experiencia entera deja un hueco al final de la página.
  *Enmienda:* el dueño prefirió menos divisiones, así que una entrada ahora solo se divide con al
  menos 3 viñetas de cada lado (entera cuando tiene menos de 6), consulta `docs/pdf.es-419.md`;
- Las aptitudes en dos columnas (cada línea es un `Group: a, b, c` completo en sí mismo, así que el
  orden de lectura sigue siendo correcto para los analizadores);
- Un pie de página con el tag de versión y `page/pages`.

## Consecuencias

- Pango tiene que estar en la máquina que genera (documentado en el README; el CI lo instala en la
  Fase 6).
- Inter va incluida en `assets/fonts/` (Regular, Italic, Medium, SemiBold y Bold de Inter 4.1, con
  `OFL.txt`), así que el PDF se ve igual en cualquier máquina; el CSS recurre a una `Inter`
  instalada y, si no, a una sans-serif.
- Los márgenes (15 mm arriba, 16 mm a los lados, 14 mm abajo) y los tamaños de fuente son
  constantes de la hoja de estilos. Cuando un tamaño pasa su límite, el build se detiene y nombra
  el tamaño, el idioma y la cantidad de páginas; la solución está en el contenido (menos palabras,
  viñetas movidas a `extended`).
- La fecha de creación del PDF es la fecha del build (de `<meta name="dcterms.created">`), así que
  dos builds de los mismos datos en el mismo día dan el mismo texto y los mismos metadatos.
