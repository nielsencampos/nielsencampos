# content/: a saída pública do build

[English](content.md) · **Português (Brasil)** · [Español (Latinoamérica)](content.es-419.md)

O `cv build` escreve tudo o que é público em `content/` (além dos READMEs de perfil na raiz). É o
único dado gerado que vai para o commit, a entrada do site (veja o [site.pt-BR.md](site.pt-BR.md))
e o que o teste de vazamento varre. Ele é esvaziado e reescrito a cada build, então nunca o edite à
mão: mude o `data.yml`.

```
content/
  <lang>/                  one folder per language of cv.toml: en, pt-BR, es-419
    short.json             the resume in each size, channel "site", no tags
    medium.json
    extended.json
    labels.json            the words of the generator in this language (src/cv/labels.py), for the site
    linkedin/              the LinkedIn texts, an exact mirror of extended; only in the
                           languages of linkedin_languages (cv.toml)
      headline.txt
      about.txt            pitch + linkedin.about + generated Topics block
      experience-NN-<id>.txt
      project-NN-<id>.txt
      featured-NN-<id>.txt the content channel items
      education-NN-<id>.txt
      certification-NN-<id>.txt
      skills.txt           one per line
      languages.txt
      interests.txt
    topics/<slug>.json     the explanation of each topic of the data, copied from topics/ (cv.topics)
  logos/<file>.svg         the logos of those topics, from topics/logos/
  languages.json           the languages of cv.toml, in its order (the first is the main one), for the site
README.md                  short, main language, links to the others and to the public PDFs
README.<lang>.md           short, one per other language
```

O `NN` mantém a ordem do LinkedIn (o mais recente primeiro, como no `data.yml`).

## O JSON

JSON, porque o site (Astro) o lê nativamente. Cada arquivo é um `Resume` de `src/cv/select.py`,
mais o `"format"`, que sobe quando o formato muda:

| Chave | O quê |
|---|---|
| `format` | versão do formato (4) |
| `version` | a tag de versão do build (`cv.version.tag()`), mostrada no rodapé do site |
| `lang`, `size`, `tags`, `channel`, `build_date` | como ele foi selecionado |
| `identity` | exatamente os campos públicos: `name`, `headline`, `tagline`, `pitch`, `work_mode`, `photo`, `links` e `location` ("Cidade, Estado, País · Remoto", derivado do endereço) |
| `summary` | o resumo deste tamanho |
| `experience` | dentro da janela de lookback, com `start`, `end` e `dates` já escritos na língua; os `bullets` deste tamanho e destas tags |
| `projects` | só os que têm um bullet deste tamanho e destas tags |
| `education` | sem datas nem nota (essas são opções `--show` do PDF) |
| `certifications` | com `expired`, calculado na `build_date`: depois do mês de `valid_through`, ou já nesse mês com `lapsed: true` |
| `languages`, `skills`, `content`, `interests`, `topics` | `topics` mantêm o `tier` e ganham o `slug` da sua explicação |
| `linkedin_about` | o Sobre como foi escrito, sem o pitch nem o bloco de tópicos; `null` numa língua fora de `linkedin_languages` |

Nada mais da `identity` chega a esses arquivos: o `PublicIdentity` não tem campo para isso.

## O que não fica aqui

- Os PDFs públicos: `build/release/cv-<size>.<lang>.pdf`, um por tamanho e língua, sem tags, sem
  campo `--show` e sem foto. Eles são ignorados pelo git e anexados à release de cada versão,
  então o repositório não guarda binários; o site e o README apontam para eles pela release mais
  recente
  (`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`, com
  dono e repositório tirados do `GITHUB_REPOSITORY` ou do remote `origin`, nunca escritos no
  código). Veja o `docs/pdf.md`.

- `build/cv-<size>[-<tags>].<lang>.json` e `.pdf`: o currículo pedido com `--size`, `--tags`,
  `--lang` e `--show`. O JSON é a seleção; o PDF acrescenta os campos do `--show`. O `build/` é
  ignorado pelo git.
- Campos privados (`--show`): só nos PDFs de `build/`, nunca em `content/`. Veja o `docs/pdf.md`.
