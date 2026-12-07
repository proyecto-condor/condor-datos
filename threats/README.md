# `threats/` · Una amenaza, un archivo

Cada phishing o malware que documentamos es un archivo YAML:

```
threats/<país>/<marca>/<id>.yaml
```

Ejemplo: `threats/co/bancolombia/cnd-2026-000003.yaml` ([ADR 0002](../docs/adr/0002-estructura-de-carpetas.md)).

- `<país>`: `co` o `ec`, igual que el campo `country` en minúsculas.
- `<marca>`: el `slug` de [`brands/`](../brands/). Si la fuente no nombra la marca, `unknown`.
- `<id>`: el campo `id` (`cnd-AAAA-NNNNNN`). El nombre del archivo es el id y nunca cambia.

## Reglas

1. **Cada registro cita al menos una fuente pública que se leyó de verdad.** Sin fuente no entra.
2. **No se inventa nada**: ni dominios, ni fechas, ni marcas. Si la fuente no dice algo, el campo queda como lo dice la fuente y la duda va en `notes`.
3. **Nunca se visita el sitio malicioso** para documentarlo, ni se sube malware: solo su `sha256`.
4. **Todos los campos de contexto son obligatorios, pero pueden ser `null`**: fechas (`first_seen`, `reported_at`), empresa (`brand_name`, `sector`), `channel`, `lure`, `data_targeted`, `infrastructure`, `campaign`, `actor`. Si la fuente no lo dice, es `null` y la duda va en `notes` ([ADR 0006](../docs/adr/0006-fuentes-estados-y-fechas.md)). Campos y valores: [`schema/threat.schema.json`](../schema/threat.schema.json).
5. Un sitio que resultó legítimo no se borra: pasa a `false_positive` ([ADR 0005](../docs/adr/0005-apelaciones-y-falsos-positivos.md)).
6. **Todo registro tiene un sitio concreto** (campo `domain`, el host a bloquear). Casos sin dominio no van aquí: ver [`docs/casos-sin-dominio.md`](../docs/casos-sin-dominio.md).

Todos los casos, con el sitio desactivado, están en [`INDEX.md`](INDEX.md) y la lista para bloquear en [`exports/domains.txt`](../exports/domains.txt).

Para aportar un caso, lee [CONTRIBUTING.md](../CONTRIBUTING.md).
