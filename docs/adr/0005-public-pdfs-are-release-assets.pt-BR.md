# ADR 0005: os PDFs públicos são assets de release

[English](0005-public-pdfs-are-release-assets.md) · **Português (Brasil)** · [Español (Latinoamérica)](0005-public-pdfs-are-release-assets.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 4 (o site) e 5 (releases)

## Contexto

O site e o README oferecem o currículo em PDF, em todos os tamanhos e línguas: nove arquivos para
três línguas. Eles são públicos, mas são gerados localmente
([ADR 0004](0004-generation-is-local.pt-BR.md)), e todo build os muda (a tag de versão está no
rodapé).

## Opções

- **Fazer commit deles** (`content/` ou `assets/`). Links simples, mas nove binários reescritos a
  cada build: o histórico cresce com cópias que ninguém compara, e um PDF que um dia teve um erro
  fica no histórico mesmo após a correção.
- **Gerá-los no CI** a partir do `content/`. Nada binário no git, mas o CI precisaria do template
  do PDF, das fontes e do Pango, e de um segundo jeito de gerar o mesmo arquivo.
- **Anexá-los a uma release do GitHub.** Cada versão ganha os seus PDFs como assets, e o GitHub
  serve os mais novos num endereço fixo.

## Decisão

Assets de release. O `cv build` os escreve em `build/release/cv-<size>.<lang>.pdf` (ignorado pelo
git), e o `cv release` cria a tag e a release com eles. O site e o README apontam para
`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`; o dono
e o repositório vêm do `GITHUB_REPOSITORY` ou do remote `origin` e nunca ficam escritos no código.

## Consequências

- Nenhum binário no git, e um PDF pode ser retirado apagando a release dele.
- Cada versão guarda os seus próprios PDFs junto da sua tag.
- Até a primeira release, os links dos PDFs dão 404, e é uma release que os atualiza.
- Os links acompanham o repositório: uma cópia feita a partir do template aponta para as suas
  próprias releases sem nenhuma mudança.
