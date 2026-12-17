---
topic: Go
logo: logos/go.svg
links:
  - {title: "Go documentation", url: "https://go.dev/doc/"}
---
Go is an open-source, statically typed, compiled programming language created at Google and released in 2009. It favors a small, deliberately simple language, fast compilation, garbage collection and a strong standard library, and it builds programs into single static binaries that are easy to ship in containers. Much of the cloud-native ecosystem, including Docker, Kubernetes and Terraform, is written in Go.

Its signature feature is concurrency built into the language: goroutines are lightweight threads managed by the runtime, and channels pass values between them, which suits network servers, proxies, CLIs and data ingestion services that handle many simultaneous connections. Interfaces are satisfied implicitly, and errors are ordinary return values checked explicitly rather than exceptions. In backend and data work, Go often powers high-throughput APIs, streaming consumers and infrastructure tooling alongside Python analytics code. The trade-off is expressiveness: generics arrived only in version 1.18 and remain modest, so Go trades abstraction for readability, predictable performance and easy onboarding.
