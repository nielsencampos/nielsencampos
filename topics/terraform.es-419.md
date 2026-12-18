---
topic: Terraform
links:
  - {title: "Documentación de Terraform", url: "https://developer.hashicorp.com/terraform/docs"}
  - {title: "OpenTofu", url: "https://opentofu.org/"}
---
Terraform es una herramienta de infraestructura como código de HashiCorp, empresa que pasó a formar parte de IBM tras una adquisición concretada en febrero de 2025. La infraestructura se describe de forma declarativa en archivos HCL, los providers traducen esos recursos en llamadas a la API de AWS, Azure, Google Cloud, Snowflake, Kubernetes y cientos de otras plataformas, y el flujo de plan y apply muestra exactamente qué va a cambiar antes de modificar cualquier cosa.

Terraform mantiene un archivo de estado que vincula los recursos declarados con los recursos reales; en equipos, ese estado vive en un backend remoto con bloqueo, y los cambios pasan por pull requests con el plan revisado en CI. Los módulos reutilizables estandarizan patrones como redes, buckets o data warehouses entre entornos. El drift, la edición manual del estado y los secretos guardados en el estado son los problemas más frecuentes.

En agosto de 2023, HashiCorp cambió la licencia de Terraform de la MPL 2.0, que es open source, a la Business Source License, que restringe el uso comercial competidor. En respuesta, la comunidad creó OpenTofu, un fork open source alojado en la Linux Foundation que se mantiene en gran medida compatible con las configuraciones y los providers de Terraform. Al elegir entre ambos, los equipos evalúan los términos de licencia, el soporte comercial y las funciones que cada proyecto agregó por su cuenta desde la separación.
