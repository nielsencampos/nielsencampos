---
topic: LLM Integration
logo: logos/plug.svg
links:
  - {title: "Large language model (Wikipedia)", url: "https://en.wikipedia.org/wiki/Large_language_model"}
---
LLM integration is the engineering of calling large language models from applications to perform tasks such as extraction, classification, summarization, generation and question answering. Models are usually reached through a provider's HTTP API or SDK, or self-hosted behind a compatible endpoint, with a request made of system instructions, conversation messages and parameters such as the model and output token limit. Structured outputs constrain responses to a JSON schema so that downstream code can parse them reliably, and tool use lets the model request function calls that the application executes and returns.

Retrieval-augmented generation (RAG) grounds answers in an organization's own data by retrieving relevant documents, often through embeddings and a vector or hybrid search index, and placing them in the prompt. Production systems need evaluation sets and automated graders to catch regressions when prompts or models change, plus logging, retries, timeouts and fallbacks. Cost and latency depend on tokens processed, so prompt caching, batching, streaming and choosing smaller models for simple steps matter. Security is a first-class concern: prompt injection through retrieved or user-supplied content can subvert instructions, so outputs are validated and the model's permissions and tool access are kept to a minimum.
