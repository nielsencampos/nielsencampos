---
topic: FastAPI
logo: logos/fastapi.svg
links:
  - {title: "FastAPI documentation", url: "https://fastapi.tiangolo.com/"}
---
FastAPI is an open-source Python web framework for building HTTP APIs, built on Starlette for the web layer and Pydantic for data validation and serialization. Endpoints are ordinary Python functions whose parameters carry type hints; from those hints the framework parses and validates requests, converts responses and generates an OpenAPI description with interactive documentation pages, without a separate schema file to keep in sync.

In backend and data work, FastAPI is a common choice for serving machine learning models, exposing data products as REST endpoints and building internal microservices. It supports both synchronous and asynchronous handlers, runs on ASGI servers such as Uvicorn, and offers a dependency injection system that keeps concerns like authentication, database sessions and configuration out of the endpoint logic. A key trade-off to understand is concurrency: blocking calls inside an async handler stall the event loop, so blocking code belongs in regular functions, which the framework runs in a thread pool, or in async-native libraries.
