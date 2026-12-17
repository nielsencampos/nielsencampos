---
topic: Microsoft Fabric
links:
  - {title: "O que é o Microsoft Fabric?", url: "https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview"}
---
O Microsoft Fabric é uma plataforma de analytics oferecida como software como serviço, disponível de forma geral desde novembro de 2023, que reúne integração, engenharia de dados, data warehouse, ciência de dados, analytics em tempo real e business intelligence em um só ambiente, com capacidade, segurança e governança compartilhadas. Suas cargas de trabalho incluem Data Factory, Data Engineering com Apache Spark, Data Warehouse, Data Science, Real-Time Intelligence, bancos de dados e Power BI, todas operando sobre os mesmos dados em vez de serviços separados que precisam ser integrados.

No centro está o OneLake, um data lake lógico único por tenant, construído sobre o Azure Data Lake Storage Gen2, em que as tabelas ficam no formato aberto Delta Lake para que Spark, SQL e Power BI leiam a mesma cópia. Os atalhos (shortcuts) expõem dados do ADLS, Amazon S3 ou Google Cloud Storage sem copiar os dados, e o espelhamento (mirroring) replica bancos operacionais para o OneLake. Vale entender o modelo de preço baseado em capacidade, em que todas as cargas consomem um pool compartilhado de unidades de computação, e o modelo de workspaces que controla acesso e ciclo de vida.
