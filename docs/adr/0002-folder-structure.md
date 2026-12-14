# 0002 · `threats/<country>/<brand>/<id>.yaml` and `brands/` structure

- **Status:** Proposed
- **Date:** 2026-12-07

## Context

The database will grow to thousands of files. We need to be able to find a brand's cases, review by country, and keep one PR from colliding with another.

## Decision

- `threats/<country>/<brand>/<id>.yaml`, with `<country>` in lowercase (`co`, `ec`) and `<brand>` the kebab-case `slug` of `brands/<slug>.yaml`. Unattributed brand: `unknown`.
- The file name is the `id` and never changes. A PR for one case only creates one file: no conflicts.
- `brands/<slug>.yaml` holds official domains, sector, country and public security contact. The `slug` is the same one `condor-backend` uses.
- If a brand folder grows to hundreds of files, it is subdivided by year in a new ADR.

## Rejected alternatives

- **A flat `threats/` folder:** unmanageable and with no context clues.
- **Grouping by year or month:** a brand's cases end up scattered, and the most common query is "what happened to this brand".
- **Grouping by type (phishing/malware):** the type is a field, not a hierarchy.

## Consequences

- Seeing "everything about Bancolombia" means opening one folder.
- A case that impersonates two brands is recorded under the main one and the other is mentioned in `notes`.
- Moving a case to another brand changes its path but not its `id`.
