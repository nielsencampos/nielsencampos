# Cómo contribuir

[English](CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español (Latinoamérica)**

¡Gracias por tu interés en contribuir con este proyecto!

## Qué acepta este repositorio

Este repositorio es dos cosas a la vez: una plantilla, el código que arma un currículum, y un
currículum armado con ella, el de Nielsen. Las contribuciones son para la plantilla:

- Un error en ella: el build, el PDF, el sitio, las verificaciones o la documentación fallando con
  tu currículum;
- Una filtración: cualquier dato privado que llegue a un archivo público (repórtala de forma
  privada, consulta la [Política de seguridad](SECURITY.es-419.md));
- Una idea que mejore la plantilla para el currículum de todos.

Las sugerencias para el currículum del propio Nielsen se rechazan con cariño: ya tiene la skill
`/cv-review` y un dueño muy apegado. Pero gracias por preocuparte. Un pull request que edite
`content/` o el README del perfil a mano se sobrescribiría en el siguiente build de todos modos:
los dos se generan.

## Primeros pasos

1. Haz un fork del repositorio
2. Clona tu fork:
   ```bash
   git clone https://github.com/<tu-usuario>/nielsencampos.git
   cd nielsencampos
   ```
3. Instala [uv](https://docs.astral.sh/uv/), sincroniza las dependencias e instala los hooks de
   Git (una sola vez):
   ```bash
   uv sync
   uv run pre-commit install
   ```
4. Trabaja con los datos ficticios, nunca con datos reales:
   ```bash
   uv run cv validate --data example_data.yml --strict
   uv run cv build --data example_data.yml --out /tmp/cv --size medium
   ```

## Tus datos quedan privados

`data.yml` y sus traducciones (`data.pt-BR.yml`, `data.es-419.yml`) están en `.gitignore` y nunca
deben ir a un commit, pegarse en un issue o en un pull request, ni mostrarse a un asistente de IA.
Las pruebas, los ejemplos y los reportes de errores usan `example_data.yml`. Solo la salida pública
del build va al repositorio: `content/` y los README del perfil.

Las skills de Claude Code en `.claude/skills/` son la única excepción, y solo cuando tú eliges
usarlas: `/cv-write` (bullets como habilidad + resultado medible), `/cv-review` (una lista ordenada
de lo que hay que corregir, sin cambiar nada), `/cv-tailor` (la variante para una vacante, sin
palabras clave falsas), `/cv-translate` (`pt-BR` y `es-419`) y `/cv-release` (todas las verificaciones,
y el release solo después de tu sí) leen tu `data.yml` en tu propia sesión, así que el asistente ve
lo que ellas leen. Nunca muestran los campos privados de `identity`, nunca inventan un número (el
que falta se vuelve un `todo:`, que bloquea el build) y nunca copian tus datos a un commit, un
issue o un pull request. `/cv-explain` hace el borrador de la explicación de un tema, o de los
elementos de una vacante, en `topics/` en los tres idiomas: conocimiento general verificado en la
documentación oficial, nunca tus datos. No abre el `data.yml`; solo sugiere la entrada de `topics`
y su evidencia para que tú la agregues.

## Haciendo cambios

- Crea una rama a partir de `main` para tu cambio; mantén cada commit enfocado en un solo cambio
  lógico.
- Antes de abrir un pull request, ejecuta las verificaciones que corre el CI:
  ```bash
  uv run pre-commit run --all-files    # higiene de los archivos, ruff, ruff format, pyright, codespell, prueba de filtraciones
  uv run pytest --cov                  # pruebas, con cobertura de ramas (falla por debajo del 97%)
  uv run python scripts/check_docs.py  # enlaces, anclas y la misma estructura en todos los idiomas
  ```
- **La prueba de filtraciones** (`uv run cv leak`, también un hook de pre-commit y un paso del CI)
  revisa todos los archivos del repositorio y los PDF públicos en `build/release/`. Donde existe un
  `data.yml`, busca sus valores privados (correo, teléfono en cualquier formato, calle, código
  postal, fecha de nacimiento) y sus `settings.forbidden_terms`; en todas partes, también en el CI,
  busca cualquier cosa con forma de correo, de teléfono o de código postal brasileño o
  estadounidense. Algunos valores ficticios están permitidos, solo en archivos de ejemplo, pruebas,
  código y documentación: mira `ALLOWED` en `src/cv/leak.py`. En una prueba que necesite un valor
  que parezca real, ármalo al ejecutarla (como hace `tests/test_leak.py`) en lugar de ampliar la
  lista.
- **La gramática y la ortografía** de la documentación en los tres idiomas, y de `content/`, las
  revisa [LanguageTool](https://languagetool.org/) en el CI. Para ejecutarlo localmente necesitas
  Java 17 o más reciente; el script descarga LanguageTool (unos 400 MB) en `.cache/` una sola vez:
  ```bash
  scripts/languagetool.sh --background
  uv run python scripts/check_text.py
  ```
  Agrega una palabra a `scripts/text_check.toml` solo cuando LanguageTool se equivoca, nunca para
  ocultar un error real.
- Si cambias el schema, actualiza `example_data.yml` y sus dos archivos de traducción en el mismo
  pull request, para que el ejemplo siga pasando `cv validate --strict`.
- La documentación existe en tres idiomas: inglés (el principal), portugués de Brasil
  (`*.pt-BR.md`) y español latinoamericano (`*.es-419.md`), para CONTRIBUTING,
  CODE_OF_CONDUCT, SECURITY y cada página de `docs/`. Cambia las tres versiones en el mismo pull
  request, con la misma estructura. Los README de la raíz los genera `cv build`: nunca los edites a
  mano.

## Enviando un pull request

1. Haz push de tu rama y abre un pull request contra `main`.
2. Describe qué cambió, por qué y cómo lo probaste.
3. El CI tiene que pasar antes del merge.

El código, los comentarios, los commits, los issues y los pull requests van en inglés. La
conversación en los issues y en los PR puede ser en español, sin problema.

## Reportando errores o sugiriendo funciones

Usa las plantillas de issue (Bug report o Feature request) al abrir un issue.
