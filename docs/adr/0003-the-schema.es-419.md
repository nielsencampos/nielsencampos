# ADR 0003: el schema de data.yml

[English](0003-the-schema.md) · [Português (Brasil)](0003-the-schema.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 1 (el schema)

## Contexto

`data.yml` es la única fuente de todas las salidas, escrita a mano por una persona que no siempre
es programadora, en tres idiomas. Un error en el archivo tiene que detener el build con un mensaje
que diga dónde y qué, antes de que se escriba nada; un campo con un error de tipeo en el nombre no
puede ignorarse en silencio. El mismo archivo es la entrada de la prueba de filtraciones, así que
lo que es público y lo que no lo es tiene que saberse sin preguntarle al archivo.

## Opciones

- **Modelos de Pydantic** en Python, junto al código que los usa: tipos, valores por defecto,
  validadores y rutas de error sin costo; pyright los entiende.
- **JSON Schema** aplicado al YAML: neutral respecto del lenguaje y cómodo en los editores, pero
  las reglas entre elementos (identificadores únicos, tamaños, la evidencia de un tema) seguirían siendo
  código, escrito aparte.
- **`dataclasses` simples** con verificaciones escritas a mano: ninguna dependencia, y cada mensaje
  por escribir a mano.

Y, para las traducciones:

- **En línea**: `title: {en: ..., pt-BR: ...}` en cada elemento. Un solo archivo, pero cada
  elemento se triplica, y quien escribe en un idioma tiene que leer por encima de los otros dos.
- **Archivos separados**: `data.<lang>.yml`, los mismos textos identificados por el `id` de los
  elementos.

## Decisión

Pydantic (`src/cv/schema.py`), con estas reglas:

- **Los campos desconocidos son un error** (`extra="forbid"`) y los modelos son inmutables.
- **Cada elemento tiene un `id`**: en minúsculas con guiones, único en su sección, nunca cambia.
  Las traducciones y los nombres de los archivos de LinkedIn se basan en él, así que reordenar o
  reescribir un elemento no rompe nada.
- **Los tamaños se anidan**: `short` es un recorte de `medium`, y `medium` de `extended`. Un
  elemento lista el tamaño más pequeño en el que está y todos los más grandes
  (`[medium, extended]`); cualquier otra cosa es un error que dice qué lista escribir. Así, las
  páginas de un tamaño nunca carecen de lo que tiene uno más pequeño.
- **Los tags** son una lista fija (`architect`, `fde`, `backend`, `analytics`), así que un error
  de tipeo no puede crear una variante nueva.
- **`todo`** marca una pregunta abierta, como un número que falta; bloquea el build.
- **Lo que es público está en el código**: `PUBLIC_IDENTITY_FIELDS` y `PUBLIC_ADDRESS_FIELDS`. El
  currículum público se genera a partir de una `PublicIdentity` que no tiene ningún campo para
  nada más.
- Las reglas que comparan elementos (términos prohibidos, la evidencia de los temas) están en
  `src/cv/checks.py`; se ejecutan después de que el schema acepta el archivo.

Las traducciones van en **archivos separados**, `data.<lang>.yml` (`src/cv/i18n.py`): el archivo
principal se escribe en el primer idioma de `cv.toml`, y cada traducción tiene el mismo
anidamiento, según el `id`. Los nombres (empresas, escuelas, productos, tecnologías) no se traducen. Un
texto que falta en una traducción es una advertencia (un error con `cv validate --strict`); una
clave que el archivo principal no tiene es siempre un error, ya que significa que se le cambió el
nombre a un `id`.

## Consecuencias

- Una dependencia más en tiempo de ejecución, Pydantic, que ya usan la mayoría de las herramientas
  de Python.
- Cada error nombra el campo por los `id` de su ruta
  (`experience[acme-senior].bullets[migration].sizes`) y dice qué está mal.
- Un campo nuevo es una línea en un modelo, más `example_data.yml` y sus traducciones, que el CI
  comprueba con `--strict`.
- Cambiarle el nombre a un `id` significa cambiárselo también en cada traducción; `cv validate` lista cada uno
  que quedó atrás.
