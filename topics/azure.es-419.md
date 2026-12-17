---
topic: Azure
links:
  - {title: "Documentación de Azure", url: "https://learn.microsoft.com/en-us/azure/"}
---
Microsoft Azure es la plataforma de nube pública de Microsoft, que ofrece servicios de cómputo, almacenamiento, redes, bases de datos, analítica e IA en regiones de todo el mundo. Está muy ligada al ecosistema de Microsoft: la identidad se gestiona con Microsoft Entra ID, lo que la vuelve una opción frecuente para organizaciones que ya usan Microsoft 365, Windows Server o SQL Server, y los recursos se organizan en suscripciones y grupos de recursos administrados por Azure Resource Manager.

Para cargas de datos y backend, los servicios habituales incluyen Azure Blob Storage y Data Lake Storage Gen2, Azure SQL Database y Cosmos DB, Azure Functions y App Service, Azure Kubernetes Service, Event Hubs para streaming, Data Factory para orquestación y Azure Databricks para Spark. La infraestructura suele definirse con Bicep, plantillas ARM o Terraform. Quienes trabajan con Azure necesitan entender el control de acceso basado en roles aplicado a la jerarquía de recursos, las identidades administradas que evitan guardar secretos en el código y el efecto en los costos de los niveles de servicio, la capacidad reservada y el tráfico entre regiones.
