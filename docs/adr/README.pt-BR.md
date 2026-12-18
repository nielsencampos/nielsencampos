# Decisões

[English](README.md) · **Português (Brasil)** · [Español (Latinoamérica)](README.es-419.md)

Um ADR (registro de decisão de arquitetura) é uma nota curta sobre uma decisão: o contexto, as
opções, a escolhida e o que ela custa. O código mostra *o que* foi feito; estas páginas guardam o
*porquê*.

| | Decisão | Em uma frase |
|---|---|---|
| 1 | [O motor de PDF é o WeasyPrint](0001-pdf-engine.pt-BR.md) | HTML e CSS, o número de páginas conhecido antes de escrever, e texto livre que nunca vira marcação |
| 2 | [A versão é o momento do build](0002-version-by-timestamp.pt-BR.md) | `YYYYMMDD.HHMMSS.TZ`, porque quem lê pergunta quão recente é, não se quebra algo |
| 3 | [O schema do data.yml](0003-the-schema.pt-BR.md) | Pydantic, ids estáveis, tamanhos aninhados, traduções em arquivos próprios |
| 4 | [A geração é local](0004-generation-is-local.pt-BR.md) | Os dados reais nunca chegam ao git nem ao CI; o CI confere e publica o que foi commitado |
| 5 | [Os PDFs públicos são assets de release](0005-public-pdfs-are-release-assets.pt-BR.md) | Nenhum binário no git; o site e o README apontam para a release mais recente |
| 6 | [Onde fica a documentação do template](0006-where-the-template-docs-live.pt-BR.md) | Em `docs/` e no site, porque o README da raiz é gerado |
| 7 | [As explicações dos tópicos](0007-topic-explanations.pt-BR.md) | Arquivos públicos em `topics/`, copiados para o `content/` pelo build, porque são de conhecimento geral |

Uma decisão pode mudar. Aí a página antiga fica, diz qual a substituiu, e a nova ganha o próximo
número.
