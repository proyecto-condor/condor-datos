# `condor-datos` architecture

The open threat database of Proyecto Cóndor: human-reviewed text files, schemas that validate them, and exports for machines. It has no server and no database: it is a Git repository.

## Overview

The solid arrows exist today. The dashed ones are planned and not built yet (see [status](../README.md#project-status)).

```mermaid
flowchart LR
    SRC["Public sources<br/>CSIRT · brands · press · community databases"] --> PR["Pull requests<br/>one file per threat"]
    BE["condor-backend<br/>analyzer and catalog"] -. "imports / confirms" .-> PR
    PR --> T[("threats/ · brands/<br/>source of truth")]
    CI["CI validation: schemas + rules<br/>(not built yet)"] -.-> T
    T --> BUILD["Build from the YAML files<br/>today: by hand; planned: backend export job"]
    BUILD --> EX[("exports/<br/>threats.json · domains.txt")]
    T --> REL["Release workflow<br/>one Excel per country on each v* tag"]
    EX --> USE["ISPs · banks · researchers · apps"]
    REL --> USE
    APPEAL["Appeals<br/>false-positive issue"] --> T
```

## Pieces

| Folder | What it contains | Who writes it |
|---|---|---|
| [`threats/`](../threats/) | One YAML per threat: `threats/<country>/<brand>/<id>.yaml`, plus the generated [`INDEX.md`](../threats/INDEX.md) | People, by PR |
| [`brands/`](../brands/) | One brand per file: official domains, sector, public security contact | People, by PR |
| [`schema/`](../schema/) | JSON Schema for each record type | People, by PR |
| [`exports/`](../exports/) | `threats.json` and the `domains.txt` block list. `threats.csv` and dated copies are planned | Built from the YAML files; planned: only the backend `export` job |
| [`scripts/`](../scripts/) | [`build_xlsx.py`](../scripts/build_xlsx.py): one Excel per country | People, by PR |
| [`.github/workflows/`](../.github/workflows/) | [`release-xlsx.yml`](../.github/workflows/release-xlsx.yml): attaches the Excel files to each `v*` release. There is no validation workflow yet | People, by PR |
| [`docs/`](./) | Specification, ADRs and cases without a domain | People, by PR |

## Decisions

- One file per threat, in YAML ([ADR 0001](adr/0001-yaml-como-formato-fuente.md)), in folders by country and brand ([ADR 0002](adr/0002-estructura-de-carpetas.md)).
- MIT for code and data ([ADR 0003](adr/0003-licencia-mit-para-codigo-y-datos.md)).
- Raw indicator for machines, defanged for people ([ADR 0004](adr/0004-como-se-guardan-las-urls.md)).
- False positives leave the lists immediately and the record is kept ([ADR 0005](adr/0005-apelaciones-y-falsos-positivos.md)).
- Each record says how well backed it is: statuses `reported` and `confirmed` ([ADR 0006](adr/0006-fuentes-estados-y-fechas.md)).
- English for code and docs, Spanish only for what people read ([ADR 0007](adr/0007-english-for-code-and-docs.md)); Cóndor-wide working rules ([ADR 0008](adr/0008-condor-wide-working-rules.md)).

## Relationship with the rest of Cóndor

| Repository | Relationship |
|---|---|
| [`condor-backend`](https://github.com/proyecto-condor/condor-backend) | Its `open-data` context is meant to build and publish `exports/` ([issue #12](https://github.com/proyecto-condor/condor-backend/issues/12), open). Its catalog (`app/threats`) is the source for what the analyzer detects; `threats/` receives what people curate. |
| [`condor-apps`](https://github.com/proyecto-condor/condor-apps) and [`condor-desktop`](https://github.com/proyecto-condor/condor-desktop) | They do not read this repository: they are meant to receive the signed list from the backend. The official domains in `brands/` are the exception list. |

## Open questions

1. **Who writes to `main`?** `main` requires review. The export job needs a permission to publish (a GitHub app with bypass only on `exports/`, or an automatic PR that is auto-approved for that folder). Still to be decided with the backend.
2. **A single source of truth?** Proposal: what people curate lives here and the backend imports it; what the analyzer detects lives in the backend and reaches `exports/`. How to avoid duplicates (same `indicator` on both sides) is still undefined.
3. **Ids.** Curated records take the next free number of their year; the backend might assign its own ids. Ranges must be reserved, or the backend must assign them on import.
