---
topic: AWS
links:
  - {title: "Documentación de AWS", url: "https://docs.aws.amazon.com/"}
  - {title: "¿Qué es AWS?", url: "https://aws.amazon.com/what-is-aws/"}
---
Amazon Web Services (AWS) es la plataforma de nube pública de Amazon, con servicios bajo demanda de cómputo, almacenamiento, redes, bases de datos, analítica y machine learning que se cobran según el uso. Reemplaza la compra anticipada de hardware por capacidad elástica que se aprovisiona mediante una API en minutos, distribuida en regiones geográficas, cada una compuesta por varias zonas de disponibilidad aisladas que permiten diseños de alta disponibilidad.

En el trabajo de datos y backend, los componentes habituales son S3 para almacenamiento de objetos y data lakes, EC2 y Lambda para cómputo, RDS y DynamoDB para bases de datos operativas, Glue, EMR y Athena para procesamiento y consultas, Redshift para data warehouse y Kinesis o MSK para streaming. El acceso se controla con políticas de IAM, y la infraestructura suele declararse como código con CloudFormation, el CDK o Terraform. Las decisiones clave incluyen elegir entre servicios administrados y autoadministrados, controlar los costos de transferencia y egress de datos y aplicar el principio de mínimo privilegio desde el inicio.
