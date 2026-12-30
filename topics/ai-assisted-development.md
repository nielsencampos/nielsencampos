---
topic: AI-Assisted Development
logo: logos/bot.svg
links:
  - {title: "Best practices for Claude Code", url: "https://code.claude.com/docs/en/best-practices"}
  - {title: "DORA research", url: "https://dora.dev/research/"}
---
AI-assisted development is the practice of building software with language models as part of the workflow, from code completion and chat to coding agents that read a repository, edit files, run commands and open pull requests. The work of the engineer moves from typing each line to defining the scope, giving context, making the design decisions and judging the result. It shortens the time spent on boilerplate, migrations, tests and unfamiliar code, and lets one person direct several lines of work in parallel.

The main risk is code that looks right and is not, produced faster than people can review it. Teams answer with the same controls that good engineering already uses, applied more strictly: small tasks with explicit acceptance criteria, conventions and architecture decisions written where the agent reads them, automated tests, static analysis and required CI checks, and human review before merging. Mutation testing, or planting defects on purpose, shows whether the checks would notice a mistake, and a review in a separate context avoids inheriting the assumptions of the author. Permissions and sandboxes limit what an agent can touch. Responsibility for the result stays with the people who approve it.
