# Security Policy

**English** · [Português (Brasil)](SECURITY.pt-BR.md) · [Español (Latinoamérica)](SECURITY.es-419.md)

## Reporting a Vulnerability

If you discover a security vulnerability, please do not open a public issue.

Instead, report it privately through GitHub's
[private vulnerability reporting](https://github.com/nielsencampos/nielsencampos/security/advisories/new).

Please include:
- A clear description of the issue
- Steps to reproduce
- Potential impact
- Suggested fix, if available

## Supported Versions

At this time, only the latest version of the project is supported with security updates.

## Scope

The real data (`data.yml` and its translations) never leaves the owner's machine: the build writes
only the public fields (name, headline, tagline, pitch, work mode, photo, links and city, state and
country) into `content/`, the profile READMEs, the site and the public PDFs of each release. Any
other field of `identity` reaching one of them (an email, a phone number in any format, a street,
a postal code, a birth date), in text, metadata or a link, counts as a vulnerability, and so does
a way to make the build or the leak test let one through.

Out of scope: the template breaking for your resume is a bug, so open an issue for it. And the
content of Nielsen's resume is not a security matter: a weak bullet point is not a
vulnerability, however much it hurts.
