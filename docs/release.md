# Releasing

**English** · [Português (Brasil)](release.pt-BR.md) · [Español (Latinoamérica)](release.es-419.md)

A release is one version of the resume: a git tag named after the build
(`20261217.081100.BRT`, see [ADR 0002](adr/0002-version-by-timestamp.md)) and a GitHub release
with the public PDFs (`cv-<size>.<lang>.pdf`). The site and the README link the PDFs of the latest
release (`releases/latest/download/cv-<size>.<lang>.pdf`), so a release is what updates them.

```
cv release --dry-run   # build, check, and print what would run: changes nothing
cv release             # the same, then asks before tagging and publishing
```

Both read `data.yml` and `cv.toml` here (`--data`, `--config` to change; the example data needs
`--out`, a folder to build in). Steps:

1. **git**: the working tree is clean and the tag of this build does not exist yet.
2. **build**: the full public build (`content/`, the READMEs, `build/release/*.pdf`), with the
   version tag of this moment in the PDF footer, the README and the JSON. `--dry-run` builds into a
   temporary folder, removed afterward.
3. **leak test**: the non-public values of `identity` (e-mail, phone in any format, street, postal
   code, birth date) and `settings.forbidden_terms` against every one of those files, PDF text,
   metadata and links included. Any finding stops here, with the file and what was found (never
   the value itself). `cv leak` runs the same test, and more, on every commit: see
   [leak.md](leak.md).
4. **publish**, after `Release <tag>? [y/N]` (anything but `y`/`yes` stops; `--dry-run` only prints
   these):

   ```
   git add -- content README.md README.pt-BR.md README.es-419.md   # only if the build changed them
   git commit -m "release: <tag>"
   git tag -a <tag> -m <tag>
   git push origin HEAD refs/tags/<tag>
   gh release create <tag> build/release/cv-*.pdf --title <tag> --generate-notes --verify-tag
   ```

`gh` must be logged in (`gh auth status`) with permission to create releases. If a command fails,
the ones after it do not run: fix the cause and run what is left by hand (the tag may already
exist locally: `git tag -d <tag>` to start over).

## The timezone table

`src/cv/tz_table.json` is generated; never edit it. After upgrading `tzdata` or `babel`:

```
uv run python scripts/tz_table.py
```

A test fails while the committed table differs from what the script writes.
