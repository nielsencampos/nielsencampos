---
topic: Pydantic
links:
  - {title: "Documentação do Pydantic", url: "https://pydantic.dev/docs/validation/latest/get-started/"}
---
Pydantic é uma biblioteca open source em Python para validação e parsing de dados guiados por type hints. Um modelo é declarado como uma classe cujos campos anotados descrevem o formato esperado dos dados; o Pydantic então valida os valores recebidos, converte tipos compatíveis, reporta erros estruturados e serializa os modelos de volta para dicionários ou JSON. Desde a versão 2, o núcleo de validação é escrito em Rust, o que o torna bem mais rápido que a implementação original em Python puro.

Em trabalhos de backend e de dados, o Pydantic define os schemas de requisição e resposta no FastAPI, valida configurações por meio do seu pacote de settings, confere registros nas fronteiras de pipelines e dá saída estruturada a código que consome respostas de LLMs. Os modelos também podem gerar JSON Schema, o que permite que outras ferramentas e linguagens compartilhem o mesmo contrato. É importante entender a diferença entre o modo lax, que converte valores como a string "1" em inteiro, e o modo strict, que os rejeita, e tratar a validação como algo que pertence às fronteiras do sistema, não a cada chamada interna.
