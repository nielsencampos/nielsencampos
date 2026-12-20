# O teste de vazamento

[English](leak.md) · **Português (Brasil)** · [Español (Latinoamérica)](leak.es-419.md)

O `cv leak` confere que nada privado está no que o repositório torna público. Ele roda como hook do
pre-commit, como passo do CI e dentro do `cv release` (veja o
[release.pt-BR.md](release.pt-BR.md)). O código fica em `src/cv/leak.py`.

```bash
uv run cv leak                                    # todo arquivo commitado e build/release/*.pdf
uv run cv leak README.md content/en/short.json    # só estes arquivos
uv run cv leak --tree --root /tmp/cv --data example_data.yml   # uma pasta de build, não um repositório
```

## O que ele lê

- Todo arquivo do índice (`git ls-files`): num hook do pre-commit, o commit que está para ser
  feito.
- Os PDFs públicos em `build/release/`, quando eles são gerados: o texto, os metadados e os
  destinos dos links (um `mailto:` não aparece no texto).
- Nas imagens, os metadados que nenhum visualizador mostra (EXIF com GPS, XMP, blocos de texto,
  manifestos C2PA). Um PNG commitado só passa com os blocos que desenham a imagem (`IHDR`, `PLTE`,
  `IDAT`, `IEND`, `tRNS`, `gAMA`, `cHRM`, `sRGB`, `sBIT`, `bKGD`, `pHYs`: números, sem espaço para
  um nome ou uma data); um JPEG, inclusive um que um PDF público embute, só sem `APP1` a `APP15`,
  `COM` ou um `APP0` que não seja JFIF. GIF, WebP, TIFF, HEIC, AVIF e JPEG XL são um achado:
  converta para PNG. Os outros arquivos binários (fontes) são pulados.

Um achado cita o arquivo, a linha e o tipo de valor, nunca o valor: num genérico, aparecem só os
três primeiros caracteres.

## As regras

| Regras | Onde | O quê |
|---|---|---|
| pessoais | onde o `data.yml` existe (o computador do dono) | os valores da `identity` que não são públicos: `email`; `phone`, pelos sete últimos dígitos com quaisquer separadores, para que todo formato bata; `address.street`; `address.postal_code`, com ou sem separadores; `birth_date` como `YYYY-MM-DD`, com o dia ou o mês primeiro, com `-`, `/` ou `.`. E cada um dos `settings.forbidden_terms`, como palavra inteira, citado só pela sua posição. Na rua e nos termos proibidos, uma quebra de linha entre duas palavras vale como um espaço, mesmo quando a linha seguinte começa com `>`, `#` ou `//` |
| genéricas | em todo lugar, inclusive no CI | qualquer coisa com cara de e-mail; um telefone internacional (`+` e de 10 a 15 dígitos); um telefone com o DDD entre parênteses; `98765-4321`, que também é o formato de um ZIP+4 dos Estados Unidos; um CEP brasileiro (`06000-000`, `06.000-000`) |

Um CEP americano só com cinco dígitos não é uma regra genérica: números demais têm esse formato. A
regra pessoal encontra o do dono. Um intervalo de anos (`2016-2023`) não é um telefone.

## O que é permitido

Achados pessoais nunca são permitidos. Os genéricos são permitidos só para estes valores, e só nos
arquivos citados:

| Valor | Arquivos | Motivo |
|---|---|---|
| `…@example.com`, `.net`, `.org`, `….example`, `….test`, `….invalid` | dados de exemplo, `tests/`, `src/`, `docs/`, `scripts/` | domínios reservados para exemplos (RFC 2606) |
| `noreply@anthropic.com`, `…@users.noreply.github.com` | qualquer um | endereços que não recebem resposta, dos trailers de commit |
| `git@github.com`, `git@gitlab.com`, `git@bitbucket.org` | qualquer um | o usuário dos remotes SSH |
| `+1 555 555-0100` a `-0199` | dados de exemplo, `tests/`, `src/`, `docs/`, `scripts/` | números dos Estados Unidos reservados para a ficção |
| `+44 20 7946 0000` a `0999` | os mesmos | números de Londres reservados para a dramaturgia |
| `+55 11 98765-4321`, `3333-4444` | os mesmos | os exemplos dos formatos de telefone do Brasil |
| `06000-000`, `62701-1234` | os mesmos | os exemplos dos formatos de CEP |

A saída pública de um currículo real (`content/`, os READMEs) não permite nenhum deles. Um teste que
precisa de um valor com cara de real monta esse valor na hora, como faz o `tests/test_leak.py`, para
que o próprio arquivo fique limpo; aumente esta lista só para um valor que não possa ser de
ninguém.
