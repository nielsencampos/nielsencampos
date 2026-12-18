---
topic: Helm
logo: logos/helm.svg
links:
  - {title: "Helm documentation", url: "https://helm.sh/docs/"}
---
Helm is the package manager for Kubernetes, a graduated Cloud Native Computing Foundation project. It bundles the manifests an application needs into a chart: a versioned directory of templates plus a values file holding defaults. Installing a chart renders the templates with environment-specific values and creates a release in the cluster, which Helm tracks so that it can be upgraded, inspected or rolled back as a unit. Helm 4, the first major version in six years, was released in November 2025.

Teams use Helm to install third-party software such as databases, ingress controllers, monitoring stacks or Airflow from shared charts, and to package their own services so that development, staging and production differ only in values files. Charts are distributed through chart repositories or OCI registries, and they are often applied by GitOps tools such as Argo CD or Flux. The main caveat is that heavy templating logic makes charts hard to read and review, so keeping values simple and rendering the output in CI before deploying is good practice.
