# Política de Segurança

[English](SECURITY.md) · **Português (Brasil)** · [Español (Latinoamérica)](SECURITY.es-419.md)

## Como relatar uma vulnerabilidade

Se você encontrar uma vulnerabilidade de segurança, por favor não abra uma issue pública.

Em vez disso, relate de forma privada pelo
[relato privado de vulnerabilidades](https://github.com/nielsencampos/nielsencampos/security/advisories/new) do GitHub.

Inclua, por favor:
- Uma descrição clara do problema
- Os passos para reproduzir
- O impacto possível
- Uma sugestão de correção, se tiver

## Versões com suporte

No momento, só a versão mais recente do projeto recebe correções de segurança.

## Escopo

Os dados reais (o `data.yml` e as traduções dele) nunca saem da máquina do dono: o build grava
só os campos públicos (nome, headline, tagline, pitch, modo de trabalho, foto, links e cidade,
estado e país) no `content/`, nos READMEs do perfil, no site e nos PDFs públicos de cada
release. Qualquer outro campo do `identity` que chegue a um deles (um e-mail, um telefone em
qualquer formato, uma rua, um CEP, uma data de nascimento), no texto, nos metadados ou num link,
conta como vulnerabilidade, assim como um jeito de fazer o build ou o teste de vazamento deixar
um deles passar.

Fora do escopo: o template quebrando no seu currículo é bug, então abra uma issue para isso. E o
conteúdo do currículo do Nielsen não é assunto de segurança: um bullet fraco não é
vulnerabilidade, por mais que doa.
