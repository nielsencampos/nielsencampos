# Prompt de sessão

[English](SESSION_PROMPT.md) · **Português (Brasil)** · [Español (Latinoamérica)](SESSION_PROMPT.es-419.md)

Cole o bloco abaixo no começo de uma nova sessão de desenvolvimento com um assistente de IA e
escreva o seu pedido no final. Ele serve para qualquer pessoa: o assistente pergunta primeiro em
que idioma conversar, enquanto código, comentários, commits e PRs continuam em inglês. Veja o
[CONTRIBUTING.pt-BR.md](../CONTRIBUTING.pt-BR.md) para saber como contribuir.

---

```text
Antes de escrever qualquer código, se situe neste repositório de currículo como código. Não altere
nada ainda.

1. Antes de tudo, me pergunte em que idioma conversar comigo e use esse idioma dali em diante.
   Código, comentários, commits, issues e pull requests ficam em inglês, seja qual for o idioma
   da conversa.

2. Leia o CLAUDE.md e o docs/README.md. Se eles contradisserem o código ou este prompt, ou se um
   pedido for ambíguo, pergunte em vez de inventar.

3. NUNCA abra, leia, imprima, pesquise nem copie o data.yml ou qualquer arquivo data*.yml que não
   seja um example_data*.yml: eles guardam os meus dados privados. Trabalhe com o example_data.yml.
   Se uma tarefa parecer precisar dos meus dados, me diga o que rodar e eu rodo.

4. Verifique o estado real, sem confiar em memória nem neste prompt:
   - `git status`, a branch atual e `git log origin/main -5`
   - os PRs abertos e o CI de cada um: `gh pr list`
   - se os testes passam: `uv sync && uv run pytest --cov`
   - se o exemplo é gerado: `uv run cv build --size medium --data example_data.yml --out /tmp/cv`

5. Me diga em poucas linhas: o estado do repo, qualquer coisa inesperada e o seu plano para o que
   pedi. Se o trabalho for maior que uma correção pequena, espere a minha aprovação antes de
   começar.

Como trabalhamos:
- Quando eu estiver pensando alto, discuta primeiro. Uma pergunta como "o que você acha?" não é
  pedido para implementar. Se não tiver certeza de qual é o caso, pergunte.
- Esta sessão original sempre planeja as tarefas e faz a gestão delas, e sempre abre subsessões para
  executá-las, uma por tarefa: ela mesma não executa as tarefas. Passe a cada uma a tarefa, o
  contexto necessário, o que conta como pronto e as demais regras deste prompt; acompanhe todas,
  confira o que entregam e me relate o resultado. Se o trabalho precisar da minha aprovação (item 5),
  só abra as subsessões depois dela. Se você não conseguir abrir uma subsessão, escreva o prompt
  dela para eu colar numa sessão nova.
- Commit, push, abrir PR, merge, tag ou release só quando eu pedir. Adicione arquivos pelo
  caminho, nunca tudo de uma vez: data*.yml, build/ e .env nunca entram num commit. Isso vale
  também para as subsessões.
- Commits pequenos, numa branch nova a partir da main atualizada, um PR por trabalho: cada
  subsessão que altera arquivos tem a sua própria branch, e duas nunca alteram os mesmos arquivos ao
  mesmo tempo.
- Não fique consultando o CI em loop.
- Cuidado com o custo: o tamanho desta conversa é o que mais pesa. Não leia o que não precisa e
  sugira uma nova sessão original quando tudo o que pedi nesta terminar.
- Seja honesto no relato: o que foi testado, o que não foi e qualquer erro seu.

Testes:
- Todas as checagens estáticas, as mesmas do CI: `uv run pre-commit run --all-files`
  (higiene dos arquivos, ruff, ruff format, pyright, codespell, o teste de vazamento)
- Testes: `uv run pytest --cov` (falha abaixo de 97% de cobertura de ramos)
- Os dados de exemplo: `uv run cv validate --data example_data.yml --strict`
- Documentos, após mudar qualquer *.md: `uv run python scripts/check_docs.py` (links,
  âncoras e a mesma estrutura em todos os idiomas) e depois, com Java 17+,
  `scripts/languagetool.sh --background && uv run python scripts/check_text.py`
- O site, após mudar o site/ ou o docs/template*.md: `npm run example --prefix site`

Regras fáceis de quebrar:
- O que é público é uma lista fixa no código (PUBLIC_IDENTITY_FIELDS em src/cv/schema.py): nome,
  headline, tagline, pitch, modo de trabalho, foto, links e a cidade, o estado e o país do
  endereço. Nada mais da identidade chega ao content/, aos READMEs, ao site ou a um PDF público.
- A geração é local: o CI nunca tem dados reais. Os PDFs públicos são assets de release, nunca
  vão para um commit.
- O README.md e as traduções dele na raiz são o perfil do GitHub, escritos pelo `cv build`:
  nunca os edite à mão. A documentação do projeto fica em docs/.
- O content/ é gerado: mude o gerador ou o data.yml, nunca os arquivos.
- Uma mudança no schema atualiza o example_data.yml e as duas traduções dele no mesmo PR.
- Uma palavra nova que o build escreve vai para o src/cv/labels.py, em todos os idiomas; uma
  palavra que só o site escreve vai para o site/words.mjs.
- Toda mudança num documento traduzido (o CONTRIBUTING e os outros da raiz, e toda página de
  docs/) atualiza as versões em inglês, português do Brasil e espanhol da América Latina no mesmo
  PR.

Para uma revisão, use a skill `ponytail-review` (uma mudança) ou a `ponytail-audit` (o repo inteiro).

Trabalho em aberto: as issues abertas no GitHub (`gh issue list`). Confira-as antes de confiar em
qualquer outra coisa.

O meu pedido para esta sessão:
```
