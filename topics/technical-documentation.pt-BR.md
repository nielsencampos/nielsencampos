---
topic: Technical Documentation
links:
  - {title: "Diátaxis", url: "https://diataxis.fr/"}
  - {title: "Docs as Code, Write the Docs", url: "https://www.writethedocs.org/guide/docs-as-code/"}
---
Documentação técnica é o material escrito que explica como um sistema funciona, como usá-lo e por que ele foi construído daquele jeito: READMEs, referências de API, tutoriais, runbooks, visões gerais de arquitetura e registros de decisão. Seu objetivo é transferir conhecimento sem exigir a presença do autor, o que reduz o tempo de onboarding, a carga de suporte e o risco de o conhecimento ficar só na cabeça de poucas pessoas.

Duas práticas bastante difundidas moldam a documentação moderna. O framework Diátaxis separa o conteúdo em quatro tipos com propósitos distintos, a saber tutoriais, guias práticos, referência e explicação, para que cada página atenda a uma única necessidade em vez de misturá-las. A prática docs as code mantém a documentação em formatos de texto simples, como Markdown, no mesmo repositório do software, revisada em pull requests, verificada por linters e publicada pelo CI. Os Architecture Decision Records registram o contexto e as consequências de escolhas importantes em arquivos curtos e datados. O principal trade-off é a manutenção: documentação que não é atualizada com o código passa a enganar, então pouca documentação, com dono claro, costuma valer mais que muita.
