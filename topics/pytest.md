---
topic: pytest
logo: logos/pytest.svg
links:
  - {title: "pytest documentation", url: "https://docs.pytest.org/"}
---
pytest is the most widely used testing framework for Python. Tests are plain functions whose names start with test, and checks use the ordinary assert statement, which pytest rewrites to report detailed differences when an assertion fails. It discovers tests automatically, runs suites written for the standard library's unittest module, and is extended through a large plugin ecosystem covering coverage reports, parallel execution, mocking, async code and more.

Its central concept is the fixture: a function that provides setup and teardown, such as a temporary directory, a database connection or a test client, injected into tests by naming it as a parameter and scoped per test, module or session. Parametrization runs one test over many inputs, and markers select or skip groups of tests. In backend and data work, pytest drives unit tests for transformations, integration tests against containers, and API tests through framework test clients. A trade-off to watch is fixture sprawl: deeply layered or broadly scoped fixtures speed up suites but can hide dependencies and couple tests to shared state.
