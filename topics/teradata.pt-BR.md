---
topic: Teradata
links:
  - {title: "Documentação da Teradata", url: "https://docs.teradata.com/"}
  - {title: "Visão geral da plataforma Teradata", url: "https://www.teradata.com/Platform"}
---
A Teradata é uma plataforma de banco de dados relacional e analytics projetada, desde a origem, para processamento massivamente paralelo (MPP) de data warehouses muito grandes. Sua arquitetura shared-nothing distribui as linhas de cada tabela entre muitas unidades de trabalho paralelas, chamadas AMPs, aplicando hash ao primary index, de modo que varreduras, joins e agregações rodam em paralelo em todas as unidades. Por décadas, ela foi uma escolha comum de data warehouse corporativo em bancos, telecomunicações, varejo e companhias aéreas, onde muitos usuários simultâneos executam SQL complexo sobre dados históricos integrados, com gerenciamento de carga de trabalho para equilibrar consultas concorrentes.

Hoje a Teradata roda on-premises e como ofertas gerenciadas em nuvem nos principais hyperscalers, e em julho de 2026 a empresa tornou sua Autonomous Knowledge Platform disponível para uso geral em implantações em nuvem e on-premises, posicionando o banco de dados como uma base governada para cargas de trabalho de IA. Na prática, o desempenho depende de escolher primary indexes que distribuam os dados de forma uniforme e mantenham os joins locais, coletar estatísticas para que o otimizador escolha bons planos e evitar o skew, que deixa poucos AMPs com a maior parte do trabalho. Muitos projetos de modernização envolvem migrar SQL da Teradata, scripts BTEQ e utilitários de carga para lakehouses em nuvem.
