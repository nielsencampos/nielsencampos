---
topic: Docker
links:
  - {title: "Visão geral do Docker", url: "https://docs.docker.com/get-started/docker-overview/"}
---
O Docker é uma plataforma para construir, distribuir e executar aplicações em contêineres: processos isolados que empacotam o código com o runtime, as bibliotecas e a configuração. Um Dockerfile descreve como construir uma imagem camada por camada, as imagens ficam em registries como o Docker Hub ou o registry de um provedor de nuvem, e a mesma imagem roda de forma idêntica em um notebook, em um runner de CI ou em um cluster de produção, o que elimina boa parte das diferenças de ambiente entre as etapas.

Em trabalhos de dados e backend, o Docker é usado para empacotar APIs, jobs em lote e tarefas de pipeline, para subir dependências locais como PostgreSQL ou Kafka com o Docker Compose e para gerar os artefatos que orquestradores como o Kubernetes ou serviços gerenciados de contêineres implantam. As imagens seguem os padrões da Open Container Initiative, então não ficam presas ao runtime do próprio Docker. Boas práticas incluem imagens-base pequenas, builds multi-stage, versões fixadas, execução com usuário não root e segredos fora das camadas, já que tudo o que é gravado em uma camada permanece no histórico da imagem.
