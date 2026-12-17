# Como contribuir

[English](CONTRIBUTING.md) · **Português (Brasil)** · [Español (Latinoamérica)](CONTRIBUTING.es-419.md)

Obrigado pelo interesse em contribuir com o projeto!

## Primeiros passos

1. Faça um fork do repositório
2. Clone o seu fork:
   ```bash
   git clone https://github.com/<seu-usuario>/nielsencampos.git
   cd nielsencampos
   ```
3. Instale o [uv](https://docs.astral.sh/uv/) e sincronize as dependências:
   ```bash
   uv sync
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

## Fazendo mudanças

- Crie uma branch a partir da `main` para a sua mudança; mantenha cada commit focado em uma
  única mudança lógica.
- Antes de abrir um pull request, rode as checagens que o CI roda:
  ```bash
  uv run pytest --cov        # testes, com cobertura de ramos (falha abaixo de 97%)
  uv run ruff check .        # lint
  uv run ruff format --check .
  uv run pyright             # tipos
  uv run codespell           # ortografia em inglês
  ```
- Se mudar o schema, atualize o `example_data.yml` e os dois arquivos de tradução dele no mesmo
  pull request, para que o exemplo continue passando no `cv validate --strict`.
- A documentação existe em três línguas: inglês (a principal), português do Brasil
  (`*.pt-BR.md`) e espanhol da América Latina (`*.es-419.md`), para README, CONTRIBUTING,
  CODE_OF_CONDUCT e SECURITY. Altere as três versões no mesmo pull request.

## Enviando um pull request

1. Faça push da sua branch e abra um pull request contra a `main`.
2. Descreva o que mudou, o motivo e como você testou.
3. O CI precisa passar antes do merge.

Código, comentários, commits, issues e pull requests ficam em inglês. A conversa nas issues
e nos PRs pode ser em português, sem problema.

## Relatando bugs ou sugerindo recursos

Use os modelos de issue (Bug report ou Feature request) ao abrir uma issue.
