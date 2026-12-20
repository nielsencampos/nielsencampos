# El PDF

[English](pdf.md) · [Português (Brasil)](pdf.pt-BR.md) · **Español (Latinoamérica)**

`cv build` escribe dos tipos de PDF, ambos a partir de la selección de `src/cv/select.py` y de la
plantilla `src/cv/templates/` (Jinja2 + WeasyPrint, consulta
[ADR 0001](adr/0001-pdf-engine.es-419.md)):

| Ruta | Qué | En un commit |
|---|---|---|
| `build/release/cv-<size>.<lang>.pdf` | públicos: cada idioma y tamaño, sin tags, sin ningún campo de `--show`, sin foto; van adjuntos al release de cada versión, y el sitio y el README los enlazan a través del último release | no: solo como adjuntos del release |
| `build/cv-<size>[-<tags>].<lang>.pdf` | el currículum pedido, con los campos de `--show` | no (Git ignora `build/`) |

```
cv build --size short|medium|extended [--tags fde,backend] [--lang en|pt-BR|es-419]
         [--show email,phone,address,address-full,age,nationality,photo,education-dates,grade]
```

Sin `--size`, y en una terminal, `cv build` pregunta el tamaño, el idioma, los tags y qué mostrar
(Enter toma el valor por defecto entre corchetes; `none` es una lista vacía). Las opciones dadas en
la línea de comandos no se vuelven a preguntar.

## `--show`

Sin `--show`, el PDF no tiene nada que `content/` no tenga. Cada opción agrega exactamente un
campo (`src/cv/private.py`):

| Opción | Agrega |
|---|---|
| `email` | el correo, como enlace `mailto:` |
| `phone` | el teléfono, de E.164 al formato internacional de su país (`+55 11 98765-4321`, `+1 555-555-0123`); tal como está guardado cuando el número no se puede leer |
| `address` | el barrio antes de la ciudad, el estado y el país; la calle, el número, el complemento y el código postal quedan ocultos |
| `address-full` | la dirección completa, en el orden de su país (Brasil, Estados Unidos o un orden genérico), con el código postal en el formato de cada país (`06000-000`, `62701-1234`) |
| `age` | la edad en la fecha del build, calculada a partir de `birth_date` |
| `nationality` | el país de `birthplace` más `other_citizenships`. En un currículum traducido, un país igual a `identity.address.country` usa la traducción de ese campo; cualquier otro país usa `identity.countries.<país>` del archivo de traducción |
| `photo` | `identity.photo` (relativa a la carpeta de `data.yml`) arriba a la derecha. Apagada por defecto: muchos empleos internacionales y muchos ATS prefieren que no haya foto |
| `education-dates` | el inicio y el fin de cada título (si no, nunca aparece el año de graduación) |
| `grade` | la nota de cada título que la tenga |

## Diseño

- A4, una columna para el cuerpo, títulos de sección estándar (Resumen, Experiencia, Proyectos,
  Aptitudes, Formación, Certificaciones, Idiomas; Contenido e Intereses en los tamaños más largos),
  texto real que se puede seleccionar, enlaces en los que se puede hacer clic, PDF etiquetado
  (PDF/UA-1). Las aptitudes en dos columnas, cada línea un `Group: a, b` completo.
- Inter, incluida en `assets/fonts/` (OFL, `assets/fonts/OFL.txt`); si no, una Inter instalada.
- Pie de página: el tag de versión y `page/pages`. El tag viene de `cv.version.tag()`:
  `YYYYMMDD.HHMMSS.TZ`, el momento del build (consulta `docs/release.md`).
- Una página puede cortarse dentro de una entrada, nunca dentro de una viñeta, ni entre la fila del
  título de una entrada y su primera viñeta.

## Límite de páginas

`short` cabe en 1 página A4, `medium` en 2, `extended` no tiene límite. Un PDF que pasa su límite
no se escribe: el build se detiene con, por ejemplo,
`short (en): 2 pages, over its budget of 1. Cut words or move bullets to extended; the font and the
margins do not shrink.` El límite vale para los PDF públicos y para los que tienen `--show` (las
líneas de más también cuentan).

## Requisitos

WeasyPrint necesita el Pango del sistema: viene en la mayoría de los escritorios Linux y en los
runners Ubuntu de GitHub (si no, `apt install libpango-1.0-0 libpangoft2-1.0-0`);
`brew install pango` en macOS.
