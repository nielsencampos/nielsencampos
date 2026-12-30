# Haz tu propio currículum a partir de este repositorio

[English](template.md) · [Português (Brasil)](template.pt-BR.md) · **Español (Latinoamérica)**

<p align="center">
  <img src="../assets/logo-wordmark.svg" alt="currículum como código: un archivo privado, cuatro salidas: PDF, sitio, README, LinkedIn" width="480">
</p>

Este repositorio es un currículum escrito como código. Un archivo privado, `data.yml`, guarda todo
sobre ti; `cv build` lo convierte en cuatro salidas públicas que siempre coinciden entre sí: el
PDF, un sitio en GitHub Pages, el README del perfil de GitHub y los textos para pegar en LinkedIn.
El código no nombra a ningún dueño, así que el mismo repositorio le sirve a cualquier persona. Esta
página explica cómo hacerlo tuyo.

## Lo que necesitas

- [uv](https://docs.astral.sh/uv/) (instala por su cuenta el Python correcto) y git.
- Pango, para el PDF: viene en la mayoría de los escritorios Linux; `brew install pango` en macOS.
  Consulta [pdf.es-419.md](pdf.es-419.md#requisitos).
- La [CLI de GitHub](https://cli.github.com/) (`gh`), con la sesión iniciada, para publicar un
  release.
- Node, solo para ver el sitio en tu computadora: la versión de `engines` en `site/package.json`.

## 1. Tu propio repositorio

En GitHub, **Use this template** (o haz un fork, o clona y haz push a un repositorio nuevo). Para
que el README aparezca en tu perfil de GitHub, ponle al repositorio exactamente el nombre de tu
usuario: `<user>/<user>`.

```bash
git clone https://github.com/<user>/<user>.git
cd <user>
uv sync
uv run pre-commit install
```

Lo que vino con la copia y no es tuyo:

- [ ] `README.md`, `README.pt-BR.md`, `README.es-419.md` y `content/` son el currículum del dueño
      anterior: tu primer `cv build` los reemplaza todos.
- [ ] `assets/photo.png`, si existe: reemplázala por la tuya o bórrala (el sitio muestra entonces
      `assets/example-photo.png`).
- [ ] `LICENSE`: pon tu nombre en la línea de copyright.
- [ ] `SECURITY.md` y sus traducciones envían a las personas al reporte privado de
      vulnerabilidades de GitHub: actívalo en la configuración de seguridad del repositorio, o
      escribe ahí un contacto.
- [ ] `docs/adr/` cuenta por qué este proyecto está hecho como está. Consérvalo o bórralo.

## 2. Tus datos

```bash
cp example_data.yml data.yml
cp example_data.pt-BR.yml data.pt-BR.yml
cp example_data.es-419.yml data.es-419.yml
```

`data.yml`, `data.pt-BR.yml` y `data.es-419.yml` están en `.gitignore`: nunca salen de tu
computadora. Reemplaza todo su contenido por el tuyo; los comentarios al inicio de
`example_data.yml` explican cada campo. En resumen:

| Bloque | Qué |
|---|---|
| `settings` | tu zona horaria (un nombre IANA, para el tag de versión) y `forbidden_terms`, nombres que nunca deben aparecer en ningún lugar |
| `identity` | quién eres: los campos públicos y los privados, como correo, teléfono, dirección y fecha de nacimiento (consulta [el modelo de privacidad](#el-modelo-de-privacidad)) |
| `summary` | un resumen por tamaño: `short`, `medium`, `extended` |
| `experience`, `projects` | cada uno con un `id` y viñetas; cada viñeta con sus `sizes` y `tags` |
| `education`, `certifications`, `languages`, `skills`, `content`, `interests`, `topics` | el resto del currículum |
| `linkedin` | el texto de Acerca de en LinkedIn, como quieres que quede escrito |

Tres reglas valen para cada elemento:

- **`id`** es corto, en minúsculas y con guiones (`acme-senior`), y no cambia: lo usan las
  traducciones y los nombres de los archivos de LinkedIn.
- **`sizes`**: `short` es un recorte de `medium`, y `medium` de `extended`. Un elemento en `short`
  lista los tres; uno en `medium` lista `medium` y `extended`.
- **`todo`**: una pregunta abierta sobre un elemento, como un número que falta. Mientras haya una,
  el build se detiene y dice dónde.

Cada tema también necesita su explicación en `topics/`, en todos los idiomas: archivos públicos de
conocimiento general, no datos, con el logotipo del producto cuando lo tiene. Muchos ya están ahí;
para uno nuevo, la skill `/cv-explain` hace el borrador de los tres archivos
([ADR 0007](adr/0007-topic-explanations.es-419.md)).

La foto es pública: ponla en `assets/photo.png` y define `identity.photo: assets/photo.png`.

### Traducciones

`data.yml` se escribe en el primer idioma de `cv.toml`. Cada uno de los otros idiomas tiene su
propio archivo, `data.<lang>.yml`, con los mismos textos identificados por el `id` de los
elementos, con el mismo anidamiento. Los nombres (empresas, escuelas, productos, tecnologías) se
escriben una sola vez, en `data.yml`, y no se traducen. De la dirección, solo se traduce el país
de la ubicación pública (`identity.address.country`); la ciudad y el estado son nombres, escritos
como en `data.yml`. Un país de `birthplace` o de `other_citizenships` distinto de ese se traduce por
su nombre tal como está en `data.yml` (`identity.countries.Italy: Italia`); solo lo escribe
`--show nationality`.

```yaml
experience:
  acme-senior:
    title: Engenheira de Dados Sênior
    bullets:
      migration: Migrei 120 relatórios ...
```

Un nombre que en realidad es una descripción también se puede traducir, si quieres: la empresa de una
experiencia y una habilidad, por su nombre tal como está en `data.yml`. Sin eso, quedan como en
`data.yml`.

```yaml
experience:
  freelance:
    company: Independiente
skills:
  AI agents: agentes de IA
```

## 3. La configuración: `cv.toml`

`cv.toml` va en los commits: guarda las decisiones del proyecto, no tus datos.

| Opción | Qué |
|---|---|
| `languages` | los idiomas de todas las salidas; el primero es el idioma principal y la raíz del sitio; cada idioma necesita sus palabras en `src/cv/labels.py` |
| `linkedin_languages` | los idiomas de los textos de LinkedIn, entre los de `languages` (`["en"]` para un perfil solo en inglés); sin ella, todos |
| `lookback_years` | la experiencia con fechas entra solo si termina dentro de esta cantidad de años antes del build |
| `tz_suffix` | cómo se escribe la zona horaria del tag de versión (`YYYYMMDD.HHMMSS.TZ`): `abbr` (BRT), `name` u `offset` |

Para tener un solo idioma, escribe `languages = ["en"]`: así no hace falta ningún archivo de
traducción.

## 4. Verificar y generar

```bash
uv run cv validate            # el schema, las reglas entre elementos y las traducciones
uv run cv validate --strict   # una traducción que falta es un error, no una advertencia
uv run cv build               # pregunta el tamaño, el idioma, los tags y qué mostrar
```

`cv build` sin opciones escribe las salidas públicas (`content/`, los README y los PDF públicos en
`build/release/`) y pregunta qué currículum quieres para ti. Con opciones, no pregunta nada:

```bash
uv run cv build --size short --tags backend --lang en --show email,phone
```

`--show` agrega campos privados a ese PDF en particular, en `build/` (que nunca va a un commit):
`email`, `phone`, `address`, `address-full`, `age`, `nationality`, `photo`, `education-dates`,
`grade`. Sin esa opción, el PDF no tiene nada que el sitio no tenga. `short` debe caber en una
página A4 y `medium` en dos: uno más largo no se escribe, y la solución es usar menos palabras,
nunca una fuente más pequeña. Consulta [pdf.es-419.md](pdf.es-419.md).

## 5. LinkedIn

`cv build` escribe los textos de LinkedIn en `content/<lang>/linkedin/`, un archivo por campo
(titular, Acerca de, cada experiencia, proyecto, elemento destacado, formación, certificación,
aptitudes, idiomas e intereses), dentro de los límites de LinkedIn. Son un reflejo exacto del
currículum `extended`: pégalos tal como están. Un elemento con `linkedin: false` queda fuera, igual
que un tema cuya única evidencia está en un elemento así. Consulta
[content.es-419.md](content.es-419.md).

Se escriben, y se revisan sus límites, solo en los idiomas de `linkedin_languages` en `cv.toml`
(en todos, cuando no está). Un idioma sin textos de LinkedIn no necesita la traducción de
`linkedin.about`.

Para el aspecto del perfil, `uv run python scripts/brand.py` crea, solo con los campos públicos, la
portada de LinkedIn (1584 × 396), una imagen de 1280 × 640 para la vista previa al compartir en GitHub y
otras redes, y tu foto con fondo azul oscuro (`photo-blue.jpg`), en `build/brand/`. Súbelas a mano.

## 6. El sitio

El sitio se hace solo a partir de `content/`, en cada idioma de `cv.toml`, y lo publica GitHub
Actions. Haz commit de `content/` y de los README, haz push a `main` y luego sigue la lista de
[site.es-419.md](site.es-419.md#lo-que-haces-en-github-una-sola-vez) (origen de Pages, entorno).
Para verlo antes:

```bash
npm ci --prefix site
npm run build --prefix site    # o `npm run example --prefix site`, a partir de los datos de ejemplo
```

## 7. Un release

Un release le pone un tag a lo que `main` ya tiene y no hace ningún commit: primero, haz merge de
`content/` y de los README de tu último build en `main`, con un pull request. Después, en `main`
actualizado:

```bash
uv run cv release --dry-run   # genera y verifica, no cambia nada
uv run cv release             # pregunta, crea y envía el tag, publica y borra los anteriores
```

Un release es una versión de tu currículum: un tag con el nombre del momento del build
(`20261217.081100.BRT`) y un release de GitHub con los PDF públicos. El sitio y el README enlazan
los PDF del último release, el único que se conserva, así que hasta el primero esos enlaces dan 404.
Consulta [release.es-419.md](release.es-419.md).

## El modelo de privacidad

| | Dónde está | Público |
|---|---|---|
| Nombre, headline, tagline, pitch, modalidad de trabajo, foto, enlaces, y la ciudad, el estado y el país de la dirección | `data.yml` → `content/`, los README, el sitio, los PDF públicos | sí |
| Correo, teléfono, calle, número, barrio, código postal, fecha de nacimiento, lugar de nacimiento, otras ciudadanías | solo `data.yml`; en un PDF de `build/` cuando lo pides con `--show` | nunca |
| `settings.forbidden_terms` | solo `data.yml` | nunca, ni siquiera la lista |
| `data.yml`, `data.<lang>.yml` | tu computadora | nunca: `.gitignore`, y el CI nunca los necesita |

- Lo que es público es una lista fija en el código (`PUBLIC_IDENTITY_FIELDS` en
  `src/cv/schema.py`), no una elección en `data.yml`: el build no tiene cómo copiar ningún otro
  campo a `content/`.
- Todo se genera en tu computadora. El CI solo verifica los datos de ejemplo y publica lo que
  pusiste en un commit ([ADR 0004](adr/0004-generation-is-local.es-419.md)).
- **La prueba de filtraciones**, `uv run cv leak`, se ejecuta en cada commit (hook de pre-commit),
  en el CI y dentro de `cv release`. En tu computadora busca tus valores privados, en cualquier
  formato, y tus términos prohibidos en cada archivo del repositorio y en cada PDF público; en el
  CI, cualquier cosa con forma de dirección de correo, de número de teléfono o de código postal.
  Consulta [leak.es-419.md](leak.es-419.md).
- Nunca pegues `data.yml` en un issue, en un pull request ni en una conversación con un asistente
  de IA.

## Para ir más allá

- [La documentación](README.es-419.md): todas las páginas y las decisiones detrás de ellas.
- [CONTRIBUTING.es-419.md](../CONTRIBUTING.es-419.md): las verificaciones que hay que ejecutar
  antes de un pull request.
