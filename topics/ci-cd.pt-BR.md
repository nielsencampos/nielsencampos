---
topic: CI/CD
links:
  - {title: "CI/CD (Wikipédia, em inglês)", url: "https://en.wikipedia.org/wiki/CI/CD"}
  - {title: "Continuous Integration (Martin Fowler, em inglês)", url: "https://martinfowler.com/articles/continuousIntegration.html"}
---
CI/CD significa integração contínua e entrega ou implantação contínua, um conjunto de práticas que automatiza o caminho entre uma mudança no código e um sistema em execução. Integração contínua é integrar mudanças pequenas a uma branch compartilhada com frequência, com cada mudança compilada e testada automaticamente para que os defeitos apareçam em minutos. A entrega contínua mantém a branch principal sempre pronta para release por meio de um pipeline automatizado, e a implantação contínua vai além, publicando em produção, sem aprovação manual, toda mudança que passa pelo pipeline.

Um pipeline típico roda lint, checagem de tipos, testes unitários e de integração, varreduras de segurança, build de imagens ou pacotes e implantações em ambientes sucessivos, em plataformas como GitHub Actions, GitLab CI, Jenkins ou Azure Pipelines. Em dados, as mesmas ideias valem para modelos SQL e dbt, código de pipelines, migrações de schema e infraestrutura como código, muitas vezes com testes de qualidade de dados sobre amostras ou ambientes de homologação. O equilíbrio é entre velocidade e segurança: suítes de teste rápidas e confiáveis, artefatos imutáveis promovidos entre ambientes e rollback ou feature flags importam mais do que a ferramenta.
