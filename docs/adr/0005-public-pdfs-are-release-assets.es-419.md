# ADR 0005: los PDF públicos van adjuntos al release

[English](0005-public-pdfs-are-release-assets.md) · [Português (Brasil)](0005-public-pdfs-are-release-assets.pt-BR.md) · **Español (Latinoamérica)**

- Estado: aceptada
- Fecha: 2026-12-17
- Fase: 4 (el sitio) y 5 (releases)

## Contexto

El sitio y el README ofrecen el currículum en PDF, en cada tamaño e idioma: nueve archivos para
tres idiomas. Son públicos, pero se generan localmente
([ADR 0004](0004-generation-is-local.es-419.md)), y cada build los cambia (el tag de versión está
en el pie de página).

## Opciones

- **Ponerlos en un commit** (`content/` o `assets/`). Enlaces simples, pero nueve binarios
  reescritos en cada build: el historial crece con copias que nadie compara, y un PDF que alguna
  vez tuvo un error queda en el historial incluso después de corregido.
- **Generarlos en el CI** a partir de `content/`. Nada binario en git, pero el CI necesitaría la
  plantilla del PDF, las fuentes y Pango, y una segunda forma de generar el mismo archivo.
- **Adjuntarlos a un release de GitHub.** Cada versión recibe sus PDF como adjuntos, y GitHub sirve
  los más nuevos en una dirección fija.

## Decisión

Adjuntos del release. `cv build` los escribe en `build/release/cv-<size>.<lang>.pdf` (ignorado por
Git), y `cv release` crea el tag y el release con ellos. El sitio y el README enlazan
`https://github.com/<owner>/<repository>/releases/latest/download/cv-<size>.<lang>.pdf`, con el
dueño y el repositorio leídos de `GITHUB_REPOSITORY` o del remoto `origin`, nunca escritos en el
código.

## Consecuencias

- Ningún binario en git, y un PDF se puede retirar borrando su release.
- Cada versión conserva sus propios PDF junto a su tag.
- Hasta el primer release, los enlaces de los PDF dan 404, y es un release lo que los actualiza.
- Los enlaces siguen al repositorio: una copia hecha a partir de la plantilla apunta a sus propios
  releases sin ningún cambio.
