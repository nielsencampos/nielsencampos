---
topic: Data Quality
links:
  - {title: "Calidad de datos (Wikipedia, en inglés)", url: "https://en.wikipedia.org/wiki/Data_quality"}
---
La calidad de datos describe qué tan bien se ajustan los datos a su uso previsto, y suele medirse con dimensiones como exactitud, completitud, consistencia, oportunidad, validez y unicidad. La mala calidad se manifiesta como valores faltantes, duplicados, referencias rotas, tablas desactualizadas o cifras que no coinciden entre reportes, y eso erosiona la confianza en la analítica, rompe sistemas posteriores y lleva a decisiones equivocadas. Como los datos pasan por muchos sistemas antes de consumirse, los problemas de calidad resultan más baratos de corregir cuando se detectan cerca de donde se originan.

En los pipelines de datos, la calidad se asegura con controles automatizados: validación de esquemas y tipos en la ingesta, restricciones como not-null, unicidad e integridad referencial, pruebas de rangos y distribuciones, conciliación de conteos de filas con las fuentes y monitoreo de frescura. Herramientas como las pruebas de dbt, Great Expectations y Soda codifican estas reglas, mientras que las plataformas de observabilidad de datos detectan anomalías a lo largo del tiempo. Los contratos de datos entre productores y consumidores trasladan la responsabilidad hacia el origen. Una decisión de diseño clave es si un control fallido detiene el pipeline, pone en cuarentena los registros defectuosos o solo genera una alerta, lo que equilibra exactitud y disponibilidad.
