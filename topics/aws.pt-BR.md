---
topic: AWS
links:
  - {title: "Documentação da AWS", url: "https://docs.aws.amazon.com/"}
  - {title: "O que é a AWS?", url: "https://aws.amazon.com/what-is-aws/"}
---
A Amazon Web Services (AWS) é a plataforma de nuvem pública da Amazon, com serviços sob demanda de computação, armazenamento, rede, bancos de dados, analytics e machine learning, cobrados pelo uso. Ela troca a compra antecipada de hardware por capacidade elástica, provisionada por API em minutos e distribuída em regiões geográficas, cada uma formada por várias zonas de disponibilidade isoladas que permitem arquiteturas de alta disponibilidade.

Em trabalhos de dados e backend, os blocos mais comuns são o S3 para armazenamento de objetos e data lakes, EC2 e Lambda para computação, RDS e DynamoDB para bancos operacionais, Glue, EMR e Athena para processamento e consulta, Redshift para data warehouse e Kinesis ou MSK para streaming. O acesso é controlado por políticas do IAM, e a infraestrutura costuma ser declarada como código com CloudFormation, CDK ou Terraform. Os principais trade-offs envolvem escolher entre serviços gerenciados e autogerenciados, controlar custos de transferência e egress de dados e aplicar o princípio do menor privilégio desde o início.
