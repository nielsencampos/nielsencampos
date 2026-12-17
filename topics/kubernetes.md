---
topic: Kubernetes
logo: logos/kubernetes.svg
links:
  - {title: "Kubernetes overview", url: "https://kubernetes.io/docs/concepts/overview/"}
---
Kubernetes is an open-source container orchestration system, originally designed at Google and now maintained under the Cloud Native Computing Foundation. It runs containerized workloads across a cluster of machines and continuously reconciles the actual state with a desired state declared in YAML manifests: it schedules pods onto nodes, restarts failed containers, scales replicas, rolls out new versions gradually and provides service discovery and load balancing.

Backend and data teams use it to host APIs as Deployments behind Services and Ingress, run batch work as Jobs and CronJobs, and operate stateful systems through StatefulSets, persistent volumes and operators, which encode the operational knowledge of tools such as Spark, Kafka or Airflow. It is usually consumed as a managed service such as EKS, AKS or GKE, with packaging via Helm and deployment via CI/CD or GitOps. The main trade-off is operational complexity: resource requests and limits, networking, RBAC and upgrades demand real expertise, so smaller systems often fit simpler platforms better.
