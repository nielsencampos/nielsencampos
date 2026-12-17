---
topic: FastAPI
links:
  - {title: "Documentação do FastAPI", url: "https://fastapi.tiangolo.com/pt/"}
---
FastAPI é um framework web open source em Python para construir APIs HTTP, apoiado no Starlette para a camada web e no Pydantic para validação e serialização de dados. Os endpoints são funções Python comuns cujos parâmetros têm type hints; a partir dessas anotações, o framework interpreta e valida as requisições, converte as respostas e gera uma descrição OpenAPI com páginas de documentação interativa, sem um arquivo de schema separado para manter sincronizado.

Em trabalhos de backend e de dados, o FastAPI é uma escolha comum para servir modelos de machine learning, expor produtos de dados como endpoints REST e construir microsserviços internos. Ele aceita handlers síncronos e assíncronos, roda em servidores ASGI como o Uvicorn e oferece um sistema de injeção de dependências que tira da lógica dos endpoints preocupações como autenticação, sessões de banco de dados e configuração. Um trade-off importante é a concorrência: chamadas bloqueantes em um handler assíncrono travam o event loop, então código bloqueante deve ficar em funções comuns, que o framework executa em um pool de threads, ou usar bibliotecas nativamente assíncronas.
