# `schema/` · JSON Schemas

They define the shape of each record type. They are the source of truth for the format: if a field changes, it changes here first.

| File | Validates |
|---|---|
| [`threat.schema.json`](threat.schema.json) | Every file in `threats/` |
| [`brand.schema.json`](brand.schema.json) | Every file in `brands/` |

## Rules

- JSON Schema 2020-12. Records are written in YAML ([ADR 0001](../docs/adr/0001-yaml-as-source-format.md)) and validated against these schemas after converting them to JSON.
- `additionalProperties: false`: a field that is not here does not get in.
- A breaking change (removing or renaming a field, tightening a pattern) needs an ADR and a heads-up to `condor-backend`, which generates the exports.
- Rules the schema cannot express (`indicator_defanged` matches `indicator`, the `brand` exists in `brands/`, the file is in the folder of its country and brand, an official domain never appears as a threat) will be checked by CI validation, not yet built ([spec 0001](../docs/specs/0001-condor-datos-first-scope.md), DA-6).
