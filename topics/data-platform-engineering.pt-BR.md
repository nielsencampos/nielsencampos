---
topic: Data Platform Engineering
links:
  - {title: "Plataforma de dados (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Data_platform"}
  - {title: "Engenharia de plataforma (Wikipedia, em inglês)", url: "https://en.wikipedia.org/wiki/Platform_engineering"}
---
Data platform engineering é a disciplina de construir e operar a infraestrutura compartilhada na qual uma organização ingere, armazena, processa, governa e disponibiliza dados. Em vez de cada time montar seus próprios pipelines e clusters, um time de plataforma oferece blocos comuns, como armazenamento e formatos de tabela, engines de processamento, orquestração, catálogo, controle de acesso, observabilidade e ferramentas de deploy, expostos como recursos self-service com padrões sensatos. O objetivo é permitir que engenheiros de dados, analistas e times de machine learning entreguem produtos de dados com rapidez e segurança, sem reinventar a base a cada vez.

O trabalho se apoia bastante em práticas de engenharia de software e de plataforma: infraestrutura como código, CI/CD para pipelines e schemas, testes automatizados, monitoramento de custos e objetivos de nível de serviço claros para atualização e disponibilidade dos dados. Um trade-off central é padronização versus flexibilidade, já que um caminho pavimentado com poucas ferramentas suportadas reduz a carga operacional e o risco de segurança, mas pode frustrar times com necessidades incomuns. Plataformas bem-sucedidas tratam os usuários internos como clientes, medem a adoção e mantêm a responsabilidade por cada dataset com os times de domínio que o produzem.
