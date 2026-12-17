---
topic: Go
links:
  - {title: "Documentação do Go", url: "https://go.dev/doc/"}
---
Go é uma linguagem de programação open source, compilada e de tipagem estática, criada no Google e lançada em 2009. Ela prioriza uma linguagem pequena e deliberadamente simples, compilação rápida, coleta de lixo e uma biblioteca padrão sólida, e gera programas como binários estáticos únicos, fáceis de distribuir em contêineres. Boa parte do ecossistema cloud native, incluindo Docker, Kubernetes e Terraform, é escrita em Go.

Sua característica mais marcante é a concorrência embutida na linguagem: goroutines são threads leves gerenciadas pelo runtime, e channels passam valores entre elas, o que combina com servidores de rede, proxies, CLIs e serviços de ingestão de dados que lidam com muitas conexões simultâneas. As interfaces são satisfeitas implicitamente, e os erros são valores de retorno comuns, verificados explicitamente em vez de exceções. Em trabalhos de backend e de dados, Go costuma mover APIs de alto throughput, consumidores de streaming e ferramentas de infraestrutura, ao lado de código analítico em Python. O trade-off é a expressividade: os generics só chegaram na versão 1.18 e continuam modestos, então Go troca abstração por legibilidade, desempenho previsível e facilidade de onboarding.
