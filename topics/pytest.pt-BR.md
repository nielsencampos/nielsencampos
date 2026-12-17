---
topic: pytest
links:
  - {title: "Documentação do pytest", url: "https://docs.pytest.org/"}
---
O pytest é o framework de testes mais usado em Python. Os testes são funções comuns cujos nomes começam com `test`, e as verificações usam o assert normal da linguagem, que o pytest reescreve para mostrar diferenças detalhadas quando uma asserção falha. Ele descobre os testes automaticamente, executa suítes escritas para o módulo unittest da biblioteca padrão e é estendido por um grande ecossistema de plugins que cobre relatórios de cobertura, execução paralela, mocks, código assíncrono e mais.

Seu conceito central é a fixture: uma função que fornece preparação e limpeza, como um diretório temporário, uma conexão com banco de dados ou um cliente de testes, injetada nos testes ao ser nomeada como parâmetro e com escopo por teste, módulo ou sessão. A parametrização executa um mesmo teste com várias entradas, e os markers selecionam ou pulam grupos de testes. Em trabalhos de backend e de dados, o pytest conduz testes unitários de transformações, testes de integração contra contêineres e testes de API por meio dos clientes de teste dos frameworks. Um risco é a proliferação de fixtures: fixtures muito encadeadas ou de escopo amplo aceleram as suítes, mas podem esconder dependências e acoplar os testes a estado compartilhado.
