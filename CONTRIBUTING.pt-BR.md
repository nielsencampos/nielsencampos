# Como contribuir

[English](CONTRIBUTING.md) · **Português (Brasil)** · [Español (Latinoamérica)](CONTRIBUTING.es-419.md)

Obrigado pelo interesse em contribuir com o projeto!

## O que este repositório aceita

Este repositório é duas coisas ao mesmo tempo: um template, o código que monta um currículo, e um
currículo montado com ele, o do Nielsen. As contribuições são para o template:

- Um bug nele: o build, o PDF, o site, as checagens ou a documentação quebrando no seu currículo;
- Um vazamento: qualquer dado privado chegando a um arquivo público (relate de forma privada, veja
  a [Política de Segurança](SECURITY.pt-BR.md));
- Uma ideia que deixe o template melhor para o currículo de todo mundo.

Sugestões para o currículo do próprio Nielsen são recusadas com carinho: ele já tem a skill
`/cv-review` e um dono muito apegado. Mas obrigado pela preocupação. Um pull request que edite o
`content/` ou o README do perfil à mão seria sobrescrito no build seguinte de qualquer jeito: os
dois são gerados.

## Primeiros passos

1. Faça um fork do repositório
2. Clone o seu fork:
   ```bash
   git clone https://github.com/<seu-usuario>/nielsencampos.git
   cd nielsencampos
   ```
3. Instale o [uv](https://docs.astral.sh/uv/), sincronize as dependências e instale os hooks do
   Git (uma vez só):
   ```bash
   uv sync
   uv run pre-commit install
   ```
4. Trabalhe com os dados fictícios, nunca com dados reais:
   ```bash
   uv run cv validate --data example_data.yml --strict
   uv run cv build --data example_data.yml --out /tmp/cv --size medium
   ```

## Os seus dados ficam privados

O `data.yml` e as traduções dele (`data.pt-BR.yml`, `data.es-419.yml`) estão no `.gitignore` e
nunca devem ir para um commit, ser colados numa issue ou num pull request, nem ser mostrados a um
assistente de IA. Testes, exemplos e relatos de bug usam o `example_data.yml`. Só a saída pública
do build vai para o repositório: o `content/` e os READMEs do perfil.

As skills do Claude Code em `.claude/skills/` são a única exceção, e só quando você escolhe usá-las:
`/cv-write` (bullets como habilidade + resultado mensurável), `/cv-review` (uma lista ordenada do
que corrigir, sem mudar nada), `/cv-tailor` (a variante para uma vaga, sem palavras-chave falsas),
`/cv-translate` (`pt-BR` e `es-419`) e `/cv-release` (todas as verificações, e o release só depois do
seu sim) leem o seu `data.yml` na sua própria sessão, então o assistente vê o que elas leem. Elas
nunca mostram os campos privados de `identity`, nunca inventam um número (o que falta vira um
`todo:`, que bloqueia o build) e nunca copiam os seus dados para um commit, uma issue ou um pull
request. `/cv-explain` faz o rascunho da explicação de um tópico, ou dos itens de uma vaga, em
`topics/` nas três línguas: conhecimento geral conferido na documentação oficial, nunca os seus
dados. Ela não abre o `data.yml`; só sugere a entrada de `topics` e a sua evidência para você
adicionar.

## Fazendo mudanças

- Crie uma branch a partir da `main` para a sua mudança; mantenha cada commit focado em uma
  única mudança lógica.
- Antes de abrir um pull request, rode as checagens que o CI roda:
  ```bash
  uv run pre-commit run --all-files    # higiene dos arquivos, ruff, ruff format, pyright, codespell, teste de vazamento
  uv run pytest --cov                  # testes, com cobertura de ramos (falha abaixo de 97%)
  uv run python scripts/check_docs.py  # links, âncoras e a mesma estrutura em todas as línguas
  ```
- **O teste de vazamento** (`uv run cv leak`, também um hook do pre-commit e um passo do CI)
  varre todos os arquivos commitados e os PDFs públicos em `build/release/`. Onde existe um
  `data.yml`, procura os valores privados dele (e-mail, telefone em qualquer formato, rua, CEP,
  data de nascimento) e os `settings.forbidden_terms`; em todo lugar, inclusive no CI, procura
  qualquer coisa com cara de e-mail, de telefone ou de CEP (do Brasil e dos Estados Unidos).
  Alguns valores fictícios são permitidos, só em arquivos de exemplo, testes, código e
  documentação: veja o `ALLOWED` em `src/cv/leak.py`. Num teste que precise de um valor com cara de real, monte o valor
  na hora (como faz o `tests/test_leak.py`) em vez de aumentar a lista.
- **Gramática e ortografia** da documentação nas três línguas, e do `content/`, são conferidas pelo
  [LanguageTool](https://languagetool.org/) no CI. Para rodar localmente é preciso Java 17 ou mais
  novo; o script baixa o LanguageTool (uns 400 MB) para `.cache/` uma vez só:
  ```bash
  scripts/languagetool.sh --background
  uv run python scripts/check_text.py
  ```
  Acrescente uma palavra ao `scripts/text_check.toml` só quando o LanguageTool estiver errado,
  nunca para esconder um erro de verdade.
- Se mudar o schema, atualize o `example_data.yml` e os dois arquivos de tradução dele no mesmo
  pull request, para que o exemplo continue passando no `cv validate --strict`.
- A documentação existe em três línguas: inglês (a principal), português do Brasil
  (`*.pt-BR.md`) e espanhol da América Latina (`*.es-419.md`), para CONTRIBUTING,
  CODE_OF_CONDUCT, SECURITY e toda página de `docs/`. Altere as três versões no mesmo pull request,
  com a mesma estrutura. Os READMEs da raiz são gerados pelo `cv build`: nunca os edite à mão.

## Enviando um pull request

1. Faça push da sua branch e abra um pull request contra a `main`.
2. Descreva o que mudou, o motivo e como você testou.
3. O CI precisa passar antes do merge.

Código, comentários, commits, issues e pull requests ficam em inglês. A conversa nas issues
e nos PRs pode ser em português, sem problema.

## Relatando bugs ou sugerindo recursos

Use os modelos de issue (Bug report ou Feature request) ao abrir uma issue.
