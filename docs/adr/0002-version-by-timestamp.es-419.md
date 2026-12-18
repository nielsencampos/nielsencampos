# ADR 0002: la versión es el momento del build

[English](0002-version-by-timestamp.md) · [Português (Brasil)](0002-version-by-timestamp.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 5 (versiones y releases)

## Contexto

Cada salida pública (el pie del PDF, el README, el JSON en `content/`, el pie del sitio y el
release de GitHub) muestra de qué build salió, con un solo tag escrito en un solo lugar
(`cv.version.tag()`). Un currículum no tiene API ni promesa de compatibilidad: nadie actualiza de
una versión a la siguiente, y nada depende de "la misma versión mayor". Lo que pregunta el lector
es "¿qué tan reciente es esto?".

## Decisión

El tag es `YYYYMMDD.HHMMSS.TZ`, el momento del build en la zona horaria de `data.yml`
(`settings.timezone`, un nombre IANA): `20261217.081100.BRT`.

- **No es semver.** Semver responde "¿esto me va a romper algo?", una pregunta que un currículum no
  plantea, y necesita que una persona decida cada incremento. Una marca de tiempo no necesita
  ninguna decisión, se ordena como texto en el orden de los builds y dice por sí sola cuándo se
  tocó el currículum por última vez.
- **Hora local, no UTC.** La persona lee el tag en su propio día: un build a las 08:11 en São Paulo
  es `081100`, no `111100`. El sufijo evita la ambigüedad.
- **El sufijo** se elige en `cv.toml` (`tz_suffix`):
  - `abbr` (por defecto): `BRT`, `CET`, `CEST`, corto y familiar;
  - `name`: el nombre IANA con `/` como `-` (`America-Sao_Paulo`), nunca ambiguo;
  - `offset`: `-0300`, la diferencia exacta con UTC.
  La abreviatura y la diferencia son las vigentes **en el momento del build**, así que se sigue el
  horario de verano (`CET` en enero, `CEST` en julio). Todas las formas son seguras en un tag de
  git y en una URL (solo letras, dígitos, `.`, `_`, `-`, `+`).
- `cv build --date YYYY-MM-DD` genera como si fuera un día dado: el tag es ese día a las `000000`.

### De dónde vienen las abreviaturas

El plan pide una tabla de (abreviatura, nombre IANA, diferencia) generada a partir del tzdata
oficial, nunca escrita a mano. `scripts/tz_table.py` escribe `src/cv/tz_table.json` a partir del
paquete `tzdata` (a través de `zoneinfo`, nunca del `/usr/share/zoneinfo` del sistema, para que
cada máquina escriba el mismo archivo): una fila por estado (zona, abreviatura, diferencia, horario
de verano) encontrado de 2020 a 2040. `tests/test_version.py` falla cuando el archivo del
repositorio es distinto de lo que escribe el script, así que una actualización de `tzdata` o de
`babel` en `uv.lock` exige regenerarlo.

Desde 2017, tzdata escribe muchas abreviaturas como números: `-03` para `America/Sao_Paulo`, porque
sus mantenedores quitaron las abreviaturas que consideraron inventadas en lugar de usadas. El plan
quiere `BRT`. Opciones evaluadas:

1. **Mantener los números de tzdata** (`20261217.081100.-03`): oficiales, pero no lo que pide el
   plan, y `-03` parece una diferencia rota.
2. **Una lista escrita a mano** (`America/Sao_Paulo: BRT`): exactamente lo que el plan prohíbe, y
   se vuelve obsoleta.
3. **Los nombres cortos de CLDR** (los datos de configuración regional de Unicode, que usan ICU,
   los navegadores y los teléfonos), a través de `babel`, una biblioteca mantenida que incluye
   CLDR. CLDR da un nombre corto para una metazone (`Brasilia`) solo en las configuraciones
   regionales donde es de uso común: `BRT` en `pt_BR`, nada en `en`.

Elegida: **la 3, como alternativa a tzdata.** Para cada estado de la tabla:

- La abreviatura de tzdata cuando son letras (`CET`, `EST`, `IST`, `UTC`): tzdata sigue siendo la
  fuente;
- Si no, el nombre corto de CLDR (de 2 a 5 letras mayúsculas) de la metazone de la zona, estándar o
  de verano según el estado, primero en los idiomas oficiales del país de la propia zona (`pt_BR`
  para Brasil, `es_AR` para Argentina) y luego en `en`. Solo se acepta cuando todas las zonas de
  esa metazone y ese país tienen la misma diferencia y el mismo horario de verano en ese momento,
  así que un nombre nunca afirma una diferencia que la zona no tiene (CLDR todavía pone
  `America/Punta_Arenas`, en -03 todo el año, en la metazone de Santiago, en -04/-03, así que
  ninguna de las dos recibe `CLT`);
- Si no, se queda el número de tzdata (`Etc/GMT+3` → `-03`).

`America/Sao_Paulo` da `BRT`, `America/Argentina/Buenos_Aires` da `ART`, `Australia/Lord_Howe` da
`LHST`/`LHDT`. Durante el build la tabla solo se consulta; cuando el tzdata del sistema es más
nuevo que la tabla e informa un estado que la tabla no tiene, se usa la abreviatura del propio
tzdata.

`babel` es solo una dependencia de desarrollo (el generador); `tzdata` es una dependencia de
ejecución, para sistemas sin una base de datos zoneinfo (Windows).

## Consecuencias

- Dos builds en el mismo segundo tienen el mismo tag; `cv release` rechaza un tag que ya existe.
- Una abreviatura puede ser compartida por varias zonas (`IST` es India, Irlanda e Israel en
  tzdata): quien necesite certeza usa `name` u `offset`.
- Cambiar `settings.timezone` o `tz_suffix` cambia cómo se leen los tags posteriores, nunca el
  orden de los momentos que representan; los tags con sufijos distintos se siguen ordenando
  primero por fecha.
