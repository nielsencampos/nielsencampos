# ADR 0003: o schema do data.yml

[English](0003-the-schema.md) · **Português (Brasil)** · [Español (Latinoamérica)](0003-the-schema.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 1 (o schema)

## Contexto

O `data.yml` é a única fonte de todas as saídas, escrito à mão por uma pessoa que nem sempre é
programadora, em três línguas. Um erro nele precisa parar o build com uma mensagem que diga onde e
o quê, antes que qualquer coisa seja escrita; um campo com um erro de digitação no nome não pode
ser ignorado em silêncio. O mesmo arquivo é a entrada do teste de vazamento, então o que é público
e o que não é precisa ser sabido sem perguntar ao arquivo.

## Opções

- **Modelos Pydantic** em Python, ao lado do código que os usa: tipos, valores padrão,
  validadores e caminhos de erro de graça; o pyright os lê.
- **JSON Schema** conferido sobre o YAML: neutro quanto à linguagem e amigável para os editores,
  mas as regras entre itens (ids únicos, tamanhos, a evidência de um tópico) continuariam sendo
  código, escrito separado dele.
- **`dataclasses` simples** com checagens escritas à mão: nenhuma dependência, e cada mensagem para
  escrever à mão.

E, para as traduções:

- **No próprio item**: `title: {en: ..., pt-BR: ...}` em cada item. Um arquivo só, mas cada item
  triplica, e quem escreve numa língua precisa passar os olhos pelas outras duas.
- **Arquivos separados**: `data.<lang>.yml`, os mesmos textos indexados pelos ids dos itens.

## Decisão

Pydantic (`src/cv/schema.py`), com estas regras:

- **Campos desconhecidos são erro** (`extra="forbid"`) e os modelos são imutáveis.
- **Todo item tem um `id`**: em minúsculas com hifens, único na sua seção, nunca alterado. As
  traduções e os nomes dos arquivos do LinkedIn são indexados por ele, então reordenar ou
  reescrever um item não quebra nada.
- **Os tamanhos se aninham**: o `short` é um recorte do `medium`, e o `medium` do `extended`. Um
  item lista o menor tamanho em que está e todos os maiores (`[medium, extended]`); qualquer outra
  coisa é um erro que diz qual lista escrever. As páginas de um tamanho então nunca deixam de ter o
  que um menor tem.
- **As tags** são uma lista fixa (`architect`, `fde`, `backend`, `analytics`), então um erro de
  digitação não consegue criar uma variante nova.
- **O `todo`** marca uma pergunta em aberto, como um número que falta; ele bloqueia o build.
- **O que é público fica no código**: `PUBLIC_IDENTITY_FIELDS` e `PUBLIC_ADDRESS_FIELDS`. O
  currículo público é gerado a partir de um `PublicIdentity`, que não tem campo para mais nada.
- As regras que comparam itens (termos proibidos, a evidência dos tópicos) ficam em
  `src/cv/checks.py`; elas rodam depois que o schema aceita o arquivo.

As traduções são **arquivos separados**, `data.<lang>.yml` (`src/cv/i18n.py`): o arquivo principal
é escrito na primeira língua do `cv.toml`, e cada tradução tem o mesmo aninhamento, por id. Nomes
(empresas, escolas, produtos, tecnologias) não são traduzidos. Um texto que falta numa tradução é
um aviso (um erro com `cv validate --strict`); uma chave que o arquivo principal não tem é sempre um
erro, já que significa que um id foi renomeado.

## Consequências

- Mais uma dependência em tempo de execução, o Pydantic, já usado pela maioria das ferramentas
  Python.
- Todo erro cita o campo pelos ids do caminho dele
  (`experience[acme-senior].bullets[migration].sizes`) e diz o que está errado.
- Um campo novo é uma linha num modelo, mais o `example_data.yml` e as traduções dele, que o CI
  valida com `--strict`.
- Renomear um id significa renomeá-lo em todas as traduções também; o `cv validate` lista cada um
  que ficou para trás.
