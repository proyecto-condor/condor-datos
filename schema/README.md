# `schema/` · Esquemas JSON

Definen la forma de cada tipo de registro. Son la fuente de verdad del formato: si un campo cambia, cambia aquí primero.

| Archivo | Valida |
|---|---|
| [`threat.schema.json`](threat.schema.json) | Cada archivo de `threats/` |
| [`brand.schema.json`](brand.schema.json) | Cada archivo de `brands/` |

## Reglas

- JSON Schema 2020-12. Los registros se escriben en YAML ([ADR 0001](../docs/adr/0001-yaml-como-formato-fuente.md)) y se validan contra estos esquemas después de convertirlos a JSON.
- `additionalProperties: false`: un campo que no está aquí no entra.
- Un cambio incompatible (quitar o renombrar un campo, endurecer un patrón) necesita un ADR y avisar a `condor-backend`, que genera los exportes.
- Reglas que el esquema no puede expresar (el `indicator_defanged` coincide con `indicator`, el `brand` existe en `brands/`, el archivo está en la carpeta de su país y marca, un dominio oficial nunca aparece como amenaza) las comprobará la validación de CI, aún por construir ([spec 0001](../docs/specs/0001-condor-datos-primer-alcance.md), DA-6).
