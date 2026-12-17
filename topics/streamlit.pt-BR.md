---
topic: Streamlit
links:
  - {title: "Documentação do Streamlit", url: "https://docs.streamlit.io/"}
---
Streamlit é um framework open source em Python, distribuído sob a licença Apache 2.0, que transforma scripts em aplicações web interativas para exploração de dados, dashboards e demonstrações de machine learning. Um app é um script Python comum que chama funções para exibir textos, tabelas, gráficos e widgets de entrada, sem precisar de HTML ou JavaScript. A Snowflake adquiriu a empresa por trás do projeto em 2022, e os apps também podem rodar nativamente dentro do Snowflake, onde os dados ficam na plataforma, sob seus controles de acesso.

Seu modelo de execução é o conceito central: cada interação do usuário executa o script de novo, do início ao fim, o que mantém o código simples, mas torna o gerenciamento de estado explícito. O session state guarda valores entre execuções, e os decorators de cache evitam repetir trabalho caro, como carregar dados ou modelos. Em trabalhos de dados, o Streamlit é comum em ferramentas internas, protótipos e interfaces para analistas sobre um data warehouse ou uma API. O trade-off é o controle: ele se destaca em interfaces rápidas e centradas em dados, mas produtos complexos, com várias páginas, layouts personalizados ou muita concorrência, costumam se encaixar melhor em uma stack web dedicada.
