---
topic: GitHub Actions
logo: logos/github-actions.svg
links:
  - {title: "GitHub Actions documentation", url: "https://docs.github.com/en/actions"}
---
GitHub Actions is the automation and CI/CD platform built into GitHub. Workflows are YAML files stored in the repository that run in response to events such as pushes, pull requests, releases, schedules or manual triggers. Each workflow contains jobs that run on GitHub-hosted or self-hosted runners, and each job is a sequence of steps that execute shell commands or reusable actions published by GitHub, vendors or the community.

Typical uses include running tests and linters on every pull request, building and publishing container images or packages, deploying to cloud environments, and scheduling maintenance or data jobs. Matrix builds test several versions in parallel, caching speeds up dependency installation, and reusable workflows share pipelines across repositories. Security deserves care: secrets and environments with protection rules control access, OpenID Connect lets workflows obtain short-lived cloud credentials instead of storing long-lived keys, and pinning third-party actions to a commit SHA guards against supply-chain attacks.
