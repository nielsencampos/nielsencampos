---
topic: Claude Code
logo: logos/claude-code.svg
links:
  - {title: "Claude Code overview", url: "https://code.claude.com/docs/en/overview"}
---
Claude Code is Anthropic's agentic coding tool. Given a task in natural language, it reads the codebase, edits files, runs commands such as tests and builds, and works with git, looping until the change is done and verified. It is available as a command-line tool in the terminal, as extensions for VS Code and JetBrains IDEs, in a desktop app and in the browser, and it can run non-interactively in scripts and CI pipelines; all of these surfaces share the same engine and project configuration.

Its behavior is shaped by a few concepts. The CLAUDE.md file holds project instructions, such as conventions, commands and architecture notes, that are loaded at the start of every session. Skills package repeatable workflows that can be invoked on demand, hooks run shell commands before or after specific actions to enforce formatting, linting or policy, and subagents take on delegated subtasks in their own context. MCP servers connect it to external systems such as databases, issue trackers or documentation. A permission system controls which tools and commands may run without confirmation, which is the main lever for balancing autonomy and safety.
