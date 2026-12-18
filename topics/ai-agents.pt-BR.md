---
topic: AI Agents
links:
  - {title: "Building effective agents (Anthropic, em inglês)", url: "https://www.anthropic.com/engineering/building-effective-agents"}
  - {title: "Software agent (Wikipédia, em inglês)", url: "https://en.wikipedia.org/wiki/Software_agent"}
---
Um agente de IA é um sistema em que um modelo de linguagem de grande porte conduz o próprio trabalho: recebe um objetivo, decide quais ferramentas chamar, observa os resultados e repete esse ciclo até concluir a tarefa ou atingir uma condição de parada. As ferramentas podem ser qualquer coisa exposta por uma interface de funções, como busca, consultas SQL, execução de código, acesso a arquivos ou APIs internas. Isso é diferente de um workflow fixo, em que o código define cada etapa e o modelo só preenche partes dela.

Agentes práticos combinam planejamento, que divide a tarefa em etapas, com memória, que mantém o contexto relevante entre etapas e sessões por meio de resumos, arquivos ou recuperação, e guardrails, como checagens de permissão, sandboxes, limites de orçamento e aprovação humana para ações arriscadas. Em dados e backend, eles são usados para mudanças de código, perguntas analíticas sobre data warehouses, triagem de incidentes e automação operacional. Os principais trade-offs são custo, latência e confiabilidade, por isso se prefere o desenho mais simples que funcione, e os agentes são avaliados em tarefas realistas, com traces registrados, antes de receber acesso à produção.
