---
topic: Pydantic
logo: logos/pydantic.svg
links:
  - {title: "Pydantic documentation", url: "https://pydantic.dev/docs/validation/latest/get-started/"}
---
Pydantic is an open-source Python library for data validation and parsing driven by type hints. A model is declared as a class whose annotated fields describe the expected shape of the data; Pydantic then validates incoming values, coerces compatible types, reports structured errors and serializes models back to dictionaries or JSON. Since version 2, the validation core is written in Rust, which makes it markedly faster than the original pure-Python implementation.

In backend and data work, Pydantic defines request and response schemas in FastAPI, validates configuration through its settings package, checks records at the boundaries of pipelines and gives structured output to code that consumes LLM responses. Models can also emit JSON Schema, which lets other tools and languages share the same contract. A practitioner should understand the difference between lax mode, which coerces values such as the string "1" into an integer, and strict mode, which rejects them, and should treat validation as something that belongs at system boundaries rather than on every internal call.
