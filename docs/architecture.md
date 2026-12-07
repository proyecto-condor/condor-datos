# Arquitectura de `condor-datos`

La base abierta de amenazas de Proyecto Cóndor: archivos de texto revisados por personas, esquemas que los validan y exportes diarios para máquinas. No tiene servidor ni base de datos: es un repositorio de Git.

## Vista general

```mermaid
flowchart LR
    SRC["📰 Fuentes públicas<br/>CSIRT · marcas · prensa · bases comunitarias"] --> PR["🧑‍💻 Pull requests<br/>un archivo por amenaza"]
    BE["🧠 condor-backend<br/>analizador y catálogo"] -. "importa / confirma" .-> PR
    PR --> CI["✅ Validación<br/>esquemas + reglas"]
    CI --> T[("threats/ · brands/<br/>fuente de verdad")]
    T --> JOB["⚙️ Job export<br/>condor-backend"]
    JOB --> EX[("exports/<br/>JSON · CSV · domains.txt")]
    EX --> USE["🌐 ISP · bancos · investigadores · apps"]
    APPEAL["🙋 Apelaciones<br/>issue falso-positivo"] --> T
```

## Piezas

| Carpeta | Qué contiene | Quién la escribe |
|---|---|---|
| [`threats/`](../threats/) | Un YAML por amenaza: `threats/<país>/<marca>/<id>.yaml` | Personas, por PR |
| [`brands/`](../brands/) | Una marca por archivo: dominios oficiales, sector, contacto de seguridad público | Personas, por PR |
| [`schema/`](../schema/) | JSON Schema de cada tipo de registro | Personas, por PR |
| [`exports/`](../exports/) | JSON, CSV y lista de dominios diarios | Solo el job `export` del backend |
| [`docs/`](./) | Especificación, ADRs y casos sin dominio | Personas, por PR |

## Decisiones

- Un archivo por amenaza, en YAML ([ADR 0001](adr/0001-yaml-como-formato-fuente.md)) y en carpetas por país y marca ([ADR 0002](adr/0002-estructura-de-carpetas.md)).
- MIT para código y datos ([ADR 0003](adr/0003-licencia-mit-para-codigo-y-datos.md)).
- Indicador crudo para máquinas y desactivado para personas ([ADR 0004](adr/0004-como-se-guardan-las-urls.md)).
- Los falsos positivos salen de las listas de inmediato y el registro se conserva ([ADR 0005](adr/0005-apelaciones-y-falsos-positivos.md)).
- Cada registro dice cuánto respaldo tiene: estados `reported` y `confirmed` ([ADR 0006](adr/0006-fuentes-estados-y-fechas.md)).

## Relación con el resto de Cóndor

| Repositorio | Relación |
|---|---|
| [`condor-backend`](https://github.com/proyecto-condor/condor-backend) | Su caso `open-data/export` construye y publica `exports/`. Su catálogo (`app/threats`) es la fuente para lo que detecta el analizador; `threats/` recibe lo curado por personas. |
| [`condor-apps`](https://github.com/proyecto-condor/condor-apps) y [`condor-desktop`](https://github.com/proyecto-condor/condor-desktop) | No leen este repositorio: reciben la lista firmada del backend. Los dominios oficiales de `brands/` son la lista de excepciones. |

## Preguntas abiertas

1. **¿Quién escribe en `main`?** `main` exige revisión. El job de exportes necesita un permiso para publicar (una app de GitHub con bypass solo sobre `exports/`, o un PR automático que se aprueba solo para esa carpeta). Pendiente de decidir con el backend.
2. **¿Una sola fuente de verdad?** Propuesta: lo curado a mano vive aquí y el backend lo importa; lo que detecta el analizador vive en el backend y llega a `exports/`. Falta definir cómo se evitan duplicados (mismo `indicator` en ambos lados).
3. **Ids.** Los registros curados toman el siguiente número libre de su año; el backend podría asignar ids propios. Hay que reservar rangos o dejar que el backend los asigne al importar.
