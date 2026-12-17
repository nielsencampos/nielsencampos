---
topic: Teradata
links:
  - {title: "Documentación de Teradata", url: "https://docs.teradata.com/"}
  - {title: "Descripción general de la plataforma Teradata", url: "https://www.teradata.com/Platform"}
---
Teradata es una plataforma de bases de datos relacionales y analítica diseñada, desde su origen, para el procesamiento masivamente paralelo (MPP) de data warehouses muy grandes. Su arquitectura shared-nothing distribuye las filas de cada tabla entre muchas unidades de trabajo paralelas, llamadas AMP, aplicando un hash al primary index, de modo que los escaneos, los joins y las agregaciones se ejecutan en paralelo en todas las unidades. Durante décadas, fue una opción habitual de data warehouse empresarial en la banca, las telecomunicaciones, el comercio minorista y las aerolíneas, donde muchos usuarios simultáneos ejecutan SQL complejo sobre datos históricos integrados, con gestión de cargas de trabajo para equilibrar las consultas concurrentes.

Hoy Teradata se ejecuta on-premises y como ofertas administradas en la nube en los principales hyperscalers, y en julio de 2026 la empresa puso a disposición general su Autonomous Knowledge Platform en implementaciones en la nube y on-premises, posicionando la base de datos como un fundamento gobernado para cargas de trabajo de IA. En la práctica, el rendimiento depende de elegir primary indexes que distribuyan los datos de manera uniforme y mantengan los joins locales, recopilar estadísticas para que el optimizador elija buenos planes y evitar el skew, que deja a unos pocos AMP con la mayor parte del trabajo. Muchos proyectos de modernización implican migrar SQL de Teradata, scripts BTEQ y utilidades de carga a lakehouses en la nube.
