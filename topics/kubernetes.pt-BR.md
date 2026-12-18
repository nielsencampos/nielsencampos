---
topic: Kubernetes
links:
  - {title: "Visão geral do Kubernetes", url: "https://kubernetes.io/docs/concepts/overview/"}
---
O Kubernetes é um sistema open source de orquestração de contêineres, criado originalmente no Google e hoje mantido pela Cloud Native Computing Foundation. Ele executa cargas conteinerizadas em um cluster de máquinas e reconcilia continuamente o estado real com o estado desejado, declarado em manifestos YAML: agenda pods nos nós, reinicia contêineres que falham, escala réplicas, faz o rollout gradual de novas versões e oferece descoberta de serviços e balanceamento de carga.

Times de backend e de dados o usam para hospedar APIs como Deployments atrás de Services e Ingress, executar processamento em lote como Jobs e CronJobs e operar sistemas com estado por meio de StatefulSets, volumes persistentes e operators, que codificam o conhecimento operacional de ferramentas como Spark, Kafka ou Airflow. Normalmente ele é consumido como serviço gerenciado, como EKS, AKS ou GKE, com empacotamento via Helm e implantação via CI/CD ou GitOps. O principal trade-off é a complexidade operacional: requests e limits de recursos, rede, RBAC e upgrades exigem experiência real, e sistemas menores costumam se dar melhor em plataformas mais simples.
