---
topic: OpenAPI
logo: logos/openapi-initiative.svg
links:
  - {title: "OpenAPI Specification", url: "https://spec.openapis.org/oas/latest.html"}
---
The OpenAPI Specification is a vendor-neutral, language-agnostic standard for describing HTTP APIs in a machine-readable YAML or JSON document. A description lists the paths, operations, parameters, request and response bodies, authentication schemes and data models of an API, the last expressed with JSON Schema. It grew out of the Swagger specification and is maintained by the OpenAPI Initiative under the Linux Foundation; as of late 2026 the latest published version is 3.2.1, a patch release of 3.2.

In backend work, an OpenAPI document serves as the contract between API producers and consumers. Teams either write it first and generate server stubs and client SDKs from it, or generate it from code, as frameworks such as FastAPI do from type hints. The same document drives interactive documentation like Swagger UI, mock servers, contract tests and API gateways. The key trade-off is between design-first and code-first workflows: design-first improves review and parallel work, while code-first keeps the description closer to the implementation but risks exposing accidental details.
