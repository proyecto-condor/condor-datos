# 0001 · YAML como formato fuente; JSON y CSV como exportes

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

Los registros los escriben y revisan personas en pull requests, y los consumen máquinas (apps, DNS, bancos). Un archivo por amenaza hace que cada cambio sea una diferencia pequeña y legible.

## Decisión

La fuente es **un archivo YAML por amenaza**, validado contra un JSON Schema. Los formatos para máquinas (JSON, CSV, lista de dominios) los genera el backend en `exports/`; nadie los edita a mano.

## Alternativas descartadas

- **JSON como fuente:** no admite comentarios, exige comillas y comas que generan errores de revisión, y los textos largos en español son incómodos.
- **Un CSV o JSON único:** cada PR toca el mismo archivo, hay conflictos constantes y las diferencias son ilegibles.
- **Base de datos:** no se revisa en un PR ni queda versionada en Git.
- **TOML:** menos conocido por quien aporta y torpe con listas de objetos (`sources`).

## Consecuencias

- Revisar un caso es leer un archivo corto.
- YAML tiene trampas (fechas y `no`/`yes` convertidos en tipos): las fechas se escriben siempre entre comillas y la validación convierte a JSON antes de aplicar el esquema.
- Se necesita un paso de CI que convierta y valide; hasta que exista, se revisa a mano.
