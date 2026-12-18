---
topic: Data Modeling
logo: logos/table-2.svg
links:
  - {title: "Data modeling (Wikipedia)", url: "https://en.wikipedia.org/wiki/Data_modeling"}
  - {title: "Dimensional modeling (Wikipedia)", url: "https://en.wikipedia.org/wiki/Dimensional_modeling"}
---
Data modeling is the process of defining how data is structured, related and constrained so that systems store it consistently and people can understand and query it. Models are usually built at three levels: a conceptual model that captures business entities and their relationships, a logical model that adds attributes, keys and rules independently of any product, and a physical model that maps everything onto tables, columns, types, indexes and partitions in a specific database. A good model makes the meaning of data explicit and prevents ambiguity long before any query is written.

Different workloads call for different styles. Operational systems typically use normalized models, often to third normal form, to avoid redundancy and update anomalies. Analytical systems often use dimensional modeling in the Kimball tradition, with fact tables of measurable events surrounded by descriptive dimension tables in star or snowflake schemas, including slowly changing dimensions to track history. Data Vault separates business keys, relationships and descriptive attributes into hubs, links and satellites, favoring auditability and incremental integration of many sources. The trade-off is always between query simplicity, flexibility to change and storage or processing cost.
