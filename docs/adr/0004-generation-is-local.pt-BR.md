# ADR 0004: a geração é local

[English](0004-generation-is-local.md) · **Português (Brasil)** · [Español (Latinoamérica)](0004-generation-is-local.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 2 (a seleção e o conteúdo público)

## Contexto

O `data.yml` guarda o e-mail, o telefone, o endereço, a data de nascimento e os nomes que nunca
podem ser escritos. As saídas públicas (o site, o README, os textos do LinkedIn, os PDFs públicos)
são feitas a partir dele. Alguma coisa precisa rodar o `cv build` com os dados reais, e o que
quer que o rode vê todos eles.

## Opções

- **No CI, com os dados num secret.** Um secret do GitHub guarda o `data.yml` (ou uma cópia
  criptografada dele), e um workflow gera as saídas e faz o commit delas. Tudo é automático, mas
  os dados reais ficam nas mãos de cada workflow, de cada action que ele usa e de cada log que ele
  escreve; um erro num passo, ou uma action comprometida, pode publicá-los.
- **Num repositório privado** que gera e faz push para o público. Os dados ficam versionados, ao
  custo de dois repositórios e de um token que escreve no público.
- **No computador do dono.** O `cv build` roda onde o `data.yml` está, e só a saída pública dele
  vai para um commit.

## Decisão

A geração é local. O `data.yml` e as traduções dele estão no `.gitignore`, nunca no git, nunca no
CI. O `cv build` escreve a saída pública (`content/`, os READMEs de perfil e os PDFs públicos em
`build/release/`) no computador do dono; só o `content/` e os READMEs vão para o commit.

O CI nunca gera nada a partir de dados reais. Ele confere o código e o exemplo
(`cv validate --strict` e um build do `example_data.yml`), roda o teste de vazamento genérico em
todo arquivo commitado e gera o site a partir do `content/` commitado, ou do exemplo quando não há
nenhum.

## Consequências

- Os dados reais não podem vazar pelo CI: o CI nunca os tem.
- Nada é automático: uma mudança no currículo é um `cv build` e um commit. O `cv release` faz o
  resto num comando só.
- O teste de vazamento tem duas formas: a pessoal, com os valores reais, roda onde eles estão (o
  hook do pre-commit e o `cv release`); a genérica, pelo formato, roda em todo lugar.
- Um backup do `data.yml` é tarefa do dono; o git não o guarda.
