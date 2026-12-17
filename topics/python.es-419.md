---
topic: Python
links:
  - {title: "Documentación de Python", url: "https://docs.python.org/es/3/"}
---
Python es un lenguaje de programación de propósito general, interpretado y de tipado dinámico, conocido por su sintaxis legible, una biblioteca estándar muy amplia y un enorme ecosistema de paquetes. Es el lenguaje dominante en ingeniería de datos, analítica y machine learning, y una opción habitual para servicios de backend, automatización y scripts. Su alcance se debe menos a la velocidad bruta que a bibliotecas como pandas, NumPy y PySpark y a los numerosos SDK que los proveedores de nube y de datos publican primero para él.

En el trabajo de backend y de datos, Python suele funcionar como pegamento entre sistemas: código de orquestación en Airflow o Dagster, transformaciones con pandas o Polars, API con FastAPI o Django y pruebas con pytest. Quienes lo usan deben conocer sus compromisos: el intérprete de referencia, CPython, depende desde hace mucho de un global interpreter lock que limita el uso de hilos en tareas intensivas de CPU, por lo que el cómputo pesado se delega a extensiones nativas, multiprocesamiento o motores como Spark. Las anotaciones de tipo opcionales, verificadas con herramientas como mypy, y los entornos aislados gestionados con venv o uv mantienen sostenibles las bases de código grandes.
