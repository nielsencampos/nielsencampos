---
topic: Helm
links:
  - {title: "Documentação do Helm", url: "https://helm.sh/docs/"}
---
O Helm é o gerenciador de pacotes do Kubernetes e um projeto graduado da Cloud Native Computing Foundation. Ele agrupa os manifestos de que uma aplicação precisa em um chart: um diretório versionado de templates com um arquivo de valores padrão. Instalar um chart renderiza os templates com valores específicos de cada ambiente e cria uma release no cluster, que o Helm acompanha para que ela possa ser atualizada, inspecionada ou revertida como uma unidade. O Helm 4, primeira versão principal em seis anos, foi lançado em novembro de 2025.

Os times usam o Helm para instalar software de terceiros, como bancos de dados, ingress controllers, stacks de monitoramento ou o Airflow, a partir de charts compartilhados, e para empacotar os próprios serviços de modo que desenvolvimento, homologação e produção mudem só nos arquivos de valores. Os charts são distribuídos por repositórios de charts ou registries OCI e muitas vezes aplicados por ferramentas de GitOps como Argo CD ou Flux. O principal cuidado é que muita lógica nos templates deixa os charts difíceis de ler e revisar; por isso, vale manter os valores simples e renderizar o resultado no CI antes de implantar.
