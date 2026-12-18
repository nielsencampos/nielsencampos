# Cómo publicar una versión

[English](release.md) · [Português (Brasil)](release.pt-BR.md) · **Español (Latinoamérica)**

Una release es una versión del currículum: un tag de git con el nombre del build
(`20261217.081100.BRT`, consulta el [ADR 0002](adr/0002-version-by-timestamp.es-419.md)) y una
release de GitHub con los PDF públicos (`cv-<size>.<lang>.pdf`). El sitio y el README apuntan a los
PDF de la release más reciente (`releases/latest/download/cv-<size>.<lang>.pdf`), así que es la
release la que los actualiza.

`main` está protegida: `content/` y los README llegan a ella mediante un pull request, como
cualquier otro cambio. Una release solo crea el tag de lo que `main` ya tiene:

1. `cv build`, luego el commit de `content/` y de los README en una rama, un pull request y el
   merge.
2. En `main`, actualizada:

```
cv release --dry-run   # todas las verificaciones, y muestra lo que correría: no cambia nada
cv release             # lo mismo, y pregunta antes de crear el tag y publicar
```

Los dos leen `data.yml` y `cv.toml` de aquí (`--data` y `--config` para cambiarlos; los datos de
ejemplo necesitan `--out`, el checkout desde donde publicar). Los pasos:

1. **git**: en la rama por defecto, con el árbol de trabajo limpio, igual al de `origin` (corre
   `git fetch`).
2. **Versión**: la del `content/<idioma principal>/short.json` con commit, todavía sin tag, ni aquí
   ni en `origin`.
3. **el mismo build**: `data.yml` construido otra vez en el momento de esa versión, en una carpeta
   temporal. Tiene que dar el `content/` y los README con commit byte a byte; si no, `data.yml`
   cambió después de ese build: construye otra vez, abre un pull request, haz el merge y crea la release.
   Sus PDF son los adjuntos. Una certificación cuyo `valid_through` terminó entre ese build y hoy
   todavía aparecería como vigente: un aviso la nombra y dice que hay que construir otra vez antes
   de crear la release.
4. **Prueba de filtración**: la prueba completa de `cv leak` sobre cada archivo de ese build: los
   valores no públicos de `identity` (correo, teléfono en cualquier formato, calle, código postal,
   fecha de nacimiento), los `settings.forbidden_terms`, cualquier cosa con forma de correo,
   teléfono o código postal, y los metadatos de imágenes; incluidos el texto, los metadatos, los
   enlaces y las imágenes incrustadas de los PDF. Cualquier hallazgo se detiene aquí, con el
   archivo y lo que se encontró (nunca el valor en sí). Consulta [leak.md](leak.es-419.md).
5. **publicación**, después de `Release <tag>, and delete <older>? [y/N]` (cualquier respuesta que
   no sea `y`/`yes` lo detiene; `--dry-run` solo muestra estos comandos):

   ```
   git tag -a <tag> -m <tag>
   git push --atomic origin refs/tags/<tag>
   gh release create <tag> <los 9 PDF> --title <tag> --generate-notes --verify-tag --latest
   gh release delete <anterior> --cleanup-tag --yes   # cada release anterior, con su tag
   ```

Queda una sola release: los enlaces apuntan a la más reciente, y un PDF antiguo es solo un
currículum desactualizado. `gh` tiene que tener la sesión iniciada (`gh auth status`) con permiso
para crear y borrar releases. Si un comando falla, los siguientes no corren: corrige la causa y
corre a mano lo que falte (el tag puede ya existir: `git tag -d <tag>` y
`git push --delete origin <tag>` para empezar de nuevo).

## La tabla de zonas horarias

`src/cv/tz_table.json` es generado; nunca lo edites. Después de actualizar `tzdata` o `babel`:

```
uv run python scripts/tz_table.py
```

Una prueba falla mientras la tabla del repositorio sea distinta de lo que escribe el script.
