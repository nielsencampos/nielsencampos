# Publicar una versión

[English](release.md) · [Português (Brasil)](release.pt-BR.md) · **Español (Latinoamérica)**

Un release es una versión del currículum: un tag de git con el nombre del build
(`20261217.081100.BRT`, consulta [ADR 0002](adr/0002-version-by-timestamp.es-419.md)) y un release
de GitHub con los PDF públicos (`cv-<size>.<lang>.pdf`). El sitio y el README enlazan los PDF del
último release (`releases/latest/download/cv-<size>.<lang>.pdf`), así que es un release lo que los
actualiza.

```
cv release --dry-run   # genera, verifica y muestra lo que se ejecutaría: no cambia nada
cv release             # lo mismo, y luego pregunta antes de crear el tag y publicar
```

Ambos leen `data.yml` y `cv.toml` de aquí (`--data` y `--config` para cambiarlos; los datos de
ejemplo necesitan `--out`, una carpeta donde generar). Pasos:

1. **git**: el árbol de trabajo está limpio y el tag de este build todavía no existe.
2. **build**: el build público completo (`content/`, los README, `build/release/*.pdf`), con el
   tag de versión de este momento en el pie del PDF, en el README y en el JSON. `--dry-run` genera
   en una carpeta temporal, que se borra después.
3. **prueba de filtraciones**: los valores no públicos de `identity` (correo, teléfono en cualquier
   formato, calle, código postal, fecha de nacimiento) y los `settings.forbidden_terms` contra
   cada uno de esos archivos, incluidos el texto, los metadatos y los enlaces de los PDF.
   Ante cualquier hallazgo, todo se detiene aquí, con el archivo y lo que se encontró (nunca el valor en sí).
   `cv leak` ejecuta la misma prueba, y más, en cada commit: consulta
   [leak.es-419.md](leak.es-419.md).
4. **publicación**, después de `Release <tag>? [y/N]` (cualquier respuesta que no sea `y`/`yes`
   detiene el proceso; `--dry-run` solo los muestra):

   ```
   git add -- content README.md README.pt-BR.md README.es-419.md   # solo si el build los cambió
   git commit -m "release: <tag>"
   git tag -a <tag> -m <tag>
   git push origin HEAD refs/tags/<tag>
   gh release create <tag> build/release/cv-*.pdf --title <tag> --generate-notes --verify-tag
   ```

`gh` debe tener la sesión iniciada (`gh auth status`) con permiso para crear releases. Si un
comando falla, los siguientes no se ejecutan: corrige la causa y ejecuta a mano lo que falta (puede
que el tag ya exista localmente: `git tag -d <tag>` para empezar de nuevo).

## La tabla de zonas horarias

`src/cv/tz_table.json` es generado; nunca lo edites. Después de actualizar `tzdata` o `babel`:

```
uv run python scripts/tz_table.py
```

Una prueba falla mientras la tabla del repositorio sea distinta de lo que escribe el script.
