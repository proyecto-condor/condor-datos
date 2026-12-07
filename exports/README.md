# `exports/` · La lista para bloquear

Los archivos que consumen proveedores de internet, bancos e investigadores.

| Archivo | Qué es |
|---|---|
| [`domains.txt`](domains.txt) | **La lista de bloqueo**: un dominio crudo por línea, ordenado y sin duplicados. Solo casos `reported` y `confirmed`. Cabecera con `#`. |
| [`threats.json`](threats.json) | Todos los registros completos, un arreglo JSON que sigue [`schema/threat.schema.json`](../schema/threat.schema.json). |

**No se editan a mano.** El job `export` de [`condor-backend`](https://github.com/proyecto-condor/condor-backend) (`app/open-data`) los regenerará cada día. Por ahora se construyeron a partir de los YAML de [`threats/`](../threats/) y de [`brands/`](../brands/).

## Formato

- UTF-8, fechas ISO 8601 (`AAAA-MM-DD`).
- `domains.txt`: sin comodines, en minúsculas. Nunca incluye un dominio (ni un subdominio) de `official_domains` en `brands/`. Los dominios de plataformas compartidas (`vercel.app`, `duckdns.org`, `linkpc.net`…) aparecen por subdominio completo: **no bloquees la plataforma**.
- `threats.json`: los campos `indicator` y `domain` van **sin desactivar**, para máquinas. La versión para personas está en [`threats/INDEX.md`](../threats/INDEX.md).
- Un registro en `false_positive` sale de `domains.txt` en el mismo exporte en que se resuelve la apelación y se conserva en `threats.json` ([ADR 0005](../docs/adr/0005-apelaciones-y-falsos-positivos.md)).
- `status: reported` significa "una fuente pública lo señala", no "verificado por nosotros". Quien bloquea a sus usuarios decide qué estados acepta ([ADR 0006](../docs/adr/0006-fuentes-estados-y-fechas.md)).

## Excel por versión

Cada tag `v*` de este repositorio publica una release con **`condor-datos-<tag>.xlsx`** adjunto: todos los casos, las marcas y un resumen ([`scripts/build_xlsx.py`](../scripts/build_xlsx.py)). Descárgalo en [Releases](https://github.com/proyecto-condor/condor-datos/releases).

## Planeado

- `threats.csv`: columnas `id, domain, indicator, indicator_defanged, indicator_kind, type, brand, country, status, first_seen, source_urls, verified_by`; `source_urls` separadas por espacio.
- `daily/AAAA-MM-DD/`: copia fechada de cada exporte. La versión es el commit.

## Cómo usarla

```sh
# Un dominio por línea, sin los comentarios
grep -v '^#' domains.txt
```
