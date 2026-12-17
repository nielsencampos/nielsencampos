# ADR 0007: las explicaciones de los temas

[English](0007-topic-explanations.md) · [Português (Brasil)](0007-topic-explanations.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: después de la 8 (temas)

## Contexto

Cada tema del currículum (Snowflake, Data Quality, Mentoring...) recibe una explicación de uno a
tres párrafos: conocimiento general correcto, no con las palabras del dueño, para que el dueño
estudie y para que el lector vea que el dueño conoce el tema, con el logotipo del producto cuando
lo tiene. Hasta ahora un tema podía llevar un `explain` de una línea en `data.yml`, traducido en
`data.<lang>.yml`. Pero una explicación no es un dato personal: es la misma para cualquier persona,
es larga, necesita revisión como cualquier texto del repositorio, y un currículum hecho con la
plantilla puede reutilizarla.

## Opciones

- **Mantener `explain` en `data.yml`.** Texto privado, ignorado por git y sin pruebas para algo
  público; tres párrafos en un campo de YAML, traducidos clave por clave.
- **Archivos en `topics/`, leídos directamente por el sitio.** Públicos y revisados, pero el sitio
  armaría una página desde el repositorio en el commit actual y no desde el build de la versión, y
  necesitaría su propia copia de la regla que convierte un tema en un nombre de archivo.
- **Archivos en `topics/`, copiados por `cv build` a `content/`.** Públicos y revisados; el sitio
  sigue hecho solo a partir de `content/`, como todas las demás páginas del currículum.

## Decisión

La última. `topics/<slug>.md` en el idioma principal y `topics/<slug>.<lang>.md` en los demás,
cada uno con un front matter (`topic`, como en `data.yml`; `logo`, solo en el archivo principal;
`links` para aprender más) y de uno a tres párrafos. `cv.topics.slug` es la única función que le da
nombre a un archivo. `Topic.explain` y sus claves de traducción ya no existen. `cv build` escribe
`content/<lang>/topics/<slug>.json` para cada tema de los datos y copia su logotipo a
`content/logos/`; cada tema en el JSON del currículum lleva su `slug` (formato 3 del contenido).
`site/prepare.mjs` arma con él la página `topics/<slug>/`, enlazada desde `topics/`.

`cv validate` avisa cuando un tema no tiene explicación en un idioma, y `--strict` (la CI, en el
ejemplo, y todo build) lo vuelve un error; un archivo que existe, pero está mal (otro tema, más de
tres párrafos, un logotipo que falta) es siempre un error. LanguageTool revisa los `topics/*.md`
en los tres idiomas.

Los logotipos son archivos SVG guardados en `topics/logos/`, listados en su `NOTICE`: marcas de
Simple Icons (CC0, cada una en el color de la marca) y un ícono neutro de Lucide (ISC) para las
marcas que Simple Icons no tiene (Microsoft, AWS, dbt) y para los temas abstractos. Solo
identifican el producto junto a su nombre, y las páginas con logotipos dicen que son marcas de sus
dueños.

## Consecuencias

- Las explicaciones se revisan en pull requests, se verifica su gramática y se comparten con quien
  usa la plantilla; `data.yml` guarda solo lo que es sobre el dueño.
- `content/` tiene una copia de cada explicación usada: la versión del sitio muestra el texto de su
  build.
- Un tema nuevo bloquea el build hasta que tenga explicación en todos los idiomas; la skill
  `cv-explain` hace el borrador de los tres archivos para revisión.
