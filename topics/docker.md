---
topic: Docker
logo: logos/docker.svg
links:
  - {title: "Docker overview", url: "https://docs.docker.com/get-started/docker-overview/"}
---
Docker is a platform for building, shipping and running applications in containers: isolated processes that package code together with its runtime, libraries and configuration. A Dockerfile describes how to build an image layer by layer, images are stored in registries such as Docker Hub or a cloud provider's registry, and the same image runs identically on a laptop, a CI runner or a production cluster, which removes most environment drift between stages.

In data and backend work, Docker is used to package APIs, batch jobs and pipeline tasks, to run local dependencies such as PostgreSQL or Kafka with Docker Compose, and to produce the artifacts that orchestrators like Kubernetes or managed container services deploy. Images follow the Open Container Initiative standards, so they are not tied to Docker's own runtime. Good practice includes small base images, multi-stage builds, pinned versions, running as a non-root user and keeping secrets out of image layers, since anything written into a layer remains in the image history.
