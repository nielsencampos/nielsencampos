# Releasing

**English** · [Português (Brasil)](release.pt-BR.md) · [Español (Latinoamérica)](release.es-419.md)

A release is one version of the resume: a git tag named after the build
(`20261217.081100.BRT`, see [ADR 0002](adr/0002-version-by-timestamp.md)) and a GitHub release
with the public PDFs (`cv-<size>.<lang>.pdf`). The site and the README link the PDFs of the latest
release (`releases/latest/download/cv-<size>.<lang>.pdf`), so a release is what updates them.

`main` is protected: `content/` and the READMEs reach it through a pull request, like any other
change. A release only tags what `main` already has:

1. `cv build`, then commit `content/` and the READMEs on a branch, open a pull request, merge it.
2. On `main`, up to date:

```
cv release --dry-run   # every check, and print what would run: changes nothing
cv release             # the same, then asks before tagging and publishing
```

Both read `data.yml` and `cv.toml` here (`--data`, `--config` to change; the example data needs
`--out`, the checkout to release from). Steps:

1. **git**: on the default branch, with a clean working tree, the same as `origin` (it runs
   `git fetch`).
2. **version**: the one in the committed `content/<main language>/short.json`, with no tag yet,
   here or on `origin`.
3. **the same build**: `data.yml` built again at that version's moment, into a temporary folder.
   It must give the committed `content/` and READMEs byte for byte; if not, `data.yml` changed after
   that build: build again, open a pull request, merge, then release. Its PDFs are the assets.
   A certification whose `valid_through` ended between that build and today would still read
   "valid through": a warning names it, and says to build again before releasing.
4. **leak test**: the whole `cv leak` test over every file of that build: the non-public values of
   `identity` (e-mail, phone in any format, street, postal code, birth date),
   `settings.forbidden_terms`, anything shaped like an e-mail, a phone or a postal code, and image
   metadata; PDF text, metadata, links and embedded images included. Any finding stops here, with
   the file and what was found (never the value itself). See [leak.md](leak.md).
5. **publish**, after `Release <tag>, and delete <older>? [y/N]` (anything but `y`/`yes` stops;
   `--dry-run` only prints these):

   ```
   git tag -a <tag> -m <tag>
   git push --atomic origin refs/tags/<tag>
   gh release create <tag> <the 9 PDFs> --title <tag> --generate-notes --verify-tag --latest
   gh release delete <older> --cleanup-tag --yes   # every older release, with its tag
   ```

One release is kept: the links point to the latest, and an older PDF is only an outdated resume.
`gh` must be logged in (`gh auth status`) with permission to create and delete releases. If a
command fails, the ones after it do not run: fix the cause and run what is left by hand (the tag
may already exist: `git tag -d <tag>` and `git push --delete origin <tag>` to start over).

## The timezone table

`src/cv/tz_table.json` is generated; never edit it. After upgrading `tzdata` or `babel`:

```
uv run python scripts/tz_table.py
```

A test fails while the committed table differs from what the script writes.
