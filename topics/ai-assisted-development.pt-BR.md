---
topic: AI-Assisted Development
links:
  - {title: "Boas práticas do Claude Code (em inglês)", url: "https://code.claude.com/docs/en/best-practices"}
  - {title: "Pesquisa DORA (em inglês)", url: "https://dora.dev/research/"}
---
O desenvolvimento assistido por IA é a prática de construir software com modelos de linguagem como parte do fluxo de trabalho, do autocompletar e do chat aos agentes de código que leem um repositório, editam arquivos, executam comandos e abrem pull requests. O trabalho do engenheiro passa de digitar cada linha para definir o escopo, dar contexto, tomar as decisões de projeto e avaliar o resultado. Isso reduz o tempo gasto com código repetitivo, migrações, testes e código desconhecido, e permite que uma pessoa conduza várias frentes de trabalho em paralelo.

O principal risco é um código que parece certo e não está, produzido mais rápido do que as pessoas conseguem revisar. As equipes respondem com os controles que a boa engenharia já usa, aplicados com mais rigor: tarefas pequenas com critérios de aceite explícitos, convenções e decisões de arquitetura escritas onde o agente as lê, testes automatizados, análise estática e verificações obrigatórias de CI, além de revisão humana antes do merge. O teste de mutação, ou seja, plantar defeitos de propósito, mostra se as verificações perceberiam um erro, e uma revisão em contexto separado evita herdar as suposições de quem escreveu. Permissões e sandboxes limitam o que um agente pode alterar. A responsabilidade pelo resultado continua com as pessoas que o aprovam.
