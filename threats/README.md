# `threats/` · One threat, one file

Every phishing or malware case we document is a YAML file:

```
threats/<country>/<brand>/<id>.yaml
```

Example: `threats/co/bancolombia/cnd-2026-000003.yaml` ([ADR 0002](../docs/adr/0002-folder-structure.md)).

- `<country>`: `co` or `ec`, the same as the `country` field in lowercase.
- `<brand>`: the `slug` from [`brands/`](../brands/). If the source does not name the brand, `unknown`.
- `<id>`: the `id` field (`cnd-YYYY-NNNNNN`). The file name is the id and never changes.

## Rules

1. **Every record cites at least one public source that was actually read.** No source, no record.
2. **Nothing is invented**: no domains, no dates, no brands. If the source does not say something, the field stays as the source says it and the doubt goes in `notes`.
3. **The malicious site is never visited** to document it, and malware is never uploaded: only its `sha256`.
4. **All context fields are mandatory, but they can be `null`**: dates (`first_seen`, `reported_at`), company (`brand_name`, `sector`), `channel`, `lure`, `data_targeted`, `infrastructure`, `campaign`, `actor`. If the source does not say it, it is `null` and the doubt goes in `notes` ([ADR 0006](../docs/adr/0006-sources-statuses-and-dates.md)). Fields and values: [`schema/threat.schema.json`](../schema/threat.schema.json).
5. A site that turned out to be legitimate is not deleted: it becomes `false_positive` ([ADR 0005](../docs/adr/0005-appeals-and-false-positives.md)).
6. **Every record has a concrete site** (`domain` field, the host to block). Cases without a domain do not go here: see [`docs/cases-without-domain.md`](../docs/cases-without-domain.md).

All cases, with the site defanged, are in [`INDEX.md`](INDEX.md) and the block list in [`exports/domains.txt`](../exports/domains.txt).

To contribute a case, read [CONTRIBUTING.md](../CONTRIBUTING.md).
