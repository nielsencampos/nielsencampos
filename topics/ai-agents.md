---
topic: AI Agents
logo: logos/bot.svg
links:
  - {title: "Building effective agents (Anthropic)", url: "https://www.anthropic.com/engineering/building-effective-agents"}
  - {title: "Software agent (Wikipedia)", url: "https://en.wikipedia.org/wiki/Software_agent"}
---
An AI agent is a system in which a large language model directs its own work: it receives a goal, decides which tools to call, observes the results and repeats this loop until it finishes the task or reaches a stop condition. Tools can be anything exposed through a function interface, such as search, SQL queries, code execution, file access or internal APIs. This differs from a fixed workflow, where the code defines each step and the model only fills in parts of it.

Practical agents combine planning, which breaks a task into steps, with memory, which keeps relevant context across steps and sessions through summaries, files or retrieval, and guardrails, such as permission checks, sandboxes, budgets and human approval for risky actions. In data and backend work they are used for code changes, analytics questions over warehouses, incident triage and operational automation. The main trade-offs are cost, latency and reliability, so the simplest design that works is preferred, and agents are evaluated on realistic tasks with logged traces before they are trusted with production access.
