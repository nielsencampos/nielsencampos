---
topic: Pydantic
links:
  - {title: "Documentación de Pydantic", url: "https://pydantic.dev/docs/validation/latest/get-started/"}
---
Pydantic es una biblioteca de código abierto en Python para la validación y el parsing de datos guiados por anotaciones de tipo. Un modelo se declara como una clase cuyos campos anotados describen la forma esperada de los datos; Pydantic luego valida los valores recibidos, convierte tipos compatibles, informa errores estructurados y serializa los modelos de vuelta a diccionarios o JSON. Desde la versión 2, el núcleo de validación está escrito en Rust, lo que lo hace mucho más rápido que la implementación original en Python puro.

En el trabajo de backend y de datos, Pydantic define los esquemas de solicitud y respuesta en FastAPI, valida la configuración mediante su paquete de settings, revisa registros en los límites de los pipelines y da salida estructurada al código que consume respuestas de LLM. Los modelos también pueden generar JSON Schema, lo que permite que otras herramientas y lenguajes compartan el mismo contrato. Conviene entender la diferencia entre el modo lax, que convierte valores como la cadena "1" en un entero, y el modo strict, que los rechaza, y tratar la validación como algo propio de los límites del sistema, no de cada llamada interna.
