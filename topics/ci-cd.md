---
topic: CI/CD
logo: logos/infinity.svg
links:
  - {title: "CI/CD (Wikipedia)", url: "https://en.wikipedia.org/wiki/CI/CD"}
  - {title: "Continuous Integration (Martin Fowler)", url: "https://martinfowler.com/articles/continuousIntegration.html"}
---
CI/CD stands for continuous integration and continuous delivery or deployment, a set of practices that automate the path from a code change to a running system. Continuous integration means merging small changes into a shared branch frequently, with every change automatically built and tested so that defects surface within minutes. Continuous delivery keeps the main branch always releasable through an automated pipeline, and continuous deployment goes one step further by releasing every change that passes the pipeline to production without manual approval.

A typical pipeline runs linting, type checks, unit and integration tests, security scans, image or package builds and deployments to successive environments, on platforms such as GitHub Actions, GitLab CI, Jenkins or Azure Pipelines. In data work the same ideas cover SQL and dbt models, pipeline code, schema migrations and infrastructure as code, often with data quality tests against sample or staging data. Practitioners balance speed and safety: fast, reliable test suites, immutable artifacts promoted between environments, and rollback or feature flags matter more than the tool itself.
