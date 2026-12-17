---
topic: Terraform
logo: logos/terraform.svg
links:
  - {title: "Terraform documentation", url: "https://developer.hashicorp.com/terraform/docs"}
  - {title: "OpenTofu", url: "https://opentofu.org/"}
---
Terraform is an infrastructure-as-code tool created by HashiCorp, now part of IBM after an acquisition completed in February 2025. Infrastructure is described declaratively in HCL files, providers translate those resources into API calls for AWS, Azure, Google Cloud, Snowflake, Kubernetes and hundreds of other platforms, and the plan and apply workflow shows exactly what will change before anything is touched.

Terraform keeps a state file that maps declared resources to real ones; in teams it lives in a remote backend with locking, and changes go through pull requests with the plan reviewed in CI. Reusable modules standardize patterns such as networks, buckets or warehouses across environments. Drift, state surgery and secrets in state are the usual pain points.

In August 2023 HashiCorp moved Terraform from the open-source MPL 2.0 license to the Business Source License, which restricts competing commercial use. In response, the community created OpenTofu, an open-source fork hosted by the Linux Foundation that remains largely compatible with Terraform configurations and providers. Teams choosing between the two weigh licensing terms, commercial support and the features each project has added independently since the split.
