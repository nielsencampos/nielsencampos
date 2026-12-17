---
topic: MCP
logo: logos/model-context-protocol.svg
links:
  - {title: "Model Context Protocol", url: "https://modelcontextprotocol.io/"}
  - {title: "MCP specification", url: "https://modelcontextprotocol.io/specification/latest"}
---
The Model Context Protocol (MCP) is an open protocol that standardizes how AI applications connect to external tools and data. Introduced by Anthropic in late 2024, it plays a role similar to the Language Server Protocol: instead of each assistant needing a custom integration for every system, a host application uses MCP clients to talk to MCP servers that expose capabilities in a common format. In December 2025 MCP was donated to the Agentic AI Foundation, a directed fund under the Linux Foundation, with its maintainers keeping technical decisions.

Messages use JSON-RPC 2.0 and travel over two standard transports: stdio for local servers launched as subprocesses, and Streamable HTTP for remote ones. Servers offer three primitives: tools, functions the model can invoke; resources, data the application can read as context; and prompts, reusable templates. Clients can support elicitation, which lets a server ask the user for more input. In data work, MCP servers commonly wrap databases, warehouses, catalogs and internal APIs. Because tools amount to arbitrary code execution, hosts must obtain user consent, scope credentials narrowly and treat tool descriptions and outputs from untrusted servers as untrusted input.
