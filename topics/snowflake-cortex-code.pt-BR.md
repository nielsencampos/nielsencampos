---
topic: Snowflake Cortex Code
links:
  - {title: "Documentação do Cortex Code (em inglês)", url: "https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code"}
---
O Snowflake Cortex Code é o agente de programação com IA da Snowflake para engenharia de dados, analytics, machine learning e construção de agentes. Disponível de forma geral desde o início de 2026, ele funciona no Snowsight, a interface web da Snowflake, dentro de Workspaces e das páginas de administração; como aplicativo desktop; e como agente de linha de comando que roda em um terminal local e se conecta a uma conta Snowflake. Seu diferencial é conhecer o contexto da conta, como bancos de dados, schemas, tabelas e modelos semânticos, e não apenas o código de um repositório.

As tarefas típicas incluem gerar e explicar SQL e Python, otimizar consultas lentas, construir notebooks e pipelines, responder perguntas de administração da conta e explorar dados. No terminal, ele também executa SQL, usa comandos de shell e git, segue arquivos de instruções do repositório e pode ser estendido com ferramentas próprias e servidores MCP. Como age por meio da role do usuário no Snowflake, ele herda o controle de acesso baseado em roles, e o que pode ler ou alterar fica limitado aos grants existentes. Como em qualquer agente de código, as mudanças propostas devem ser revisadas antes de aplicadas, sobretudo as que afetam objetos de produção ou geram custos de computação.
