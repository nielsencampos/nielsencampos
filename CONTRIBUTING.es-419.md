# Cómo contribuir

[English](CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español (Latinoamérica)**

¡Gracias por tu interés en contribuir con este proyecto!

## Primeros pasos

1. Haz un fork del repositorio
2. Clona tu fork:
   ```bash
   git clone https://github.com/<tu-usuario>/nielsencampos.git
   cd nielsencampos
   ```
3. Instala [uv](https://docs.astral.sh/uv/) y sincroniza las dependencias:
   ```bash
   uv sync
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

## Haciendo cambios

- Crea una rama a partir de `main` para tu cambio; mantén cada commit enfocado en un solo cambio
  lógico.
- Antes de abrir un pull request, ejecuta las verificaciones que corre el CI:
  ```bash
  uv run pytest --cov        # pruebas, con cobertura de ramas (falla por debajo del 97%)
  uv run ruff check .        # lint
  uv run ruff format --check .
  uv run pyright             # tipos
  uv run codespell           # ortografía en inglés
  ```
- Si cambias el schema, actualiza `example_data.yml` y sus dos archivos de traducción en el mismo
  pull request, para que el ejemplo siga pasando `cv validate --strict`.
- La documentación existe en tres idiomas: inglés (el principal), portugués de Brasil
  (`*.pt-BR.md`) y español latinoamericano (`*.es-419.md`), para README, CONTRIBUTING,
  CODE_OF_CONDUCT y SECURITY. Cambia las tres versiones en el mismo pull request.

## Enviando un pull request

1. Haz push de tu rama y abre un pull request contra `main`.
2. Describe qué cambió, por qué y cómo lo probaste.
3. El CI tiene que pasar antes del merge.

El código, los comentarios, los commits, los issues y los pull requests van en inglés. La
conversación en los issues y en los PR puede ser en español, sin problema.

## Reportando errores o sugiriendo funciones

Usa las plantillas de issue (Bug report o Feature request) al abrir un issue.
