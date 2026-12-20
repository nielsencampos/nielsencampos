# O PDF

[English](pdf.md) · **Português (Brasil)** · [Español (Latinoamérica)](pdf.es-419.md)

O `cv build` escreve dois tipos de PDF, ambos a partir da seleção do `src/cv/select.py` e do
template `src/cv/templates/` (Jinja2 + WeasyPrint, veja o [ADR 0001](adr/0001-pdf-engine.pt-BR.md)):

| Caminho | O quê | No commit |
|---|---|---|
| `build/release/cv-<size>.<lang>.pdf` | público: todas as línguas e tamanhos, sem tags, sem campo `--show`, sem foto. Anexado à release de cada versão; o site e o README apontam para eles pela release mais recente. | não: só como assets de release |
| `build/cv-<size>[-<tags>].<lang>.pdf` | o currículo pedido, com os campos do `--show` | não (o `build/` é ignorado pelo git) |

```
cv build --size short|medium|extended [--tags fde,backend] [--lang en|pt-BR|es-419]
         [--show email,phone,address,address-full,age,nationality,photo,education-dates,grade]
```

Sem `--size`, e num terminal, o `cv build` pergunta o tamanho, a língua, as tags e o que mostrar
(Enter aceita o padrão entre colchetes; `none` é uma lista vazia). As opções dadas na linha de
comando não são perguntadas de novo.

## `--show`

Sem `--show`, o PDF não tem nada que o `content/` não tenha. Cada opção acrescenta exatamente um
campo (`src/cv/private.py`):

| Opção | Acrescenta |
|---|---|
| `email` | o e-mail, como link `mailto:` |
| `phone` | o telefone, de E.164 para o formato internacional do país dele (`+55 11 98765-4321`, `+1 555-555-0123`); como foi guardado quando o número não pode ser lido |
| `address` | o bairro antes da cidade, do estado e do país; rua, número, complemento e CEP ficam escondidos |
| `address-full` | o endereço inteiro, na ordem do país dele (Brasil, Estados Unidos ou uma ordem genérica), com o CEP formatado conforme o país (`06000-000`, `62701-1234`) |
| `age` | a idade na data do build, calculada a partir da `birth_date` |
| `nationality` | o país do `birthplace` mais as `other_citizenships`. Num currículo traduzido, um país igual ao `identity.address.country` usa a tradução desse campo; qualquer outro país usa o `identity.countries.<país>` do arquivo de tradução |
| `photo` | a `identity.photo` (relativa à pasta do `data.yml`) no canto superior direito. Desligada por padrão: muitas vagas internacionais e ATS preferem sem foto |
| `education-dates` | o início e o fim de cada formação (fora isso, nunca o ano de conclusão) |
| `grade` | a nota de cada formação que tiver uma |

## Layout

- A4, uma coluna para o corpo, títulos de seção padrão (Resumo, Experiência, Projetos, Habilidades,
  Formação, Certificações, Idiomas; Conteúdo e Interesses nos tamanhos mais longos), texto real e
  selecionável, links clicáveis, PDF com tags de acessibilidade (PDF/UA-1). Habilidades em duas colunas,
  cada linha um `Group: a, b` inteiro.
- Inter, incluída em `assets/fonts/` (OFL, `assets/fonts/OFL.txt`); senão, uma Inter instalada.
- Rodapé: a tag de versão e `page/pages`. A tag vem do `cv.version.tag()`: `YYYYMMDD.HHMMSS.TZ`,
  o momento do build (veja o `docs/release.md`).
- Uma página pode quebrar no meio de uma entrada, nunca no meio de um bullet, nem entre a linha de
  título de uma entrada e o primeiro bullet dela.

## Limite de páginas

O `short` cabe em 1 página A4, o `medium` em 2, o `extended` não tem limite. Um PDF acima do seu
limite não é escrito: o build para com, por exemplo,
`short (en): 2 pages, over its budget of 1. Cut words or move bullets to extended; the font and the
margins do not shrink.` O limite vale para os PDFs públicos e para os com `--show` (as linhas a
mais também contam).

## Requisitos

O WeasyPrint precisa do Pango do sistema: já vem na maioria dos desktops Linux e nos runners Ubuntu
do GitHub (senão, `apt install libpango-1.0-0 libpangoft2-1.0-0`); `brew install pango` no macOS.
