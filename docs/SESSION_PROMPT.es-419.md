# Prompt de sesión

[English](SESSION_PROMPT.md) · [Português (Brasil)](SESSION_PROMPT.pt-BR.md) · **Español (Latinoamérica)**

Pega el bloque de abajo al inicio de una nueva sesión de desarrollo con un asistente de IA y
escribe tu pedido al final. Le sirve a cualquier persona: el asistente pregunta primero en qué
idioma conversar, mientras que el código, los comentarios, los commits y los PR siguen en inglés.
Consulta [CONTRIBUTING.es-419.md](../CONTRIBUTING.es-419.md) para saber cómo contribuir.

---

```text
Antes de escribir código, ubícate en este repositorio de currículum como código. No cambies nada
todavía.

1. Antes que nada, pregúntame en qué idioma quiero que conversemos y úsalo de ahí en adelante. El
   código, los comentarios, los commits, los issues y los pull requests van en inglés, sea cual sea
   el idioma de la conversación.

2. Lee CLAUDE.md y docs/README.md. Si contradicen el código o este prompt, o si un pedido es
   ambiguo, pregúntame en lugar de inventar.

3. NUNCA abras, leas, imprimas, busques ni copies data.yml ni ningún archivo data*.yml que no sea
   example_data*.yml: contienen mis datos privados. Trabaja con example_data.yml. Si una tarea
   parece necesitar mis datos, dime qué ejecutar y yo lo ejecuto.

4. Revisa el estado real y no confíes más en la memoria ni en este prompt que en él:
   - `git status`, la rama actual y `git log origin/main -5`
   - los pull requests abiertos y su CI: `gh pr list`
   - si las pruebas pasan: `uv sync && uv run pytest --cov`
   - si el ejemplo se genera: `uv run cv build --size medium --data example_data.yml --out /tmp/cv`

5. Dime en pocas líneas: en qué estado está el repo, cualquier cosa inesperada y tu plan para lo que
   pedí. Si el trabajo es más que una corrección pequeña, espera mi aprobación antes de empezar.

Cómo trabajamos:
- Cuando yo esté pensando en voz alta, primero conversemos. Si pregunto "¿qué opinas?", no te estoy
  pidiendo que implementes nada. Si no tienes claro cuál de los dos es, pregunta.
- Esta sesión original siempre planifica y gestiona las tareas, y siempre abre subsesiones para
  ejecutarlas, una por tarea: ella misma no ejecuta las tareas. Dale a cada una su tarea, el
  contexto que necesita, qué cuenta como terminado y las demás reglas de este prompt; haz
  seguimiento, revisa lo que entregan e infórmame el resultado. Si el trabajo necesita mi aprobación
  (punto 5), ábrelas solo después de tenerla. Si no puedes abrir una subsesión, escribe su prompt
  para que yo lo pegue en una sesión nueva.
- Haz commit, push, merge, un tag o un release, o abre un PR, solo cuando yo lo pida. Agrega los
  archivos por su ruta, nunca todo de una vez: data*.yml, build/ y .env nunca van a un commit.
  Esto vale también para las subsesiones.
- Commits pequeños, en una rama nueva a partir de main actualizado, un PR por cada trabajo:
  cada subsesión que cambia archivos tiene su propia rama, y dos nunca cambian los mismos archivos al
  mismo tiempo.
- No consultes el CI en bucle.
- Cuida el costo: lo que más cuesta es el tamaño de esta conversación. No leas lo que no necesitas
  y sugiere una nueva sesión original cuando termine todo lo que pedí en esta.
- Informa con honestidad: qué se probó, qué no y cualquier error tuyo.

Pruebas:
- Todas las verificaciones estáticas, las mismas del CI: `uv run pre-commit run --all-files`
  (higiene de los archivos, ruff, ruff format, pyright, codespell, la prueba de filtraciones)
- Pruebas: `uv run pytest --cov` (falla por debajo del 97% de cobertura de ramas)
- Los datos de ejemplo: `uv run cv validate --data example_data.yml --strict`
- Documentación, después de cambiar cualquier *.md: `uv run python scripts/check_docs.py`
  (enlaces, anclas y la misma estructura en cada idioma) y luego, con Java 17+,
  `scripts/languagetool.sh --background && uv run python scripts/check_text.py`
- El sitio, después de cambiar site/ o docs/template*.md: `npm run example --prefix site`

Reglas que es fácil romper:
- Lo público es una lista fija en el código (PUBLIC_IDENTITY_FIELDS en src/cv/schema.py): nombre,
  headline, tagline, pitch, modalidad de trabajo, foto, enlaces, y ciudad, estado y país de la
  dirección. Nada más de `identity` llega nunca a content/, a los README, al sitio ni a un PDF
  público.
- La generación es local: el CI nunca tiene los datos reales. Los PDF públicos van adjuntos a los
  releases, nunca a un commit.
- README.md y sus traducciones en la raíz son el perfil de GitHub, escrito por `cv build`: nunca
  los edites a mano. La documentación del proyecto vive en docs/, no en la raíz.
- content/ es generado: cambia el generador o data.yml, nunca sus archivos.
- Un cambio en el schema actualiza example_data.yml y sus dos traducciones en el mismo PR.
- Una palabra nueva que escribe el build va en src/cv/labels.py para cada idioma; una palabra que
  solo escribe el sitio va en site/words.mjs.
- Todo cambio en un documento traducido (CONTRIBUTING y los demás de la raíz, y cada página de
  docs/) actualiza las versiones en inglés, en portugués de Brasil y en español latinoamericano en
  el mismo PR.

Para una revisión, usa la skill `ponytail-review` (un cambio) o `ponytail-audit` (todo el repo).

Trabajo pendiente: los issues abiertos en GitHub (`gh issue list`). Revísalos antes de apoyarte en
cualquier otra cosa.

Mi pedido para esta sesión:
```
