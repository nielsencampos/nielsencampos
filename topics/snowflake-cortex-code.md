---
topic: Snowflake Cortex Code
logo: logos/snowflake.svg
links:
  - {title: "Cortex Code documentation", url: "https://docs.snowflake.com/en/user-guide/cortex-code/cortex-code"}
---
Snowflake Cortex Code is Snowflake's AI coding agent for data engineering, analytics, machine learning and agent-building work. Generally available since early 2026, it runs in Snowsight, Snowflake's web interface, inside Workspaces and administration pages; as a desktop application; and as a command-line agent that runs in a local terminal and connects to a Snowflake account. Its distinguishing trait is awareness of the account's context, such as databases, schemas, tables and semantic models, rather than only the code in a repository.

Typical tasks include generating and explaining SQL and Python, optimizing slow queries, building notebooks and pipelines, answering account administration questions and exploring data. In the terminal it can also run SQL, use shell commands and git, follow repository instruction files and be extended with custom tools and MCP servers. Because it acts through the user's Snowflake role, it inherits role-based access control, so what it can read or change is bounded by existing grants. As with any coding agent, proposed changes should be reviewed before they are applied, especially those that touch production objects or incur compute costs.
