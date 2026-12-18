---
topic: Terraform
links:
  - {title: "Documentação do Terraform", url: "https://developer.hashicorp.com/terraform/docs"}
  - {title: "OpenTofu", url: "https://opentofu.org/"}
---
O Terraform é uma ferramenta de infraestrutura como código criada pela HashiCorp, que passou a fazer parte da IBM após uma aquisição concluída em fevereiro de 2025. A infraestrutura é descrita de forma declarativa em arquivos HCL, os providers traduzem esses recursos em chamadas de API para AWS, Azure, Google Cloud, Snowflake, Kubernetes e centenas de outras plataformas, e o fluxo de plan e apply mostra exatamente o que vai mudar antes de qualquer alteração.

O Terraform mantém um arquivo de estado que relaciona os recursos declarados aos recursos reais; em times, ele fica em um backend remoto com locking, e as mudanças passam por pull requests com o plan revisado no CI. Módulos reutilizáveis padronizam estruturas como redes, buckets ou data warehouses entre ambientes. Drift, ajustes manuais no estado e segredos guardados no estado são os problemas mais comuns.

Em agosto de 2023, a HashiCorp trocou a licença do Terraform, da MPL 2.0, que é open source, para a Business Source License, que restringe o uso comercial concorrente. Em resposta, a comunidade criou o OpenTofu, um fork open source mantido sob a Linux Foundation e amplamente compatível com configurações e providers do Terraform. Na escolha entre os dois, os times pesam os termos de licença, o suporte comercial e os recursos que cada projeto adicionou de forma independente desde a separação.
