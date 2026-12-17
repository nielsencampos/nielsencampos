---
topic: pytest
links:
  - {title: "Documentación de pytest", url: "https://docs.pytest.org/"}
---
pytest es el framework de pruebas más usado en Python. Las pruebas son funciones comunes cuyos nombres empiezan con test, y las verificaciones usan la sentencia assert del lenguaje, que pytest reescribe para mostrar diferencias detalladas cuando una aserción falla. Descubre las pruebas automáticamente, ejecuta suites escritas para el módulo unittest de la biblioteca estándar y se extiende mediante un gran ecosistema de plugins que abarca reportes de cobertura, ejecución en paralelo, mocks, código asincrónico y más.

Su concepto central es el fixture: una función que se encarga de la preparación y la limpieza, como un directorio temporal, una conexión a base de datos o un cliente de pruebas, y que se inyecta en las pruebas al nombrarla como parámetro, con alcance por prueba, módulo o sesión. La parametrización ejecuta una misma prueba con muchas entradas, y los markers seleccionan u omiten grupos de pruebas. En el trabajo de backend y de datos, pytest impulsa pruebas unitarias de transformaciones, pruebas de integración contra contenedores y pruebas de API mediante los clientes de prueba de los frameworks. Un riesgo es la proliferación de fixtures: los fixtures muy encadenados o de alcance amplio aceleran las suites, pero pueden ocultar dependencias y acoplar las pruebas a un estado compartido.
