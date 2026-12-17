---
topic: Unity Catalog
links:
  - {title: "O que é o Unity Catalog? (Databricks)", url: "https://docs.databricks.com/aws/en/data-governance/unity-catalog/"}
  - {title: "Projeto de código aberto Unity Catalog", url: "https://www.unitycatalog.io/"}
---
O Unity Catalog é uma camada unificada de governança para ativos de dados e IA, criada pela Databricks. Ele organiza tabelas, views, volumes para arquivos não estruturados, funções e modelos de machine learning em um namespace de três níveis (catálogo, esquema, objeto) e aplica controle de acesso, auditoria, linhagem e descoberta a todos eles a partir de um só lugar, em todos os workspaces ligados ao mesmo metastore. Ele substituiu o Hive metastore por workspace e as ACLs de tabela usados nas implantações mais antigas da Databricks.

Na prática, as equipes de plataforma usam o Unity Catalog para conceder privilégios a grupos com SQL padrão, definir filtros de linha e máscaras de coluna para dados sensíveis, gerenciar external locations e credenciais de armazenamento e rastrear a linhagem no nível de coluna da origem até o dashboard. Em junho de 2024, a Databricks abriu o código do Unity Catalog sob a licença Apache 2.0 e o doou à LF AI & Data Foundation; o servidor de código aberto implementa sua própria API e a API REST de catálogo do Apache Iceberg, permitindo que outros motores leiam as mesmas tabelas governadas. A versão gerenciada na Databricks ainda oferece recursos que o projeto aberto não tem.
