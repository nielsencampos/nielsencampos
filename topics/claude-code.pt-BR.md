---
topic: Claude Code
links:
  - {title: "Visão geral do Claude Code (em inglês)", url: "https://code.claude.com/docs/en/overview"}
---
O Claude Code é a ferramenta de programação agêntica da Anthropic. A partir de uma tarefa em linguagem natural, ele lê a base de código, edita arquivos, executa comandos como testes e builds e trabalha com o git, repetindo esse ciclo até a mudança estar pronta e verificada. Ele está disponível como ferramenta de linha de comando no terminal, como extensão para o VS Code e para as IDEs da JetBrains, em um app desktop e no navegador, e também pode rodar de forma não interativa em scripts e pipelines de CI; todas essas interfaces compartilham o mesmo motor e a mesma configuração de projeto.

Seu comportamento é definido por alguns conceitos. Um arquivo CLAUDE.md guarda instruções do projeto, como convenções, comandos e notas de arquitetura, carregadas no início de cada sessão. Skills empacotam workflows repetíveis que podem ser acionados sob demanda, hooks executam comandos de shell antes ou depois de ações específicas para garantir formatação, lint ou políticas, e subagentes assumem subtarefas delegadas em um contexto próprio. Servidores MCP o conectam a sistemas externos, como bancos de dados, issue trackers ou documentação. Um sistema de permissões controla quais ferramentas e comandos podem rodar sem confirmação, e é a principal alavanca para equilibrar autonomia e segurança.
