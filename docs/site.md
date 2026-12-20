# The site

**English** · [Português (Brasil)](site.pt-BR.md) · [Español (Latinoamérica)](site.es-419.md)

`site/` is an [Astro Starlight](https://starlight.astro.build/) site, set up like the one of the Dummy
User Manager: trilingual (the main language at the root, `pt-br/` and `es-419/`), with search,
light and dark themes, in blue. It has no resume text of its own: every page is made from the public
`content/` that `cv build` writes (see [content.md](content.md)), except one: how the resume is
built, from [template.md](template.md). It never reads `data.yml`.

## Pages

In each language:

| Page | Made from |
|---|---|
| Home | name, tagline, headline, location, pitch, the short summary, the photo; buttons for the PDF, the resume and each link |
| `resume/` | `extended.json`: summary, experience, projects, education, certifications, languages, skills, content, interests; with a line to switch to the other sizes and to download the PDF of this size |
| `resume/medium/`, `resume/short/` | `medium.json`, `short.json`, the same way |
| `topics/` | the topics of `extended.json`, by group, with their tier and logo, each linking to its own page |
| `topics/<slug>/` | `topics/<slug>.json`: the logo, group and tier of the topic, its explanation and where to learn more ([ADR 0007](adr/0007-topic-explanations.md)) |
| `template/` | `docs/template.md` in the language of the page (English when it has no translation), without its title and its line of languages; links to other files of the repository go to GitHub |

Expired certifications carry an `expired` mark, and primary and secondary topics their tier. The
logos of products are trademarks of their owners and only identify the product; the pages with
logos say so in a short note.
Section titles, the `expired` mark, "Download PDF" and the size names are the words of the build
(`content/<lang>/labels.json`, from `src/cv/labels.py`); the few words only the site writes ("Other
sizes", "Learn more", the names of the tiers) are in `site/words.mjs`.

The languages are those of `cv.toml`, in its order, which `cv build` writes in `content/languages.json`: the
first one is the root of the site.

## How it is built

```bash
npm ci --prefix site
npm run build --prefix site        # reads content/; the site is in site/dist/
npm run example --prefix site      # without content/: builds it from example_data.yml in build/example/ first
```

`npm run build` runs `site/prepare.mjs` first, which turns `content/` into the pages of
`site/src/content/docs/` (gitignored) and copies the photo to `site/public/`. It reads `content/`,
or the folder named by the environment variable `CV_CONTENT`.

- **Logo**: `assets/logo.svg`, in the header and as the favicon.
- **Photo**: `identity.photo` (in a real build `assets/photo.png`); when that file is not in the
  repository, `assets/example-photo.png`.
- **PDF buttons**: the public PDFs are not in the repository. They are the assets of each release,
  named as `cv.build.public_pdf()` names them, and the site links the latest release:
  `https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`. The owner
  and the repository come from `GITHUB_REPOSITORY` in GitHub Actions, or from the `origin` remote
  on a computer (`site/settings.mjs`); nothing is written by hand. Until the first release, those
  links give 404.
- **Version in the footer**: `"version"` of the content JSON, written by `cv build` from
  `cv.version.tag()`, the same tag as the PDF and the release.
- **Address**: `https://<owner>.github.io/<repository>/` (or the root, for a repository named
  `<owner>.github.io`).
- **Node**: the version of `engines` in `site/package.json`, the one the workflow installs.

## Publication

`.github/workflows/pages.yml`:

- on every pull request: builds the site (nothing is published);
- on every push to `main` (and by hand, from the Actions tab): builds it and publishes it to
  GitHub Pages.

Where the content comes from:

- **A real resume**: run `uv run cv build` on your computer (it reads your private `data.yml`) and
  commit `content/` with the READMEs. The workflow finds `content/` and builds the site from it.
  `data.yml` never leaves your computer and the workflow never needs it.
- **A fresh clone of the template** (no `content/`): the workflow builds the content from
  `example_data.yml` in a temporary folder and publishes the example.

## What you do on GitHub, once

- [ ] **Settings → Pages → Build and deployment → Source: GitHub Actions.** Without this the deploy
      step fails with "Ensure GitHub Pages has been enabled".
- [ ] **Settings → Environments → `github-pages`** (created by the first deploy): its deployment
      branch rule must allow `main` (the default is "Protected branches only": allow `main` there if
      `main` is not protected).
- [ ] **Settings → Actions → General → Workflow permissions**: leave "Read repository contents";
      the workflow asks for `pages: write` and `id-token: write` only in its deploy job.
- [ ] Commit `content/` (from `uv run cv build` with your `data.yml`) and push to `main`; then
      **Actions → Site** shows the run, and its deploy job the address of the site.
- [ ] Publish a release with the public PDFs (`build/release/cv-<size>.<lang>.pdf`) as assets, so
      the download buttons work.
- [ ] Optional: in the repository's **About** (the gear on its main page), tick "Use your GitHub
      Pages website" so the address shows there.
