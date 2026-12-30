# Faça o seu currículo a partir deste repositório

[English](template.md) · **Português (Brasil)** · [Español (Latinoamérica)](template.es-419.md)

<p align="center">
  <img src="../assets/logo-wordmark.svg" alt="currículo como código: um arquivo privado, quatro saídas: PDF, site, README, LinkedIn" width="480">
</p>

Este repositório é um currículo escrito como código. Um arquivo privado, o `data.yml`, guarda tudo
sobre você; o `cv build` o transforma em quatro saídas públicas que sempre concordam entre si: o
PDF, um site no GitHub Pages, o README de perfil do GitHub e os textos para colar no LinkedIn. O
código não cita nenhum dono, então o mesmo repositório serve para qualquer pessoa. Esta página
mostra como torná-lo seu.

## O que você precisa

- [uv](https://docs.astral.sh/uv/) (ele instala o Python certo sozinho) e git.
- Pango, para o PDF: já vem na maioria dos desktops Linux; `brew install pango` no macOS. Veja o
  [pdf.pt-BR.md](pdf.pt-BR.md#requisitos).
- O [GitHub CLI](https://cli.github.com/) (`gh`), com login feito, para publicar uma release.
- Node, só para ver o site no seu computador: a versão do `engines` no `site/package.json`.

## 1. O seu próprio repositório

No GitHub, clique em **Use this template** (ou faça um fork, ou clone e faça push para um repositório novo).
Para o README aparecer no seu perfil do GitHub, dê ao repositório exatamente o nome do seu usuário:
`<user>/<user>`.

```bash
git clone https://github.com/<user>/<user>.git
cd <user>
uv sync
uv run pre-commit install
```

O que veio com a cópia e não é seu:

- [ ] `README.md`, `README.pt-BR.md`, `README.es-419.md` e `content/` são o currículo do dono
      anterior: o seu primeiro `cv build` substitui todos eles.
- [ ] `assets/photo.png`, se existir: troque pela sua ou apague (o site passa a mostrar a
      `assets/example-photo.png`).
- [ ] `LICENSE`: coloque o seu nome na linha de copyright.
- [ ] O `SECURITY.md` e as traduções dele mandam as pessoas para o relato privado de
      vulnerabilidades do GitHub: ative-o nas configurações de segurança do repositório, ou
      escreva ali um contato.
- [ ] O `docs/adr/` conta por que este projeto é feito do jeito que é. Mantenha-o ou apague-o.

## 2. Os seus dados

```bash
cp example_data.yml data.yml
cp example_data.pt-BR.yml data.pt-BR.yml
cp example_data.es-419.yml data.es-419.yml
```

O `data.yml`, o `data.pt-BR.yml` e o `data.es-419.yml` estão no `.gitignore`: eles nunca saem do
seu computador. Troque tudo o que há neles pelos seus dados; no topo do `example_data.yml`, há um comentário
que explica cada campo. Em resumo:

| Bloco | O quê |
|---|---|
| `settings` | o seu fuso horário (um nome IANA, para a tag de versão) e os `forbidden_terms`, nomes que nunca podem aparecer em lugar nenhum |
| `identity` | quem você é: os campos públicos e os privados, como e-mail, telefone, endereço e data de nascimento (veja [o modelo de privacidade](#o-modelo-de-privacidade)) |
| `summary` | um resumo por tamanho: `short`, `medium`, `extended` |
| `experience`, `projects` | cada um com um `id` e bullets; cada bullet com os seus `sizes` e `tags` |
| `education`, `certifications`, `languages`, `skills`, `content`, `interests`, `topics` | o resto do currículo |
| `linkedin` | o Sobre do LinkedIn, do jeito que você quer que ele fique escrito |

Três regras valem para todo item:

- **`id`** é curto, em minúsculas e com hifens (`acme-senior`), e não muda: as traduções e os
  nomes dos arquivos do LinkedIn usam o id.
- **`sizes`**: `short` é um recorte de `medium`, e `medium` de `extended`. Um item em `short`
  lista os três; um em `medium` lista `medium` e `extended`.
- **`todo`**: uma pergunta em aberto sobre um item, como um número que falta. Enquanto houver uma,
  o build para e diz onde.

Cada tópico também precisa da sua explicação em `topics/`, em todas as línguas: arquivos públicos
de conhecimento geral, não dados, com o logotipo do produto quando houver um. Muitos já estão lá;
para um novo, a skill `/cv-explain` faz o rascunho dos três arquivos
([ADR 0007](adr/0007-topic-explanations.pt-BR.md)).

A foto é pública: coloque-a em `assets/photo.png` e defina `identity.photo: assets/photo.png`.

### Traduções

O `data.yml` é escrito na primeira língua do `cv.toml`. Cada outra língua tem o seu arquivo,
`data.<lang>.yml`, com os mesmos textos indexados pelos ids dos itens, no mesmo aninhamento.
Nomes (empresas, escolas, produtos, tecnologias) são escritos uma vez só, no `data.yml`, e não
são traduzidos. Do endereço, só o país da localização pública é traduzido
(`identity.address.country`); a cidade e o estado são nomes, escritos como no `data.yml`.
Um país do `birthplace` ou das `other_citizenships` diferente dele é traduzido pelo nome escrito no
`data.yml` (`identity.countries.Italy: Itália`); só o `--show nationality` o escreve.

```yaml
experience:
  acme-senior:
    title: Engenheira de Dados Sênior
    bullets:
      migration: Migrei 120 relatórios ...
```

Um nome que é só uma descrição também pode ser traduzido, se você quiser: a empresa de uma
experiência e uma habilidade, pelo nome escrito no `data.yml`. Sem isso, ficam como no `data.yml`.

```yaml
experience:
  freelance:
    company: Autônomo
skills:
  AI agents: agentes de IA
```

## 3. As configurações: `cv.toml`

O `cv.toml` vai para o commit: ele guarda as escolhas do projeto, não os seus dados.

| Configuração | O quê |
|---|---|
| `languages` | as línguas de todas as saídas; a primeira é a língua principal e a raiz do site. Cada língua precisa das suas palavras no `src/cv/labels.py` |
| `linkedin_languages` | as línguas dos textos do LinkedIn, entre as de `languages` (`["en"]` para um perfil só em inglês); sem ela, todas |
| `lookback_years` | experiência com data só se ela termina dentro desse número de anos antes do build |
| `tz_suffix` | como é escrito o fuso horário da tag de versão (`YYYYMMDD.HHMMSS.TZ`): `abbr` (BRT), `name` ou `offset` |

Para ter uma língua só, escreva `languages = ["en"]`: aí nenhum arquivo de tradução é necessário.

## 4. Valide e gere

```bash
uv run cv validate            # o schema, as regras entre itens e as traduções
uv run cv validate --strict   # uma tradução faltando é erro, não aviso
uv run cv build               # pergunta o tamanho, a língua, as tags e o que mostrar
```

O `cv build` sem opções escreve as saídas públicas (`content/`, os READMEs e os PDFs públicos em
`build/release/`) e pergunta qual currículo você quer para você. Com opções, ele não pergunta nada:

```bash
uv run cv build --size short --tags backend --lang en --show email,phone
```

O `--show` acrescenta campos privados àquele PDF, em `build/` (que nunca vai para um commit):
`email`, `phone`, `address`, `address-full`, `age`, `nationality`, `photo`, `education-dates`,
`grade`. Sem ele, o PDF não tem nada que o site não tenha. O `short` precisa caber em uma página A4
e o `medium` em duas: um mais longo não é escrito, e a correção é ter menos palavras, nunca uma
fonte menor. Veja o [pdf.pt-BR.md](pdf.pt-BR.md).

## 5. LinkedIn

O `cv build` escreve os textos do LinkedIn em `content/<lang>/linkedin/`, um arquivo por campo
(headline, seção Sobre, cada experiência, projeto, item em destaque, formação, certificação, habilidades,
idiomas e interesses), dentro dos limites do LinkedIn. Eles são um espelho exato do currículo
`extended`: cole-os como estão. Um item com `linkedin: false` fica de fora, assim como um tópico
cuja única evidência está num item desses. Veja o [content.pt-BR.md](content.pt-BR.md).

Eles são escritos, e seus limites conferidos, só nas línguas de `linkedin_languages` no `cv.toml`
(em todas, quando ela não está lá). Uma língua sem textos do LinkedIn não precisa da tradução do
`linkedin.about`.

Para o visual do perfil, o `uv run python scripts/brand.py` cria, só com os campos públicos, a capa
do LinkedIn (1584 × 396), uma imagem de 1280 × 640 para a prévia de compartilhamento do GitHub e de
outras redes, e a sua foto com fundo azul-escuro (`photo-blue.jpg`), em `build/brand/`. Envie-as à
mão.

## 6. O site

O site é feito só a partir do `content/`, em todas as línguas do `cv.toml`, e publicado pelo GitHub
Actions. Faça commit do `content/` e dos READMEs, faça push para a `main` e depois siga a lista do
[site.pt-BR.md](site.pt-BR.md#o-que-você-faz-no-github-uma-vez-só) (fonte do Pages, ambiente). Para
ver antes:

```bash
npm ci --prefix site
npm run build --prefix site    # ou `npm run example --prefix site`, a partir dos dados de exemplo
```

## 7. Uma release

Uma release marca com uma tag o que a `main` já tem e não faz commit nenhum: primeiro, faça o merge
do `content/` e dos READMEs do seu último build na `main`, por um pull request. Depois, na `main`
atualizada:

```bash
uv run cv release --dry-run   # gera e confere, não muda nada
uv run cv release             # pergunta, depois cria e envia a tag, publica e apaga as antigas
```

Uma release é uma versão do seu currículo: uma tag com o nome do momento do build
(`20261217.081100.BRT`) e uma release do GitHub com os PDFs públicos. O site e o README apontam
para os PDFs da release mais recente, a única mantida, então até a primeira esses links dão 404.
Veja o [release.pt-BR.md](release.pt-BR.md).

## O modelo de privacidade

| | Onde fica | Público |
|---|---|---|
| Nome, headline, tagline, pitch, modo de trabalho, foto, links e a cidade, o estado e o país do endereço | `data.yml` → `content/`, os READMEs, o site, os PDFs públicos | sim |
| E-mail, telefone, rua, número, bairro, CEP, data de nascimento, local de nascimento, outras cidadanias | só no `data.yml`; num PDF de `build/` quando você pede com `--show` | nunca |
| `settings.forbidden_terms` | só no `data.yml` | nunca, nem a lista |
| `data.yml`, `data.<lang>.yml` | o seu computador | nunca: `.gitignore`, e o CI nunca precisa deles |

- O que é público é uma lista fixa no código (`PUBLIC_IDENTITY_FIELDS` em `src/cv/schema.py`), e
  não uma escolha no `data.yml`: o build não tem como copiar nenhum outro campo para o `content/`.
- Tudo é gerado no seu computador. O CI só valida os dados de exemplo e publica o que você
  commitou ([ADR 0004](adr/0004-generation-is-local.pt-BR.md)).
- **O teste de vazamento**, `uv run cv leak`, roda em todo commit (hook do pre-commit), no CI e
  dentro do `cv release`. No seu computador, ele procura os seus valores privados, em qualquer
  formato, e os seus termos proibidos em todo arquivo commitado e todo PDF público; no CI, procura
  qualquer coisa com cara de e-mail, de telefone ou de CEP. Veja o [leak.pt-BR.md](leak.pt-BR.md).
- Nunca cole o `data.yml` numa issue, num pull request ou numa conversa com um assistente de IA.

## Para ir além

- [A documentação](README.pt-BR.md): todas as páginas e as decisões por trás delas.
- [CONTRIBUTING.pt-BR.md](../CONTRIBUTING.pt-BR.md): as checagens a rodar antes de um pull request.
