# Decisions

**English** · [Português (Brasil)](README.pt-BR.md) · [Español (Latinoamérica)](README.es-419.md)

An ADR (architecture decision record) is a short note about one decision: the context, the options,
the one chosen and what it costs. The code shows *what* was done; these pages keep the *why*.

| | Decision | In one sentence |
|---|---|---|
| 1 | [The PDF engine is WeasyPrint](0001-pdf-engine.md) | HTML and CSS, the page count known before writing, and free text that never turns into markup |
| 2 | [The version is the moment of the build](0002-version-by-timestamp.md) | `YYYYMMDD.HHMMSS.TZ`, because a reader asks how recent, not whether it breaks |
| 3 | [The schema of data.yml](0003-the-schema.md) | Pydantic, stable ids, sizes that nest, translations in their own files |
| 4 | [Generation is local](0004-generation-is-local.md) | The real data never reaches git or CI; CI checks and publishes what was committed |
| 5 | [The public PDFs are release assets](0005-public-pdfs-are-release-assets.md) | No binary in git; the site and the README link the latest release |
| 6 | [Where the template docs live](0006-where-the-template-docs-live.md) | In `docs/` and on the site, because the root README is generated |
| 7 | [The explanations of the topics](0007-topic-explanations.md) | Public files in `topics/`, copied into `content/` by the build, because they are general knowledge |

A decision can change. Then the old page stays, says which one replaced it, and the new one gets the
next number.
