---
topic: Azure
links:
  - {title: "Documentação do Azure", url: "https://learn.microsoft.com/en-us/azure/"}
---
O Microsoft Azure é a plataforma de nuvem pública da Microsoft, com serviços de computação, armazenamento, rede, bancos de dados, analytics e IA em regiões no mundo todo. Ele é fortemente integrado ao ecossistema Microsoft: a identidade fica a cargo do Microsoft Entra ID, o que o torna uma escolha comum para organizações que já usam Microsoft 365, Windows Server ou SQL Server, e os recursos são organizados em assinaturas e grupos de recursos gerenciados pelo Azure Resource Manager.

Em cargas de dados e backend, os serviços mais usados incluem Azure Blob Storage e Data Lake Storage Gen2, Azure SQL Database e Cosmos DB, Azure Functions e App Service, Azure Kubernetes Service, Event Hubs para streaming, Data Factory para orquestração e Azure Databricks para Spark. A infraestrutura costuma ser definida com Bicep, templates ARM ou Terraform. Quem trabalha com ele precisa entender o controle de acesso baseado em funções aplicado à hierarquia de recursos, as identidades gerenciadas que evitam guardar segredos no código e o impacto de camadas de serviço, capacidade reservada e tráfego entre regiões nos custos.
