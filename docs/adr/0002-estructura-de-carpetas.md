# 0002 · Estructura `threats/<país>/<marca>/<id>.yaml` y `brands/`

- **Estado:** Propuesta
- **Fecha:** 2026-12-07

## Contexto

La base va a crecer a miles de archivos. Hay que poder encontrar los casos de una marca, revisar por país y evitar que un PR choque con otro.

## Decisión

- `threats/<país>/<marca>/<id>.yaml`, con `<país>` en minúsculas (`co`, `ec`) y `<marca>` el `slug` kebab-case de `brands/<slug>.yaml`. Marca no atribuida: `unknown`.
- El nombre del archivo es el `id` y nunca cambia. Un PR de un caso solo crea un archivo: no hay conflictos.
- `brands/<slug>.yaml` guarda dominios oficiales, sector, país y contacto de seguridad público. El `slug` es el mismo que usa `condor-backend`.
- Si una carpeta de marca llega a tener cientos de archivos, se subdivide por año en un ADR nuevo.

## Alternativas descartadas

- **Carpeta plana de `threats/`:** inmanejable y sin pistas de contexto.
- **Agrupar por año o mes:** los casos de una marca quedan dispersos, y lo que más se consulta es "qué le pasó a esta marca".
- **Agrupar por tipo (phishing/malware):** el tipo es un campo, no una jerarquía.

## Consecuencias

- Ver "todo lo de Bancolombia" es abrir una carpeta.
- Un caso que suplanta a dos marcas se registra en la principal y se menciona la otra en `notes`.
- Mover un caso de marca cambia su ruta pero no su `id`.
