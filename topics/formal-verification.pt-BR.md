---
topic: Formal Verification
links:
  - {title: "Verificação formal (Wikipédia, em inglês)", url: "https://en.wikipedia.org/wiki/Formal_verification"}
  - {title: "As provas do seL4 (em inglês)", url: "https://sel4.systems/Verification/proofs.html"}
---
A verificação formal usa provas matemáticas para mostrar que um programa ou um projeto atende a uma especificação precisa. Um teste confere as entradas que alguém escolheu; uma prova cobre todas as entradas e estados que a especificação descreve. As principais abordagens são a verificação dedutiva, em que o programador escreve contratos e invariantes, conferidos por um solver ou por um assistente de provas, e o model checking, em que uma ferramenta explora os estados alcançáveis de um modelo. Entre os resultados conhecidos estão um núcleo de sistema operacional e compiladores otimizadores, com provas conferidas por máquina.

Em dados e backend, ela é mais útil onde um erro raro custa caro e é difícil de reproduzir: protocolos de consenso e replicação, controle de transações, parsers de bytes não confiáveis, criptografia e regras de acesso. Linguagens de especificação são usadas para conferir o desenho de sistemas distribuídos antes de o código existir. Uma prova vale tanto quanto a sua especificação: ela não diz nada sobre um requisito que ninguém escreveu e depende de premissas sobre o compilador, o sistema operacional e o hardware. Como provas também exigem bastante esforço, as equipes costumam provar um núcleo crítico pequeno e manter testes de integração, injeção de falhas e revisão ao redor dele.
