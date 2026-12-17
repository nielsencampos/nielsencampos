---
topic: OpenAPI
links:
  - {title: "Especificação OpenAPI", url: "https://spec.openapis.org/oas/latest.html"}
---
A OpenAPI Specification é um padrão neutro em relação a fornecedores e independente de linguagem para descrever APIs HTTP em um documento YAML ou JSON legível por máquina. A descrição lista os caminhos, operações, parâmetros, corpos de requisição e resposta, esquemas de autenticação e modelos de dados de uma API, estes últimos expressos com JSON Schema. Ela nasceu da especificação Swagger e é mantida pela OpenAPI Initiative, sob a Linux Foundation; no fim de 2026, a versão publicada mais recente é a 3.2.1, uma versão de correção da 3.2.

No backend, um documento OpenAPI funciona como contrato entre quem produz e quem consome a API. As equipes o escrevem primeiro e geram a partir dele stubs de servidor e SDKs de cliente, ou o geram a partir do código, como fazem frameworks como o FastAPI com base em type hints. O mesmo documento alimenta documentação interativa como o Swagger UI, servidores de mock, testes de contrato e API gateways. O trade-off central é entre os fluxos design-first e code-first: o primeiro melhora a revisão e o trabalho em paralelo, enquanto o segundo mantém a descrição mais próxima da implementação, mas pode expor detalhes acidentais.
