# O site

[English](site.md) · **Português (Brasil)** · [Español (Latinoamérica)](site.es-419.md)

O `site/` é um site [Astro Starlight](https://starlight.astro.build/), montado como o do projeto
`dummy-user-manager`: em três línguas (a língua principal na raiz, `pt-br/` e `es-419/`), com busca, temas claro
e escuro, em azul. Ele não tem texto de currículo próprio: cada página é feita a partir do
`content/` público que o `cv build` escreve (veja o [content.pt-BR.md](content.pt-BR.md)), menos
uma: como o currículo é feito, a partir do [template.pt-BR.md](template.pt-BR.md). Ele nunca lê o
`data.yml`.

## Páginas

Em cada língua:

| Página | Feita a partir de |
|---|---|
| Início | nome, tagline, headline, localização, pitch, o resumo curto, a foto; botões para o PDF, o currículo e cada link |
| `resume/` | `extended.json`: resumo, experiência, projetos, formação, certificações, idiomas, habilidades, conteúdo, interesses; com uma linha para trocar para os outros tamanhos e baixar o PDF deste tamanho |
| `resume/medium/`, `resume/short/` | `medium.json`, `short.json`, do mesmo jeito |
| `topics/` | os tópicos do `extended.json`, por grupo, com o nível e o logotipo, cada um com link para a sua página |
| `topics/<slug>/` | `topics/<slug>.json`: o logotipo, o grupo e o nível do tópico, a explicação e onde saber mais ([ADR 0007](adr/0007-topic-explanations.pt-BR.md)) |
| `template/` | o `docs/template.md` na língua da página (em inglês quando não há tradução), sem o título e sem a linha de línguas; os links para outros arquivos do repositório vão para o GitHub |

Certificações expiradas levam uma marca `expired`, e os tópicos primários e secundários a do seu
nível. Os logotipos de produtos são marcas dos seus donos e só identificam o produto; as páginas
com logotipos dizem isso numa nota curta. Os títulos de seção, a marca `expired`, "Baixar PDF" e
os nomes dos tamanhos são as palavras do build (`content/<lang>/labels.json`, do
`src/cv/labels.py`); as poucas palavras que só o site escreve ("Outros tamanhos", "Saiba mais", os
nomes dos níveis) ficam no `site/words.mjs`.

As línguas são as do `cv.toml`, na ordem dele, que o `cv build` escreve em `content/languages.json`: a primeira
é a raiz do site.

## Como ele é gerado

```bash
npm ci --prefix site
npm run build --prefix site        # lê o content/; o site fica em site/dist/
npm run example --prefix site      # sem content/: primeiro o gera a partir do example_data.yml em build/example/
```

O `npm run build` roda antes o `site/prepare.mjs`, que transforma o `content/` nas páginas de
`site/src/content/docs/` (ignorado pelo git) e põe uma cópia da foto em `site/public/`. Ele lê o
`content/`, ou a pasta indicada pela variável de ambiente `CV_CONTENT`.

- **Logo**: a `assets/logo.svg`, no cabeçalho e como favicon.
- **Foto**: a `identity.photo` (num build real, `assets/photo.png`); quando esse arquivo não está
  no repositório, a `assets/example-photo.png`.
- **Botões de PDF**: os PDFs públicos não ficam no repositório. Eles são os assets de cada
  release, com os nomes que o `cv.build.public_pdf()` dá, e o site aponta para a release mais
  recente:
  `https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`. O dono
  e o repositório vêm do `GITHUB_REPOSITORY` no GitHub Actions, ou do remote `origin` num
  computador (`site/settings.mjs`); nada é escrito à mão. Até a primeira release, esses links dão
  404.
- **Versão no rodapé**: o `"version"` do JSON do conteúdo, escrito pelo `cv build` a partir do
  `cv.version.tag()`, a mesma tag do PDF e da release.
- **Endereço**: `https://<owner>.github.io/<repository>/` (ou a raiz, para um repositório chamado
  `<owner>.github.io`).
- **Node**: a versão do `engines` no `site/package.json`, a que o workflow instala.

## Publicação

`.github/workflows/pages.yml`:

- em todo pull request: gera o site (nada é publicado);
- em todo push para a `main` (e à mão, pela aba Actions): gera o site e faz a publicação no GitHub Pages.

De onde vem o conteúdo:

- **Um currículo real**: rode `uv run cv build` no seu computador (ele lê o seu `data.yml`
  privado) e faça commit do `content/` com os READMEs. O workflow encontra o `content/` e gera o
  site a partir dele. O `data.yml` nunca sai do seu computador e o workflow nunca precisa dele.
- **Um clone novo do template** (sem `content/`): o workflow gera o conteúdo a partir do
  `example_data.yml` numa pasta temporária e publica o exemplo.

## O que você faz no GitHub, uma vez só

- [ ] **Settings → Pages → Build and deployment → Source: GitHub Actions.** Sem isso, o passo de
      deploy falha com "Ensure GitHub Pages has been enabled".
- [ ] **Settings → Environments → `github-pages`** (criado pelo primeiro deploy): a regra de
      branch de deploy dele precisa permitir a `main` (o padrão é "Protected branches only":
      permita a `main` ali se a `main` não for protegida).
- [ ] **Settings → Actions → General → Workflow permissions**: deixe "Read repository contents";
      o workflow pede `pages: write` e `id-token: write` só no job de deploy.
- [ ] Faça commit do `content/` (do `uv run cv build` com o seu `data.yml`) e push para a `main`;
      aí **Actions → Site** mostra a execução, e o job de deploy dela, o endereço do site.
- [ ] Publique uma release com os PDFs públicos (`build/release/cv-<size>.<lang>.pdf`) como
      assets, para que os botões de download funcionem.
- [ ] Opcional: no **About** do repositório (a engrenagem na página principal dele), marque "Use
      your GitHub Pages website" para que o endereço apareça ali.
