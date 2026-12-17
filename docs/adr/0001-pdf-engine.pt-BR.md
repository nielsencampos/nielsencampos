# ADR 0001: o motor de PDF é o WeasyPrint

[English](0001-pdf-engine.md) · **Português (Brasil)** · [Español (Latinoamérica)](0001-pdf-engine.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 3 (o PDF)

## Contexto

O PDF é a única saída que leva campos privados (escolhidos com `--show`), então ele é gerado
localmente, a partir da seleção da Fase 2 (`select()` → `Resume`). Ele precisa ser:

- amigável para ATS: uma coluna para o corpo, títulos de seção padrão, texto real e selecionável
  na ordem de leitura, links clicáveis;
- com o mesmo visual do resto do projeto (azuis e cinzas claros, Inter);
- fiel ao limite de páginas: o `short` cabe em 1 página A4, o `medium` em 2, o `extended` não tem
  limite, e o build nunca diminui fontes nem margens para caber, então ele precisa saber quantas
  páginas gerou;
- em três línguas, com todo texto vindo do `data.yml` e das traduções dele, que são textos livres
  escritos por uma pessoa (aspas, `#`, `*`, `$`, `@`, `_` incluídos).

Dois motores foram avaliados. Um protótipo (`build_preview.py`, Jinja2 + WeasyPrint + Inter) já
tinha gerado a versão `medium` em 2 páginas A4.

## Opções

### WeasyPrint (HTML + CSS → PDF, Python)

- Uma biblioteca Python: chamada no mesmo processo, testada com pytest, sem outra ferramenta para
  instalar do lado do Python. Precisa do Pango (e do HarfBuzz e do fontconfig) do sistema: já vem
  em todo desktop Linux comum e nos runners Ubuntu do GitHub, e é um `brew install pango` no macOS.
- HTML e CSS: o mesmo conhecimento do site (Fase 4), e o Jinja2 escapa todo texto por padrão, então
  um texto livre nunca vira marcação.
- O `HTML(...).render()` devolve as páginas antes de escrever: o limite de páginas é conferido no
  layout real, sem segunda passada.
- CSS Paged Media cobre o que o protótipo precisava: margens de `@page`, um rodapé com
  `counter(page)/counter(pages)`, controle de `break-inside`/`break-after`, grades de duas colunas.
- Texto real, subconjuntos da fonte embutidos, `<a href>` clicáveis, metadados do PDF (título,
  autor, datas) a partir de `<title>` e `<meta>`.
- Mais lento que o Typst (cerca de um segundo por documento), e o motor de layout é menos maduro
  que o de um navegador nos casos extremos; nenhum deles importa para um currículo.

### Typst (marcação → PDF, Rust, também como o pacote Python `typst`)

- Rápido, um binário só (ou um wheel com o compilador dentro), tipografia excelente, sem
  bibliotecas do sistema.
- Uma linguagem própria de marcação e de script: uma segunda linguagem de template ao lado do HTML
  do site.
- O texto livre precisa ser escapado para a marcação do Typst (`#`, `*`, `_`, `$`, `@`, `<`, a
  crase, `\`) ou passado como dado e lido com `json()`; um caso esquecido quebra o layout ou roda
  código. O Jinja2 não tem escape para Typst pronto.
- Só se sabe o número de páginas pelo PDF (ou pelo `query`), depois do fato.
- Nada gerado ainda: o protótipo teria de ser refeito.

## Decisão

WeasyPrint, renderizado a partir de um template Jinja2 com autoescape ligado.

O que o protótipo ensinou fica no template e no CSS:

- quebras de página são permitidas **no meio** de uma experiência; elas são evitadas só no meio de
  um bullet e entre a linha de título de uma entrada e o primeiro bullet dela (e logo após um
  título de seção). Manter uma experiência inteira junta deixa um buraco no fim da página.
  *Emenda:* o dono preferiu menos divisões, então uma entrada agora só se divide com pelo menos
  3 bullets de cada lado (inteira quando tem menos de 6), veja o `docs/pdf.pt-BR.md`;
- habilidades em duas colunas (cada linha é um `Group: a, b, c` completo, então a ordem de leitura
  continua certa para os parsers);
- um rodapé com a tag de versão e `page/pages`.

## Consequências

- O Pango precisa estar na máquina que gera (documentado no README; o CI o instala na Fase 6).
- A Inter vem incluída em `assets/fonts/` (Regular, Italic, Medium, SemiBold, Bold da Inter 4.1,
  com o `OFL.txt`), então o PDF fica igual em toda máquina; o CSS recorre a uma `Inter` instalada
  e depois a uma sem serifa.
- As margens (15 mm em cima, 16 mm nos lados, 14 mm embaixo) e os tamanhos de fonte são constantes
  da folha de estilo. Quando um tamanho passa do seu limite, o build para e cita o tamanho, a
  língua e o número de páginas; a correção é no conteúdo (menos palavras, bullets movidos para o
  `extended`).
- A data de criação do PDF é a data do build (de `<meta name="dcterms.created">`), então
  dois builds dos mesmos dados no mesmo dia dão o mesmo texto e os mesmos metadados.
