# content/: la salida pública del build

[English](content.md) · [Português (Brasil)](content.pt-BR.md) · **Español (Latinoamérica)**

`cv build` escribe todo lo público en `content/` (además de los README del perfil en la raíz). Son
los únicos datos generados que van a un commit, la entrada del sitio (consulta
[site.es-419.md](site.es-419.md)) y lo que revisa la prueba de filtraciones. Se vacía y se vuelve a
escribir en cada build, así que nunca lo edites a mano: cambia `data.yml`.

```
content/
  <lang>/                  one folder per language of cv.toml: en, pt-BR, es-419
    short.json             the resume in each size, channel "site", no tags
    medium.json
    extended.json
    labels.json            the words of the generator in this language (src/cv/labels.py), for the site
    linkedin/              the LinkedIn texts, an exact mirror of extended; only in the
                           languages of linkedin_languages (cv.toml)
      headline.txt
      about.txt            pitch + linkedin.about + generated Topics block
      experience-NN-<id>.txt
      project-NN-<id>.txt
      featured-NN-<id>.txt the content channel items
      education-NN-<id>.txt
      certification-NN-<id>.txt
      skills.txt           one per line
      languages.txt
      interests.txt
    topics/<slug>.json     the explanation of each topic of the data, copied from topics/ (cv.topics)
  logos/<file>.svg         the logos of those topics, from topics/logos/
  languages.json           the languages of cv.toml, in its order (the first is the main one), for the site
README.md                  short, main language, links to the others and to the public PDFs
README.<lang>.md           short, one per other language
```

`NN` mantiene el orden de LinkedIn (lo más reciente primero, como en `data.yml`).

## El JSON

JSON, porque el sitio (Astro) lo lee de forma nativa. Cada archivo es un `Resume` de
`src/cv/select.py`, más `"format"`, que sube cuando cambia la forma:

| Clave | Qué |
|---|---|
| `format` | versión de la forma (4) |
| `version` | el tag de versión del build (`cv.version.tag()`), que se muestra en el pie del sitio |
| `lang`, `size`, `tags`, `channel`, `build_date` | cómo se hizo la selección |
| `identity` | exactamente los campos públicos: `name`, `headline`, `tagline`, `pitch`, `work_mode`, `photo`, `links` y `location` ("Ciudad, Estado, País · Remoto", derivado de la dirección) |
| `summary` | el resumen de este tamaño |
| `experience` | dentro de la ventana de `lookback`, con `start`, `end` y `dates` ya escritos en el idioma; las `bullets` de este tamaño y estos tags |
| `projects` | solo los que tienen una viñeta de este tamaño y estos tags |
| `education` | sin fechas ni nota (esas son opciones `--show` del PDF) |
| `certifications` | con `expired`, calculado sobre `build_date`: después del mes de `valid_through`, o ya en ese mes con `lapsed: true` |
| `languages`, `skills`, `content`, `interests`, `topics` | `topics` conservan su `tier` y reciben el `slug` de su explicación |
| `linkedin_about` | el Acerca de tal como está escrito, sin pitch ni el bloque de temas; `null` en un idioma fuera de `linkedin_languages` |

Nada más de `identity` puede llegar a estos archivos: `PublicIdentity` no tiene ningún campo para
eso.

## Lo que no está aquí

- Los PDF públicos: `build/release/cv-<size>.<lang>.pdf`, uno por tamaño e idioma, sin tags, sin
  ningún campo de `--show` y sin foto. Git los ignora y van adjuntos al release de cada versión,
  así que el repositorio no guarda ningún archivo binario; el sitio y el README los enlazan a través del último
  release
  (`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`, con el
  dueño y el repositorio tomados de `GITHUB_REPOSITORY` o del remoto `origin`, nunca escritos en el
  código). Consulta `docs/pdf.md`.

- `build/cv-<size>[-<tags>].<lang>.json` y `.pdf`: el currículum pedido con `--size`, `--tags`,
  `--lang` y `--show`. El JSON es la selección; el PDF agrega los campos de `--show`. Git ignora
  `build/`.
- Campos privados (`--show`): solo en los PDF de `build/`, nunca en `content/`. Consulta
  `docs/pdf.md`.
