# Política de seguridad

[English](SECURITY.md) · [Português (Brasil)](SECURITY.pt-BR.md) · **Español (Latinoamérica)**

## Cómo reportar una vulnerabilidad

Si encuentras una vulnerabilidad de seguridad, por favor no abras un issue público.

En su lugar, repórtala de forma privada mediante el
[reporte privado de vulnerabilidades](https://github.com/nielsencampos/nielsencampos/security/advisories/new) de GitHub.

Incluye, por favor:
- Una descripción clara del problema
- Los pasos para reproducirlo
- El impacto posible
- Una sugerencia de corrección, si la tienes

## Versiones con soporte

Por ahora, solo la versión más reciente del proyecto recibe actualizaciones de seguridad.

## Alcance

Los datos reales (`data.yml` y sus traducciones) nunca salen de la máquina de su dueño: el build
escribe solo los campos públicos (nombre, headline, tagline, pitch, modalidad de trabajo, foto,
enlaces y ciudad, estado y país) en `content/`, los README del perfil, el sitio y los PDF
públicos de cada release. Cualquier otro campo de `identity` que llegue a uno de ellos (un
correo, un teléfono en cualquier formato, una calle, un código postal, una fecha de nacimiento),
en el texto, en los metadatos o en un enlace, cuenta como vulnerabilidad, igual que una forma de
hacer que el build o la prueba de filtración dejen pasar uno.

Fuera del alcance: que la plantilla falle con tu currículum es un error, así que abre un issue para
eso. Y el contenido del currículum de Nielsen no es un tema de seguridad: un bullet flojo no es
una vulnerabilidad, por mucho que duela.
