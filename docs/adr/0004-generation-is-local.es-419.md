# ADR 0004: la generación es local

[English](0004-generation-is-local.md) · [Português (Brasil)](0004-generation-is-local.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 2 (la selección y el contenido público)

## Contexto

`data.yml` guarda el correo, el teléfono, la dirección, la fecha de nacimiento y los nombres que
nunca deben escribirse. Las salidas públicas (el sitio, el README, los textos de LinkedIn, los PDF
públicos) se hacen a partir de él. Algo tiene que ejecutar `cv build` con los datos reales, y lo
que sea que lo ejecute los ve todos.

## Opciones

- **En el CI, con los datos en un secreto.** Un secreto de GitHub guarda `data.yml` (o su copia
  cifrada), y un flujo de trabajo genera las salidas y hace commit de ellas. Todo es automático, pero los
  datos reales quedan en manos de cada flujo de trabajo, de cada action que usa y de cada registro que escribe;
  un error en un paso, o una action comprometida, los publica.
- **En un repositorio privado** que genera y hace push al público. Los datos quedan versionados, a
  costa de dos repositorios y de un token que escribe en el público.
- **En la computadora del dueño.** `cv build` se ejecuta donde está `data.yml`, y solo su salida
  pública va a un commit.

## Decisión

La generación es local. `data.yml` y sus traducciones están en `.gitignore`, nunca en git, nunca
en el CI. `cv build` escribe la salida pública (`content/`, los README del perfil y los PDF
públicos en `build/release/`) en la computadora del dueño; solo `content/` y los README van a un
commit.

El CI nunca genera a partir de datos reales. Verifica el código y el ejemplo
(`cv validate --strict` y un build de `example_data.yml`), ejecuta la prueba de filtraciones
genérica en cada archivo del repositorio y construye el sitio a partir del `content/` del
repositorio, o del ejemplo cuando no lo hay.

## Consecuencias

- Los datos reales no pueden filtrarse a través del CI: el CI nunca los tiene.
- Nada es automático: un cambio en el currículum es un `cv build` y un commit. `cv release` hace el
  resto en un solo comando.
- La prueba de filtraciones tiene dos formas: la personal, con los valores reales, se ejecuta donde
  ellos están (el hook de pre-commit y `cv release`); la genérica, por forma, se ejecuta en todas
  partes.
- Hacer una copia de seguridad de `data.yml` es tarea del dueño; git no la guarda.
