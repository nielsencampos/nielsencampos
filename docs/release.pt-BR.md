# Como publicar uma versão

[English](release.md) · **Português (Brasil)** · [Español (Latinoamérica)](release.es-419.md)

Uma release é uma versão do currículo: uma tag do git com o nome do build
(`20261217.081100.BRT`, veja o [ADR 0002](adr/0002-version-by-timestamp.pt-BR.md)) e uma release do
GitHub com os PDFs públicos (`cv-<size>.<lang>.pdf`). O site e o README apontam para os PDFs da
release mais recente (`releases/latest/download/cv-<size>.<lang>.pdf`), então é a release que os
atualiza.

A `main` é protegida: o `content/` e os READMEs chegam nela por um pull request, como qualquer
outra mudança. Uma release só cria a tag do que a `main` já tem:

1. `cv build`, depois o commit do `content/` e dos READMEs numa branch, um pull request e o merge.
2. Na `main`, atualizada:

```
cv release --dry-run   # todas as checagens, e mostra o que rodaria: não muda nada
cv release             # o mesmo, e pergunta antes de criar a tag e publicar
```

Os dois leem o `data.yml` e o `cv.toml` daqui (`--data` e `--config` para trocar; os dados de
exemplo precisam de `--out`, o checkout de onde publicar). Os passos:

1. **git**: na branch padrão, com a árvore de trabalho limpa, igual à do `origin` (ele roda
   `git fetch`).
2. **versão**: a que está no `content/<língua principal>/short.json` commitado, ainda sem tag, nem
   aqui, nem no `origin`.
3. **o mesmo build**: o `data.yml` construído de novo no momento daquela versão, numa pasta
   temporária. Ele precisa dar o `content/` e os READMEs commitados byte a byte; se não der, o
   `data.yml` mudou depois desse build: construa de novo, abra um pull request, faça o merge e
   publique. Os PDFs dele são os anexos. Uma certificação cujo `valid_through` terminou depois
   do build da versão ainda apareceria como válida: um aviso dá o nome dela e diz para construir
   de novo antes de publicar.
4. **teste de vazamento**: o teste inteiro do `cv leak` sobre cada arquivo que o build gerou: os
   valores não públicos do `identity` (e-mail, telefone em qualquer formato, rua, CEP, data de
   nascimento), os `settings.forbidden_terms`, qualquer coisa com cara de e-mail, telefone ou CEP,
   e os metadados de imagens; incluindo o texto, os metadados, os links e as imagens embutidas dos
   PDFs. Qualquer achado para aqui, com o arquivo e o que foi achado (nunca o valor em si). Veja o
   [leak.md](leak.pt-BR.md).
5. **publicação**, depois de `Release <tag>, and delete <older>? [y/N]` (qualquer resposta que não
   seja `y`/`yes` para tudo; o `--dry-run` só mostra estes comandos):

   ```
   git tag -a <tag> -m <tag>
   git push --atomic origin refs/tags/<tag>
   gh release create <tag> <os 9 PDFs> --title <tag> --generate-notes --verify-tag --latest
   gh release delete <anterior> --cleanup-tag --yes   # cada release anterior, com a tag dela
   ```

Fica uma release só: os links apontam para a mais recente, e um PDF antigo é só um currículo
desatualizado. O `gh` precisa estar logado (`gh auth status`) com permissão para criar e apagar
releases. Se um comando falhar, os seguintes não rodam: corrija a causa e rode o que faltou à mão (a
tag pode já existir: `git tag -d <tag>` e `git push --delete origin <tag>` para recomeçar).

## A tabela de fusos horários

O `src/cv/tz_table.json` é gerado; nunca o edite. Após atualizar o `tzdata` ou o `babel`:

```
uv run python scripts/tz_table.py
```

Um teste falha enquanto a tabela commitada for diferente do que o script escreve.
