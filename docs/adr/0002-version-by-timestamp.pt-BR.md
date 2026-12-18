# ADR 0002: a versão é o momento do build

[English](0002-version-by-timestamp.md) · **Português (Brasil)** · [Español (Latinoamérica)](0002-version-by-timestamp.es-419.md)

- Situação: aceita
- Data: 2026-12-17
- Fase: 5 (versões e releases)

## Contexto

Toda saída pública (o rodapé do PDF, o README, o JSON em `content/`, o rodapé do site e a release
do GitHub) mostra de qual build veio, com uma tag escrita num lugar só (`cv.version.tag()`). Um
currículo não tem API nem promessa de compatibilidade: ninguém atualiza de uma versão para a
próxima, e nada depende de "a mesma versão major". O que um leitor pergunta é "quão recente é
isto?".

## Decisão

A tag é `YYYYMMDD.HHMMSS.TZ`, o momento do build no fuso horário do `data.yml`
(`settings.timezone`, um nome IANA): `20261217.081100.BRT`.

- **Não é semver.** O semver responde "isto vai me quebrar?", uma pergunta que um currículo não
  levanta, e precisa de uma pessoa para decidir cada incremento. Um timestamp não precisa de
  decisão, ordena como texto na ordem dos builds e diz sozinho quando o currículo foi mexido pela
  última vez.
- **Hora local, não UTC.** A pessoa lê a tag no seu próprio dia: um build às 08:11 em São Paulo é
  `081100`, não `111100`. O sufixo evita a ambiguidade.
- **O sufixo** é escolhido no `cv.toml` (`tz_suffix`):
  - `abbr` (padrão): `BRT`, `CET`, `CEST`, curto e familiar;
  - `name`: o nome IANA com `/` como `-` (`America-Sao_Paulo`), nunca ambíguo;
  - `offset`: `-0300`, o deslocamento exato em relação ao UTC.
  A abreviação e o deslocamento são os que valem **no momento do build**, então o horário de verão
  é seguido (`CET` em janeiro, `CEST` em julho). Todas as formas são seguras numa tag do git e numa
  URL (só letras, dígitos, `.`, `_`, `-`, `+`).
- `cv build --date YYYY-MM-DD` gera como se fosse um dia escolhido: a tag é esse dia às `000000`.

### De onde vêm as abreviações

O plano pede uma tabela de (abreviação, nome IANA, deslocamento) gerada a partir do tzdata
oficial, nunca digitada à mão. O `scripts/tz_table.py` escreve o `src/cv/tz_table.json` a partir do
pacote `tzdata` (pelo `zoneinfo`, nunca pelo `/usr/share/zoneinfo` do sistema, para que toda
máquina escreva o mesmo arquivo): uma linha por estado (zona, abreviação, deslocamento, horário de
verão) encontrado de 2020 a 2040. O `tests/test_version.py` falha quando o arquivo commitado é
diferente do que o script escreve, então uma atualização do `tzdata` ou do `babel` no `uv.lock`
pede que a tabela seja gerada de novo.

Desde 2017, o tzdata escreve muitas abreviações como números: `-03` para `America/Sao_Paulo`,
porque os mantenedores dele removeram as abreviações que acharam inventadas em vez de usadas. O
plano quer `BRT`. Opções avaliadas:

1. **Manter os números do tzdata** (`20261217.081100.-03`): oficial, mas não é o que o plano pede,
   e `-03` parece um deslocamento quebrado.
2. **Uma lista escrita à mão** (`America/Sao_Paulo: BRT`): exatamente o que o plano proíbe, e ela
   envelhece.
3. **Os nomes curtos do CLDR** (os dados de localização do Unicode, usados pelo ICU, pelos
   navegadores e pelos celulares), pelo `babel`, uma biblioteca mantida que traz o CLDR. O CLDR dá
   um nome curto para uma metazone (`Brasilia`) só nos locales em que ele é de uso comum: `BRT` em
   `pt_BR`, nada em `en`.

Escolhida: **a 3, como alternativa ao tzdata.** Para cada estado da tabela:

- a abreviação do tzdata quando ela é feita de letras (`CET`, `EST`, `IST`, `UTC`): o tzdata
  continua sendo a fonte;
- senão, o nome curto do CLDR (de 2 a 5 letras maiúsculas) da metazone da zona, padrão ou de
  horário de verão conforme o estado, primeiro nas línguas oficiais do próprio país da zona
  (`pt_BR` para o Brasil, `es_AR` para a Argentina), depois em `en`. Ele só é aceito quando todas
  as zonas daquela metazone e daquele país têm o mesmo deslocamento e o mesmo horário de verão
  naquele momento, para que um nome nunca afirme um deslocamento que a zona não tem (o CLDR ainda
  põe `America/Punta_Arenas`, em `-03` o ano todo, na metazone de Santiago, em `-04/-03`, então
  nenhuma das duas ganha `CLT`);
- senão, fica o número do tzdata (`Etc/GMT+3` → `-03`).

`America/Sao_Paulo` dá `BRT`, `America/Argentina/Buenos_Aires` dá `ART`, `Australia/Lord_Howe`
dá `LHST`/`LHDT`. Na hora do build, a tabela só é consultada; quando o tzdata do sistema é mais
novo que a tabela e informa um estado que ela não tem, a abreviação do próprio tzdata é usada.

O `babel` é só uma dependência de desenvolvimento (o gerador); o `tzdata` é de execução, para os
sistemas sem um banco de dados de zoneinfo (Windows).

## Consequências

- Dois builds no mesmo segundo têm a mesma tag; o `cv release` recusa uma tag que já existe.
- Uma abreviação pode ser compartilhada por várias zonas (`IST` é Índia, Irlanda e Israel no
  tzdata): leitores que precisam de certeza usam `name` ou `offset` em vez dela.
- Mudar o `settings.timezone` ou o `tz_suffix` muda o jeito como as tags seguintes se leem, nunca a
  ordem dos momentos que elas representam; tags com sufixos diferentes ainda são ordenadas primeiro
  pela data.
