---
topic: GitHub Actions
links:
  - {title: "Documentación de GitHub Actions", url: "https://docs.github.com/en/actions"}
---
GitHub Actions es la plataforma de automatización y CI/CD integrada en GitHub. Los workflows son archivos YAML guardados en el repositorio que se ejecutan en respuesta a eventos como pushes, pull requests, releases, programaciones o disparos manuales. Cada workflow contiene jobs que corren en runners alojados por GitHub o autoalojados, y cada job es una secuencia de steps que ejecutan comandos de shell o actions reutilizables publicadas por GitHub, por proveedores o por la comunidad.

Los usos típicos incluyen ejecutar pruebas y linters en cada pull request, construir y publicar imágenes de contenedores o paquetes, desplegar en entornos de nube y programar tareas de mantenimiento o de datos. Los builds en matriz prueban varias versiones en paralelo, la caché acelera la instalación de dependencias y los workflows reutilizables comparten pipelines entre repositorios. La seguridad requiere cuidado: los secrets y los environments con reglas de protección controlan el acceso, OpenID Connect permite obtener credenciales de nube de corta duración en lugar de guardar claves permanentes, y fijar las actions de terceros por el SHA del commit protege contra ataques a la cadena de suministro.
