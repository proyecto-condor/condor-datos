# 0003 · MIT para el código y para los datos

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

La base debe poder usarla cualquier proveedor de internet, banco o investigador sin fricción legal, y los demás repositorios de Cóndor ya son MIT. Los datos son hechos (un dominio, una fecha, un enlace a una fuente) con descripciones cortas escritas por nosotros.

## Decisión

Todo el repositorio, código y datos, se ofrece bajo **MIT** con un solo `LICENSE`. No usamos CC BY 4.0 aparte. Lo que citamos de terceros (artículos, informes) no se copia: solo los hechos y el enlace; sus derechos siguen siendo de sus autores.

## Alternativas descartadas

- **CC BY 4.0 para los datos:** es la licencia "correcta" para datos con autoría, pero obliga a explicar dos regímenes, y un bloqueador DNS que integra el listado tendría que cumplir atribución con un texto distinto al del resto del proyecto. MIT también exige conservar el aviso de copyright, que cubre lo mismo.
- **CC0:** quita incluso el aviso de autoría; preferimos que el proyecto sea reconocido.
- **Licencia que prohíba uso comercial:** el objetivo es que los bancos y operadores bloqueen estas amenazas; no queremos frenarlos.

## Consecuencias

- Una sola licencia que explicar y verificar.
- No se puede añadir contenido con licencia incompatible (capturas o textos copiados sin permiso). Las capturas solo si la fuente lo permite.
- Si un aliado necesita CC BY por política, se puede reconsiderar con un ADR nuevo.
