# ADR 0006: onde fica a documentação do template

[English](0006-where-the-template-docs-live.md) · **Português (Brasil)** · [Español (Latinoamérica)](0006-where-the-template-docs-live.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 8 (documentação e template)

## Contexto

Este repositório é duas coisas: o currículo do dono e um template para o de qualquer outra pessoa.
O README na raiz dele é o perfil do dono no GitHub, escrito pelo `cv build` a partir do `data.yml`
em três línguas; qualquer edição à mão some no próximo build. O guia de como usar o template, e o
resto da documentação, precisam de outra casa, uma que um visitante do perfil ainda consiga
encontrar.

## Opções

- **Uma seção escrita à mão no README**, mantida pelo gerador. Mistura um manual com um currículo
  na página do perfil, e o gerador teria de carregar um texto que não é dele.
- **Um `TEMPLATE.md` na raiz**, em três línguas. Fácil de achar na lista de arquivos, mas são mais
  três arquivos na raiz de um repositório de perfil, longe do resto da documentação.
- **`docs/template.md`**, em três línguas, ao lado das outras páginas, o mesmo nome que os outros
  repositórios de template do dono usam; mostrado no site como uma página própria; com link a
  partir de uma linha que o gerador escreve em todo README.

## Decisão

O `docs/template.md` e as traduções dele. O `site/prepare.mjs` o transforma na página `template/`
do site, na língua de cada página (os links para outros arquivos vão para o GitHub). O `cv build`
termina todo README de perfil com uma linha traduzida, "Este currículo é feito como código. Faça o
seu a partir deste repositório.", com link para esse documento no GitHub na língua do README
(`src/cv/readme.py`). O índice da documentação é o `docs/README.md`.

## Consequências

- O perfil continua sendo um currículo, com uma linha discreta no fim.
- O guia é escrito uma vez por língua e mostrado em dois lugares, sem cópia para envelhecer.
- Assim como o resto, o `docs/` tem três línguas; o `scripts/check_docs.py` exige as traduções.
