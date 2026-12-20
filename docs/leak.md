# The leak test

**English** · [Português (Brasil)](leak.pt-BR.md) · [Español (Latinoamérica)](leak.es-419.md)

`cv leak` checks that nothing private is in what the repository makes public. It runs as a
pre-commit hook, as a CI step and inside `cv release` (see
[release.md](release.md)). The code is `src/cv/leak.py`.

```bash
uv run cv leak                                    # every committed file and build/release/*.pdf
uv run cv leak README.md content/en/short.json    # only these files
uv run cv leak --tree --root /tmp/cv --data example_data.yml   # a build folder, not a repository
```

## What it reads

- Every file of the index (`git ls-files`): in a pre-commit hook, the commit about to be made.
- The public PDFs in `build/release/` when they are built: their text, their metadata and the
  targets of their links (a `mailto:` does not show in the text).
- In images, the metadata a viewer never shows (EXIF with GPS, XMP, text chunks, C2PA manifests).
  A committed PNG passes only with the chunks that draw pixels (`IHDR`, `PLTE`, `IDAT`, `IEND`,
  `tRNS`, `gAMA`, `cHRM`, `sRGB`, `sBIT`, `bKGD`, `pHYs`: numbers, no room for a name or a date); a
  JPEG, also one a public PDF embeds, only without `APP1` to `APP15`, `COM` or an `APP0` other
  than JFIF. GIF, WebP, TIFF, HEIC, AVIF and JPEG XL are a finding: convert them to PNG. Other
  binary files (fonts) are skipped.

A finding names the file, the line and the kind of value, never the value: a generic one shows its
first three characters only.

## The rules

| Rules | Where | What |
|---|---|---|
| personal | where `data.yml` exists (the owner's computer) | the values of `identity` that are not public: `email`; `phone`, by its last seven digits with any separators, so every format matches; `address.street`; `address.postal_code`, with or without separators; `birth_date` as `YYYY-MM-DD`, day first or month first, with `-`, `/` or `.`. And every `settings.forbidden_terms`, as a whole word, named by its position only. In the street and the forbidden terms, a line break between two words counts as a space, also when the next line starts with `>`, `#` or `//` |
| generic | everywhere, CI included | anything shaped like an e-mail address; an international phone (`+` and 10 to 15 digits); a phone with its area code in brackets; `98765-4321`, which is also the shape of a US ZIP+4; a Brazilian postal code (`06000-000`, `06.000-000`) |

A US postal code of five digits alone is not a generic rule: too many numbers have that shape. The
personal rule finds the owner's. A span of years (`2016-2023`) is not a phone.

## What is allowed

Personal findings are never allowed. Generic ones are allowed only for these values, and only in
the files named:

| Value | Files | Why |
|---|---|---|
| `…@example.com`, `.net`, `.org`, `….example`, `….test`, `….invalid` | example data, `tests/`, `src/`, `docs/`, `scripts/` | domains reserved for examples (RFC 2606) |
| `noreply@anthropic.com`, `…@users.noreply.github.com` | any | no-reply addresses of commit trailers |
| `git@github.com`, `git@gitlab.com`, `git@bitbucket.org` | any | the user of SSH remotes |
| `+1 555 555-0100` to `-0199` | example data, `tests/`, `src/`, `docs/`, `scripts/` | US numbers kept for fiction |
| `+44 20 7946 0000` to `0999` | the same | London numbers kept for drama |
| `+55 11 98765-4321`, `3333-4444` | the same | the placeholders of the Brazilian phone formats |
| `06000-000`, `62701-1234` | the same | the placeholders of the postal code formats |

The public output of a real resume (`content/`, the READMEs) allows none of them. A test that needs
a real-looking value puts it together at run time, as `tests/test_leak.py` does, so that the file
itself stays clean; widen this list only for a value that can be nobody's.
