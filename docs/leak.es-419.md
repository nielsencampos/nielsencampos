# La prueba de filtraciones

[English](leak.md) · [Português (Brasil)](leak.pt-BR.md) · **Español (Latinoamérica)**

`cv leak` verifica que no haya nada privado en lo que el repositorio hace público. Se ejecuta como
hook de pre-commit, como paso del CI y dentro de `cv release` (consulta
[release.es-419.md](release.es-419.md)). El código está en `src/cv/leak.py`.

```bash
uv run cv leak                                    # cada archivo del repositorio y build/release/*.pdf
uv run cv leak README.md content/en/short.json    # solo estos archivos
uv run cv leak --tree --root /tmp/cv --data example_data.yml   # una carpeta de build, no un repositorio
```

## Lo que lee

- Cada archivo del índice (`git ls-files`): en un hook de pre-commit, el commit que está por
  hacerse.
- Los PDF públicos en `build/release/` cuando están generados: su texto, sus metadatos y los
  destinos de sus enlaces (un `mailto:` no aparece en el texto).
- En las imágenes, los metadatos que ningún visor muestra (EXIF con GPS, XMP, bloques de texto,
  manifiestos C2PA). Un PNG del repositorio solo pasa con los bloques que dibujan píxeles (`IHDR`,
  `PLTE`, `IDAT`, `IEND`, `tRNS`, `gAMA`, `cHRM`, `sRGB`, `sBIT`, `bKGD`, `pHYs`: números, sin
  lugar para un nombre o una fecha); un JPEG, también uno que un PDF público incrusta, solo sin
  `APP1` a `APP15`, `COM` o un `APP0` que no sea JFIF. GIF, WebP, TIFF, HEIC, AVIF y JPEG XL son un
  hallazgo: conviértelos a PNG. Los demás archivos binarios (fuentes) se omiten.

Un hallazgo nombra el archivo, la línea y el tipo de valor, nunca el valor: de uno genérico muestra
solo los tres primeros caracteres.

## Las reglas

| Reglas | Dónde | Qué |
|---|---|---|
| personales | donde existe `data.yml` (la computadora del dueño) | los valores de `identity` que no son públicos: `email`; `phone`, por sus últimos siete dígitos con cualquier separador, para que coincida en cualquier formato; `address.street`; `address.postal_code`, con o sin separadores; `birth_date` como `YYYY-MM-DD`, con el día primero o el mes primero, con `-`, `/` o `.`. Y cada uno de los `settings.forbidden_terms`, como palabra completa, nombrado solo por su posición. En la calle y en los términos prohibidos, un salto de línea entre dos palabras vale como un espacio, también cuando la línea siguiente empieza con `>`, `#` o `//` |
| genéricas | en todas partes, también en el CI | cualquier cosa con forma de dirección de correo; un teléfono internacional (`+` y de 10 a 15 dígitos); un teléfono con el código de área entre paréntesis; `98765-4321`, que también es la forma de un ZIP+4 de Estados Unidos; un código postal brasileño (`06000-000`, `06.000-000`) |

Un código postal estadounidense de cinco dígitos solos no es una regla genérica: demasiados números
tienen esa forma. La regla personal encuentra el del dueño. Un rango de años (`2016-2023`) no es un
teléfono.

## Lo que está permitido

Los hallazgos personales nunca están permitidos. Los genéricos se permiten solo para estos valores,
y solo en los archivos indicados:

| Valor | Archivos | Por qué |
|---|---|---|
| `…@example.com`, `.net`, `.org`, `….example`, `….test`, `….invalid` | datos de ejemplo, `tests/`, `src/`, `docs/`, `scripts/` | dominios reservados para ejemplos (RFC 2606) |
| `noreply@anthropic.com`, `…@users.noreply.github.com` | cualquiera | direcciones sin respuesta de las líneas finales de los mensajes de commit |
| `git@github.com`, `git@gitlab.com`, `git@bitbucket.org` | cualquiera | el usuario de los remotos por SSH |
| `+1 555 555-0100` a `-0199` | datos de ejemplo, `tests/`, `src/`, `docs/`, `scripts/` | números de Estados Unidos reservados para la ficción |
| `+44 20 7946 0000` a `0999` | los mismos | números de Londres reservados para la dramaturgia |
| `+55 11 98765-4321`, `3333-4444` | los mismos | los marcadores de posición de los formatos de teléfono brasileños |
| `06000-000`, `62701-1234` | los mismos | los marcadores de posición de los formatos de código postal |

La salida pública de un currículum real (`content/`, los README) no permite ninguno de ellos. Una
prueba que necesita un valor que parezca real lo arma al ejecutarse, como hace
`tests/test_leak.py`, para que el archivo en sí quede limpio; amplía esta lista solo para un valor
que no pueda ser de nadie.
