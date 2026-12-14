# `exports/` · The block list

The files consumed by internet providers, banks and researchers.

| File | What it is |
|---|---|
| [`domains.txt`](domains.txt) | **The block list**: one raw domain per line, sorted and without duplicates. Only `reported` and `confirmed` cases. Header with `#`. |
| [`threats.json`](threats.json) | All the full records, a JSON array that follows [`schema/threat.schema.json`](../schema/threat.schema.json). |

**They are not edited by hand.** The `export` job of [`condor-backend`](https://github.com/proyecto-condor/condor-backend) (`app/open-data`) will regenerate them every day. For now they were built from the YAML files in [`threats/`](../threats/) and [`brands/`](../brands/).

## Format

- UTF-8, ISO 8601 dates (`YYYY-MM-DD`).
- `domains.txt`: no wildcards, lowercase. It never includes a domain (or subdomain) from `official_domains` in `brands/`. Domains of shared platforms (`vercel.app`, `duckdns.org`, `linkpc.net`…) appear as the full subdomain: **do not block the platform**.
- `threats.json`: the `indicator` and `domain` fields are **not defanged**, for machines. The human version is in [`threats/INDEX.md`](../threats/INDEX.md).
- A record in `false_positive` leaves `domains.txt` in the same export in which the appeal is resolved and is kept in `threats.json` ([ADR 0005](../docs/adr/0005-appeals-and-false-positives.md)).
- `status: reported` means "a public source points to it", not "verified by us". Whoever blocks their users decides which statuses to accept ([ADR 0006](../docs/adr/0006-sources-statuses-and-dates.md)).

## Excel per country

Every `v*` tag publishes a release with one Excel per country ([`scripts/build_xlsx.py`](../scripts/build_xlsx.py)). The one from the latest tag is always at the same address:

| Country | Download |
|---|---|
| 🇨🇴 Colombia | [`condor-datos-co.xlsx`](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-co.xlsx) |
| 🇪🇨 Ecuador | [`condor-datos-ec.xlsx`](https://github.com/proyecto-condor/condor-datos/releases/latest/download/condor-datos-ec.xlsx) |

Earlier versions: [Releases](https://github.com/proyecto-condor/condor-datos/releases).

## Planned

- `threats.csv`: columns `id, domain, indicator, indicator_defanged, indicator_kind, type, brand, country, status, first_seen, source_urls, verified_by`; `source_urls` separated by spaces.
- `daily/YYYY-MM-DD/`: a dated copy of each export. The version is the commit.

## How to use it

```sh
# One domain per line, without the comments
grep -v '^#' domains.txt
```
