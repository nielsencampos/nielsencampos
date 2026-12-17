---
topic: Kubernetes
links:
  - {title: "Descripción general de Kubernetes", url: "https://kubernetes.io/docs/concepts/overview/"}
---
Kubernetes es un sistema open source de orquestación de contenedores, diseñado originalmente en Google y mantenido hoy por la Cloud Native Computing Foundation. Ejecuta cargas en contenedores sobre un clúster de máquinas y reconcilia de forma continua el estado real con un estado deseado declarado en manifiestos YAML: programa pods en los nodos, reinicia contenedores que fallan, escala réplicas, despliega nuevas versiones de manera gradual y ofrece descubrimiento de servicios y balanceo de carga.

Los equipos de backend y de datos lo usan para alojar API como Deployments detrás de Services e Ingress, ejecutar procesos por lotes como Jobs y CronJobs y operar sistemas con estado mediante StatefulSets, volúmenes persistentes y operators, que codifican el conocimiento operativo de herramientas como Spark, Kafka o Airflow. Suele consumirse como servicio administrado, como EKS, AKS o GKE, con empaquetado mediante Helm y despliegue mediante CI/CD o GitOps. La principal desventaja es la complejidad operativa: los requests y limits de recursos, la red, RBAC y las actualizaciones exigen experiencia real, por lo que los sistemas pequeños suelen encajar mejor en plataformas más simples.
