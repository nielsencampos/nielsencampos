---
topic: FastAPI
links:
  - {title: "Documentación de FastAPI", url: "https://fastapi.tiangolo.com/es/"}
---
FastAPI es un framework web de código abierto en Python para construir API HTTP, basado en Starlette para la capa web y en Pydantic para la validación y serialización de datos. Los endpoints son funciones de Python comunes cuyos parámetros llevan anotaciones de tipo; a partir de ellas, el framework interpreta y valida las solicitudes, convierte las respuestas y genera una descripción OpenAPI con páginas de documentación interactiva, sin un archivo de esquema aparte que haya que mantener sincronizado.

En el trabajo de backend y de datos, FastAPI es una opción habitual para servir modelos de machine learning, exponer productos de datos como endpoints REST y construir microservicios internos. Admite handlers sincrónicos y asincrónicos, se ejecuta en servidores ASGI como Uvicorn y ofrece un sistema de inyección de dependencias que separa de la lógica de los endpoints asuntos como la autenticación, las sesiones de base de datos y la configuración. Un compromiso clave es la concurrencia: las llamadas bloqueantes dentro de un handler asincrónico detienen el event loop, por lo que el código bloqueante debe ir en funciones comunes, que el framework ejecuta en un pool de hilos, o en bibliotecas nativamente asincrónicas.
