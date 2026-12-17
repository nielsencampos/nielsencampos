---
topic: Helm
links:
  - {title: "Documentación de Helm", url: "https://helm.sh/docs/"}
---
Helm es el gestor de paquetes de Kubernetes y un proyecto graduado de la Cloud Native Computing Foundation. Agrupa los manifiestos que necesita una aplicación en un chart: un directorio versionado de plantillas junto con un archivo de valores predeterminados. Instalar un chart renderiza las plantillas con valores propios de cada entorno y crea una release en el clúster, que Helm registra para poder actualizarla, inspeccionarla o revertirla como una unidad. Helm 4, la primera versión mayor en seis años, se lanzó en noviembre de 2025.

Los equipos usan Helm para instalar software de terceros, como bases de datos, ingress controllers, stacks de monitoreo o Airflow, a partir de charts compartidos, y para empaquetar sus propios servicios de modo que desarrollo, staging y producción solo difieran en los archivos de valores. Los charts se distribuyen mediante repositorios de charts o registros OCI y a menudo los aplican herramientas de GitOps como Argo CD o Flux. La principal advertencia es que mucha lógica en las plantillas vuelve los charts difíciles de leer y revisar, así que conviene mantener los valores simples y renderizar el resultado en CI antes de desplegar.
