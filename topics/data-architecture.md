---
topic: Data Architecture
logo: logos/network.svg
links:
  - {title: "Data architecture (Wikipedia)", url: "https://en.wikipedia.org/wiki/Data_architecture"}
  - {title: "DAMA-DMBOK", url: "https://www.dama.org/cpages/body-of-knowledge"}
---
Data architecture is the set of models, policies, standards and structural decisions that govern how data is collected, stored, integrated, moved and consumed across an organization. It describes the target state of the data landscape and how systems such as operational databases, event streams, data lakes, warehouses and lakehouses connect, along with the flows between them. Good data architecture aligns technical choices with business needs, so that data is consistent, discoverable, secure and usable for both operational and analytical purposes.

In practice, architects choose between and combine patterns such as the centralized enterprise data warehouse, the data lake and lakehouse, event-driven integration, and decentralized approaches like data mesh, which assigns ownership of data products to business domains. Key decisions include batch versus streaming integration, where transformations run, which system is the source of truth for each entity, and how metadata, lineage and access control are managed. Every choice trades off latency, cost, consistency, team autonomy and operational complexity, so architecture is documented and revisited as requirements and scale change.
