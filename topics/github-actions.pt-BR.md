---
topic: GitHub Actions
links:
  - {title: "Documentação do GitHub Actions", url: "https://docs.github.com/en/actions"}
---
O GitHub Actions é a plataforma de automação e CI/CD integrada ao GitHub. Os workflows são arquivos YAML guardados no repositório e executados em resposta a eventos como pushes, pull requests, releases, agendamentos ou disparos manuais. Cada workflow contém jobs que rodam em runners hospedados pelo GitHub ou auto-hospedados, e cada job é uma sequência de steps que executam comandos de shell ou actions reutilizáveis publicadas pelo GitHub, por fornecedores ou pela comunidade.

Os usos típicos incluem rodar testes e linters em cada pull request, gerar e publicar imagens de contêiner ou pacotes, implantar em ambientes de nuvem e agendar tarefas de manutenção ou de dados. Builds em matriz testam várias versões em paralelo, o cache acelera a instalação de dependências e workflows reutilizáveis compartilham pipelines entre repositórios. A segurança exige atenção: secrets e environments com regras de proteção controlam o acesso, o OpenID Connect permite obter credenciais de nuvem de curta duração em vez de guardar chaves permanentes, e fixar actions de terceiros pelo SHA do commit protege contra ataques à cadeia de suprimentos.
