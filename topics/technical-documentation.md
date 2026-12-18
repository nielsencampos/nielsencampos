---
topic: Technical Documentation
logo: logos/book-open.svg
links:
  - {title: "Diátaxis", url: "https://diataxis.fr/"}
  - {title: "Docs as Code, Write the Docs", url: "https://www.writethedocs.org/guide/docs-as-code/"}
---
Technical documentation is the written material that explains how a system works, how to use it and why it was built the way it was: READMEs, API references, tutorials, runbooks, architecture overviews and decision records. Its purpose is to transfer knowledge without requiring the author to be present, which reduces onboarding time, support load and the risk of knowledge living only in a few people's heads.

Two widely used practices shape modern documentation. The Diátaxis framework separates content into four kinds with distinct purposes, namely tutorials, how-to guides, reference and explanation, so each page serves one need instead of mixing them. Docs as code keeps documentation in plain-text formats such as Markdown in the same repository as the software, reviewed in pull requests, checked by linters and published by CI. Architecture Decision Records capture the context and consequences of significant choices in short, dated files. The main trade-off is maintenance: documentation that is not updated alongside the code becomes misleading, so less, well-owned documentation usually beats more.
