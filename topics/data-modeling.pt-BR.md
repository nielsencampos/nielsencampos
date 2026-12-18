---
topic: Data Modeling
links:
  - {title: "Modelagem de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_modeling"}
  - {title: "Modelagem dimensional (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Dimensional_modeling"}
---
Modelagem de dados é o processo de definir como os dados são estruturados, relacionados e restringidos, para que os sistemas os armazenem de forma consistente e as pessoas consigam entendê-los e consultá-los. Os modelos costumam ser construídos em três níveis: um modelo conceitual, que captura as entidades de negócio e seus relacionamentos; um modelo lógico, que acrescenta atributos, chaves e regras sem depender de um produto; e um modelo físico, que mapeia tudo para tabelas, colunas, tipos, índices e partições em um banco de dados específico. Um bom modelo torna explícito o significado dos dados e evita ambiguidades muito antes de qualquer consulta ser escrita.

Cargas de trabalho diferentes pedem estilos diferentes. Sistemas operacionais costumam usar modelos normalizados, muitas vezes até a terceira forma normal, para evitar redundância e anomalias de atualização. Sistemas analíticos usam frequentemente a modelagem dimensional da tradição Kimball, com tabelas fato de eventos mensuráveis cercadas por tabelas de dimensão descritivas em esquemas estrela ou floco de neve, incluindo dimensões de variação lenta para registrar o histórico. O Data Vault separa chaves de negócio, relacionamentos e atributos descritivos em hubs, links e satellites, privilegiando a auditabilidade e a integração incremental de muitas fontes. O trade-off é sempre entre simplicidade das consultas, flexibilidade para mudanças e custo de armazenamento ou processamento.
