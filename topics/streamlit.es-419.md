---
topic: Streamlit
links:
  - {title: "Documentación de Streamlit", url: "https://docs.streamlit.io/"}
---
Streamlit es un framework de código abierto en Python, distribuido bajo la licencia Apache 2.0, que convierte scripts en aplicaciones web interactivas para exploración de datos, dashboards y demostraciones de machine learning. Una app es un script de Python común que llama a funciones para mostrar textos, tablas, gráficos y widgets de entrada, sin necesidad de HTML ni JavaScript. Snowflake adquirió la empresa detrás del proyecto en 2022, y las apps también pueden ejecutarse de forma nativa dentro de Snowflake, donde los datos permanecen en la plataforma bajo sus controles de acceso.

Su modelo de ejecución es el concepto central: cada interacción del usuario vuelve a ejecutar el script de principio a fin, lo que mantiene el código simple, pero vuelve explícito el manejo del estado. El session state conserva valores entre ejecuciones, y los decoradores de caché evitan repetir trabajo costoso, como cargar datos o modelos. En el trabajo de datos, Streamlit es habitual en herramientas internas, prototipos e interfaces para analistas sobre un data warehouse o una API. El compromiso es el control: se destaca en interfaces rápidas y centradas en datos, pero los productos complejos, con varias páginas, diseños personalizados o mucha concurrencia, suelen encajar mejor en una stack web dedicada.
