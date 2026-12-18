"""The words the build writes itself, per language: month names, section titles, small labels.

Everything a person writes lives in data.yml and its translations; this table only holds what
the generator adds around it. A language in cv.toml without an entry here stops the build.
"""

from __future__ import annotations

from dataclasses import dataclass

from cv.errors import BuildError


@dataclass(frozen=True)
class Labels:
    # The name of the language in itself, for the links between the READMEs.
    self_name: str
    months: tuple[str, ...]
    present: str
    experience: str
    projects: str
    education: str
    certifications: str
    # short and medium: education, certifications and languages in one section.
    background: str
    # short and medium: the link to the complete resume on the site.
    full_version: str
    # short and medium: the older roles, in one line with no dates.
    earlier: str
    skills: str
    languages: str
    interests: str
    content: str
    topics: str
    client: str
    stack: str
    valid_through: str
    expired: str
    read_in: str
    version: str  # the README's last line: "Version 20261217.081100.BRT"
    # The README's links to the public PDFs: "Download PDF: Short · Medium · Extended".
    download: str
    size_names: tuple[str, str, str]  # in the order of cv.schema.SIZES
    # The README's line about the template: "{url}" is replaced by docs/template.md on GitHub.
    template: str
    # The PDF's closing line: "{repo}" and "{site}" become links to the repository and its site.
    made_as_code: str
    # The PDF: the summary title, the document title, and the --show fields.
    summary: str
    resume: str
    age: str  # "{years}" is replaced by the age
    nationality: str
    grade: str
    # Education: "{name}" is replaced by the campus, in the word order of the language.
    campus: str


LABELS: dict[str, Labels] = {
    "en": Labels(
        self_name="English",
        months=tuple(
            ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        ),
        present="Present",
        experience="Experience",
        projects="Projects",
        education="Education",
        certifications="Certifications",
        background="Education, certifications & languages",
        full_version="Full version",
        earlier="Earlier roles",
        skills="Skills",
        languages="Languages",
        interests="Interests",
        content="Content",
        topics="Topics",
        client="Client",
        stack="Stack",
        valid_through="valid through",
        expired="expired",
        read_in="Read in",
        version="Version",
        download="Download PDF",
        size_names=("Short", "Medium", "Extended"),
        template="This resume is built as code. [Make yours from this repository]({url}).",
        made_as_code=("Generated as code by {repo} · Learn more at {site}"),
        summary="Summary",
        resume="Resume",
        age="{years} years old",
        nationality="Nationality",
        grade="Grade",
        campus="{name} campus",
    ),
    "pt-BR": Labels(
        self_name="Português (Brasil)",
        months=tuple(
            ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
        ),
        present="atual",
        experience="Experiência",
        projects="Projetos",
        education="Formação",
        certifications="Certificações",
        background="Formação, certificações e idiomas",
        full_version="Versão completa",
        earlier="Cargos anteriores",
        skills="Habilidades",
        languages="Idiomas",
        interests="Interesses",
        content="Conteúdo",
        topics="Tópicos",
        client="Cliente",
        stack="Stack",
        valid_through="válida até",
        expired="expirada",
        read_in="Leia em",
        version="Versão",
        download="Baixar PDF",
        size_names=("Curto", "Médio", "Completo"),
        template=(
            "Este currículo é feito como código. [Faça o seu a partir deste repositório]({url})."
        ),
        made_as_code=("Gerado como código por {repo} · Saiba mais em {site}"),
        summary="Resumo",
        resume="Currículo",
        age="{years} anos",
        nationality="Nacionalidade",
        grade="Nota",
        campus="campus {name}",
    ),
    "es-419": Labels(
        self_name="Español (Latinoamérica)",
        months=tuple(
            ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
        ),
        present="actualidad",
        experience="Experiencia",
        projects="Proyectos",
        education="Educación",
        certifications="Certificaciones",
        background="Formación, certificaciones e idiomas",
        full_version="Versión completa",
        earlier="Cargos anteriores",
        skills="Habilidades",
        languages="Idiomas",
        interests="Intereses",
        content="Contenido",
        topics="Temas",
        client="Cliente",
        stack="Stack",
        valid_through="válida hasta",
        expired="vencida",
        read_in="Leer en",
        version="Versión",
        download="Descargar PDF",
        size_names=("Corto", "Medio", "Completo"),
        template=(
            "Este currículum está hecho como código. "
            "[Haz el tuyo a partir de este repositorio]({url})."
        ),
        made_as_code=("Generado como código por {repo} · Conoce más en {site}"),
        summary="Resumen",
        resume="Currículum",
        age="{years} años",
        nationality="Nacionalidad",
        grade="Calificación",
        campus="campus {name}",
    ),
}


def labels(lang: str) -> Labels:
    try:
        return LABELS[lang]
    except KeyError:
        raise BuildError(f"no labels for language {lang!r}: add them to cv/labels.py") from None
