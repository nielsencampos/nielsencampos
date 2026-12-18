# ADR 0007: as explicações dos tópicos

[English](0007-topic-explanations.md) · **Português (Brasil)** · [Español (Latinoamérica)](0007-topic-explanations.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: depois da 8 (tópicos)

## Contexto

Cada tópico do currículo (Snowflake, Data Quality, Mentoring...) ganha uma explicação de um a três
parágrafos: conhecimento geral correto, não nas palavras do dono, para o dono estudar e para quem
lê ver que o dono conhece o assunto, com o logotipo do produto quando houver um. Até agora um
tópico podia ter um `explain` de uma linha no `data.yml`, traduzido no `data.<lang>.yml`. Mas uma
explicação não é um dado pessoal: é a mesma para qualquer pessoa, é longa, precisa de revisão como
qualquer texto do repositório, e um currículo feito a partir do template pode reaproveitá-la.

## Opções

- **Manter o `explain` no `data.yml`.** Texto privado, ignorado pelo git e sem testes para algo
  público; três parágrafos num campo de YAML, traduzidos chave por chave.
- **Arquivos em `topics/`, lidos direto pelo site.** Públicos e revisados, mas o site montaria uma
  página a partir do repositório no commit atual e não do build da versão, e precisaria da sua
  própria cópia da regra que transforma um tópico num nome de arquivo.
- **Arquivos em `topics/`, copiados pelo `cv build` para o `content/`.** Públicos e revisados; o
  site continua feito só a partir do `content/`, como todas as outras páginas do currículo.

## Decisão

A última. `topics/<slug>.md` na língua principal e `topics/<slug>.<lang>.md` nas outras, cada um
com um front matter (`topic`, como no `data.yml`; `logo`, só no arquivo principal; `links` para
saber mais) e de um a três parágrafos. `cv.topics.slug` é a única função que dá nome a um arquivo.
O `Topic.explain` e as suas chaves de tradução deixaram de existir. O `cv build` escreve
`content/<lang>/topics/<slug>.json` para cada tópico dos dados e põe o logotipo em
`content/logos/`; cada tópico no JSON do currículo leva o seu `slug` (formato 3 do conteúdo). O
`site/prepare.mjs` faz a partir dele a página `topics/<slug>/`, com link a partir de `topics/`.

O `cv validate` avisa quando um tópico não tem explicação numa língua, e o `--strict` (a CI, no
exemplo, e todo build) torna isso um erro; um arquivo que existe, mas está errado (outro tópico,
mais de três parágrafos, um logotipo que falta) é sempre um erro. O LanguageTool verifica os
`topics/*.md` nas três línguas.

Os logotipos são arquivos SVG guardados em `topics/logos/`, listados no seu `NOTICE`: marcas do
Simple Icons (CC0, cada uma na cor da marca) e um ícone neutro do Lucide (ISC) para as marcas que o
Simple Icons não tem (Microsoft, AWS, dbt) e para os tópicos abstratos. Eles só identificam o
produto ao lado do nome, e as páginas com logotipos dizem que são marcas dos seus donos.

## Consequências

- As explicações são revisadas em pull requests, verificadas quanto à gramática e compartilhadas
  com quem usa o template; o `data.yml` guarda só o que é sobre o dono.
- O `content/` tem uma cópia de cada explicação usada: a versão do site mostra o texto do seu build.
- Um tópico novo bloqueia o build até ter explicação em todas as línguas; a skill `cv-explain` faz o
  rascunho dos três arquivos para revisão.
