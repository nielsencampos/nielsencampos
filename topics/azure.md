---
topic: Azure
logo: logos/cloud.svg
links:
  - {title: "Azure documentation", url: "https://learn.microsoft.com/en-us/azure/"}
---
Microsoft Azure is Microsoft's public cloud platform, providing compute, storage, networking, databases, analytics and AI services in regions around the world. It is closely tied to the Microsoft ecosystem: identity is handled by Microsoft Entra ID, which makes it a common choice for organizations already using Microsoft 365, Windows Server or SQL Server, and resources are organized in subscriptions and resource groups managed through Azure Resource Manager.

For data and backend workloads, common services include Azure Blob Storage and Data Lake Storage Gen2, Azure SQL Database and Cosmos DB, Azure Functions and App Service, Azure Kubernetes Service, Event Hubs for streaming, Data Factory for orchestration and Azure Databricks for Spark. Infrastructure is usually defined with Bicep, ARM templates or Terraform. Practitioners need to understand role-based access control scoped to the resource hierarchy, managed identities that avoid storing secrets in code, and the cost implications of tiers, reserved capacity and cross-region traffic.
