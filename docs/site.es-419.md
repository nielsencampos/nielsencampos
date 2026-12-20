# El sitio

[English](site.md) · [Português (Brasil)](site.pt-BR.md) · **Español (Latinoamérica)**

`site/` es un sitio de [Astro Starlight](https://starlight.astro.build/), configurado como el del
Dummy User Manager: trilingüe (el idioma principal en la raíz, `pt-br/` y `es-419/`), con
búsqueda, temas claro y oscuro, en azul. No tiene ningún texto de currículum propio: cada página se
hace a partir del `content/` público que escribe `cv build` (consulta
[content.es-419.md](content.es-419.md)), salvo una: cómo se hace el currículum, a partir de
[template.es-419.md](template.es-419.md). Nunca lee `data.yml`.

## Páginas

En cada idioma:

| Página | Hecha a partir de |
|---|---|
| Inicio | nombre, tagline, headline, ubicación, pitch, el resumen corto, la foto; botones para el PDF, el currículum y cada enlace |
| `resume/` | `extended.json`: resumen, experiencia, proyectos, formación, certificaciones, idiomas, aptitudes, contenido, intereses; con una línea para cambiar a los otros tamaños y para descargar el PDF de este tamaño |
| `resume/medium/`, `resume/short/` | `medium.json`, `short.json`, de la misma forma |
| `topics/` | los temas de `extended.json`, por grupo, con su nivel y su logotipo, cada uno con un enlace a su página |
| `topics/<slug>/` | `topics/<slug>.json`: el logotipo, el grupo y el nivel del tema, su explicación y dónde aprender más ([ADR 0007](adr/0007-topic-explanations.es-419.md)) |
| `template/` | `docs/template.md` en el idioma de la página (en inglés cuando no tiene traducción), sin su título ni su línea de idiomas; los enlaces a otros archivos del repositorio van a GitHub |

Las certificaciones vencidas llevan una marca `expired`, y los temas primarios y secundarios la de
su nivel. Los logotipos de productos son marcas de sus dueños y solo identifican el producto; las
páginas con logotipos lo dicen en una nota breve. Los títulos de las secciones, la marca `expired`,
"Descargar PDF" y los nombres de los tamaños son las palabras del build
(`content/<lang>/labels.json`, de `src/cv/labels.py`); las pocas palabras que solo escribe el sitio
("Otros tamaños", "Más información", los nombres de los niveles) están en `site/words.mjs`.

Los idiomas son los de `cv.toml`, en su orden, que `cv build` escribe en `content/languages.json`: el primero
es la raíz del sitio.

## Cómo se construye

```bash
npm ci --prefix site
npm run build --prefix site        # lee content/; el sitio queda en site/dist/
npm run example --prefix site      # sin content/: primero lo genera a partir de example_data.yml en build/example/
```

`npm run build` ejecuta primero `site/prepare.mjs`, que convierte `content/` en las páginas de
`site/src/content/docs/` (ignorado por Git) y copia la foto a `site/public/`. Lee `content/`, o la
carpeta que indique la variable de entorno `CV_CONTENT`.

- **Logo**: `assets/logo.svg`, en el encabezado y como favicon.
- **Foto**: `identity.photo` (en un build real, `assets/photo.png`); cuando ese archivo no está en
  el repositorio, `assets/example-photo.png`.
- **Botones del PDF**: los PDF públicos no están en el repositorio. Son los adjuntos de cada
  release, con los nombres que les da `cv.build.public_pdf()`, y el sitio enlaza el último release:
  `https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`. El
  dueño y el repositorio vienen de `GITHUB_REPOSITORY` en GitHub Actions, o del remoto `origin` en
  una computadora (`site/settings.mjs`); nada se escribe a mano. Hasta el primer release, esos
  enlaces dan 404.
- **Versión en el pie de página**: `"version"` del JSON de `content/`, escrita por `cv build` a partir
  de `cv.version.tag()`, el mismo tag del PDF y del release.
- **Dirección**: `https://<owner>.github.io/<repository>/` (o la raíz, para un repositorio llamado
  `<owner>.github.io`).
- **Node**: la versión de `engines` en `site/package.json`, la que instala el flujo de trabajo.

## Publicación

`.github/workflows/pages.yml`:

- En cada pull request: construye el sitio (no se publica nada);
- En cada push a `main` (y a mano, desde la pestaña Actions): lo construye y lo publica en GitHub
  Pages.

De dónde viene el contenido:

- **Un currículum real**: ejecuta `uv run cv build` en tu computadora (lee tu `data.yml` privado) y
  haz commit de `content/` junto con los README. El flujo de trabajo encuentra `content/` y construye el
  sitio a partir de él. `data.yml` nunca sale de tu computadora y el flujo de trabajo nunca lo necesita.
- **Un clon recién hecho de la plantilla** (sin `content/`): el flujo de trabajo genera el contenido a
  partir de `example_data.yml` en una carpeta temporal y publica el ejemplo.

## Lo que haces en GitHub, una sola vez

- [ ] **Settings → Pages → Build and deployment → Source: GitHub Actions.** Sin esto, el paso de
      deploy falla con "Ensure GitHub Pages has been enabled".
- [ ] **Settings → Environments → `github-pages`** (lo crea el primer deploy): su regla de ramas
      de despliegue debe permitir `main` (el valor por defecto es "Protected branches only":
      permite `main` ahí si `main` no está protegida).
- [ ] **Settings → Actions → General → Workflow permissions**: deja "Read repository contents";
      solo en su job de deploy, el flujo de trabajo pide `id-token: write` y `pages: write`.
- [ ] Haz commit de `content/` (de `uv run cv build` con tu `data.yml`) y push a `main`; luego
      **Actions → Site** muestra la ejecución, y su job de deploy la dirección del sitio.
- [ ] Publica un release con los PDF públicos (`build/release/cv-<size>.<lang>.pdf`) como
      adjuntos, para que funcionen los botones de descarga.
- [ ] Opcional: en el **About** del repositorio (el engranaje de su página principal), marca "Use
      your GitHub Pages website" para que la dirección aparezca ahí.
