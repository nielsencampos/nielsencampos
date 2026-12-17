---
topic: Docker
links:
  - {title: "Descripción general de Docker", url: "https://docs.docker.com/get-started/docker-overview/"}
---
Docker es una plataforma para construir, distribuir y ejecutar aplicaciones en contenedores: procesos aislados que empaquetan el código junto con su runtime, bibliotecas y configuración. Un Dockerfile describe cómo construir una imagen capa por capa, las imágenes se guardan en registros como Docker Hub o el registro de un proveedor de nube, y la misma imagen se ejecuta de forma idéntica en una laptop, en un runner de CI o en un clúster de producción, lo que elimina la mayor parte de las diferencias de entorno entre etapas.

En el trabajo de datos y backend, Docker se usa para empaquetar API, procesos por lotes y tareas de pipeline, para levantar dependencias locales como PostgreSQL o Kafka con Docker Compose y para generar los artefactos que despliegan orquestadores como Kubernetes o los servicios administrados de contenedores. Las imágenes siguen los estándares de la Open Container Initiative, así que no dependen del runtime propio de Docker. Las buenas prácticas incluyen imágenes base pequeñas, builds multi-stage, versiones fijas, ejecución con un usuario que no sea root y secretos fuera de las capas, ya que todo lo que se escribe en una capa queda en el historial de la imagen.
