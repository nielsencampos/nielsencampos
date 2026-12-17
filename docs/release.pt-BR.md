# Publicando uma release

[English](release.md) · **Português (Brasil)** · [Español (Latinoamérica)](release.es-419.md)

Uma release é uma versão do currículo: uma tag do git com o nome do build
(`20261217.081100.BRT`, veja o [ADR 0002](adr/0002-version-by-timestamp.pt-BR.md)) e uma release
do GitHub com os PDFs públicos (`cv-<size>.<lang>.pdf`). O site e o README apontam para os PDFs da
release mais recente (`releases/latest/download/cv-<size>.<lang>.pdf`), então é uma release que os
atualiza.

```
cv release --dry-run   # gera, confere e mostra o que rodaria: não muda nada
cv release             # o mesmo, e depois pergunta antes de criar a tag e publicar
```

Os dois leem o `data.yml` e o `cv.toml` daqui (`--data` e `--config` para trocar; os dados de
exemplo precisam de `--out`, uma pasta onde gerar). Passos:

1. **git**: a árvore de trabalho está limpa e a tag deste build ainda não existe.
2. **build**: o build público completo (`content/`, os READMEs, `build/release/*.pdf`), com a tag
   de versão deste momento no rodapé do PDF, no README e no JSON. O `--dry-run` gera numa pasta
   temporária, apagada depois.
3. **teste de vazamento**: os valores não públicos da `identity` (e-mail, telefone em qualquer
   formato, rua, CEP, data de nascimento) e os `settings.forbidden_terms` contra cada um desses
   arquivos, incluindo o texto, os metadados e os links dos PDFs. Qualquer achado para aqui, com o
   arquivo e o que foi encontrado (nunca o próprio valor). O `cv leak` roda o mesmo teste, e mais,
   em todo commit: veja o [leak.pt-BR.md](leak.pt-BR.md).
4. **publicação**, após `Release <tag>? [y/N]` (qualquer coisa que não seja `y`/`yes` para;
   o `--dry-run` só mostra estes comandos):

   ```
   git add -- content README.md README.pt-BR.md README.es-419.md   # só se o build os mudou
   git commit -m "release: <tag>"
   git tag -a <tag> -m <tag>
   git push origin HEAD refs/tags/<tag>
   gh release create <tag> build/release/cv-*.pdf --title <tag> --generate-notes --verify-tag
   ```

O `gh` precisa estar com login feito (`gh auth status`) e com permissão para criar releases. Se um
comando falhar, os seguintes não rodam: corrija a causa e rode à mão o que faltou (a tag pode já
existir localmente: `git tag -d <tag>` para recomeçar).

## A tabela de fusos horários

O `src/cv/tz_table.json` é gerado; nunca o edite. Após atualizar o `tzdata` ou o `babel`:

```
uv run python scripts/tz_table.py
```

Um teste falha enquanto a tabela commitada for diferente do que o script escreve.
