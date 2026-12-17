---
topic: Data Architecture
links:
  - {title: "Arquitetura de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_architecture"}
  - {title: "DAMA-DMBOK", url: "https://www.dama.org/cpages/body-of-knowledge"}
---
Arquitetura de dados é o conjunto de modelos, políticas, padrões e decisões estruturais que define como os dados são coletados, armazenados, integrados, movimentados e consumidos em uma organização. Ela descreve o estado-alvo do ecossistema de dados e como sistemas como bancos operacionais, streams de eventos, data lakes, data warehouses e lakehouses se conectam, além dos fluxos entre eles. Uma boa arquitetura de dados alinha as escolhas técnicas às necessidades do negócio, para que os dados sejam consistentes, localizáveis, seguros e úteis tanto para fins operacionais quanto analíticos.

Na prática, arquitetos escolhem e combinam padrões como o data warehouse corporativo centralizado, o data lake e o lakehouse, a integração orientada a eventos e abordagens descentralizadas como o data mesh, que atribui a responsabilidade pelos produtos de dados aos domínios de negócio. Decisões importantes incluem integração em batch ou streaming, onde as transformações acontecem, qual sistema é a fonte da verdade para cada entidade e como metadados, linhagem e controle de acesso são gerenciados. Cada escolha equilibra latência, custo, consistência, autonomia dos times e complexidade operacional, por isso a arquitetura é documentada e revisada conforme os requisitos e a escala mudam.
