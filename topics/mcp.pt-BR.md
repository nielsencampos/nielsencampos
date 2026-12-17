---
topic: MCP
links:
  - {title: "Model Context Protocol (em inglês)", url: "https://modelcontextprotocol.io/"}
  - {title: "Especificação do MCP (em inglês)", url: "https://modelcontextprotocol.io/specification/latest"}
---
O Model Context Protocol (MCP) é um protocolo aberto que padroniza como aplicações de IA se conectam a ferramentas e dados externos. Lançado pela Anthropic no fim de 2024, ele tem um papel parecido com o do Language Server Protocol: em vez de cada assistente precisar de uma integração própria para cada sistema, uma aplicação host usa clientes MCP para conversar com servidores MCP que expõem recursos em um formato comum. Em dezembro de 2025, o MCP foi doado à Agentic AI Foundation, um fundo dirigido da Linux Foundation, e seus mantenedores continuam responsáveis pelas decisões técnicas.

As mensagens usam JSON-RPC 2.0 e trafegam por dois transportes padrão: stdio, para servidores locais iniciados como subprocessos, e Streamable HTTP, para servidores remotos. Os servidores oferecem três primitivas: tools, funções que o modelo pode chamar; resources, dados que a aplicação pode ler como contexto; e prompts, templates reutilizáveis. Os clientes podem oferecer elicitation, que permite ao servidor pedir mais informações ao usuário. Em dados, servidores MCP costumam encapsular bancos de dados, data warehouses, catálogos e APIs internas. Como tools equivalem à execução arbitrária de código, os hosts precisam obter o consentimento do usuário, restringir credenciais e tratar descrições e saídas de servidores não confiáveis como entrada não confiável.
