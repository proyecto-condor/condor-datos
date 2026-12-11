# CLAUDE.md · condor-datos

Rules for anyone (human or AI) working in this repo. The full contributor rules are in `CONTRIBUTING.md`; this file is the short version plus the Cóndor-wide rules.

## Project in one paragraph

Proyecto Cóndor ("un mundo sin fraude") blocks phishing sites and malware downloads for ordinary people in Colombia and Ecuador. This repo is its **open threat database**: one YAML per threat in `threats/<country>/<brand>/<id>.yaml`, one file per impersonated brand in `brands/`, JSON Schemas in `schema/`, daily machine exports in `exports/`. No server: it is a Git repo that ISPs, banks, researchers and our apps consume. Read `README.md`, `CONTRIBUTING.md`, `docs/architecture.md` and the ADRs in `docs/adr/` before any change.

## Non-negotiables

1. **Every record has a public source** someone can open. No source, no record.
2. **Invent nothing**: domains, dates, brands, sources. If the source doesn't say it, the field is `null` and the doubt goes in `notes`. A case without a concrete site goes to `docs/casos-sin-dominio.md`.
3. **A false positive is the worst error.** Official brand domains are never listed; appeals come first ([ADR 0005](docs/adr/0005-apelaciones-y-falsos-positivos.md)). A legitimate case is not deleted: it becomes `false_positive` with its `appeal` block.
4. **No personal data**, of victims or anyone.
5. **Scope: phishing and malware only.**

## Data rules

- `indicator` and `domain` are raw (for machines); `indicator_defanged` and any human text (issues, PRs, docs, notes) are defanged: `hxxps://pagos-emcali[.]st` ([ADR 0004](docs/adr/0004-como-se-guardan-las-urls.md)).
- Never visit a malicious site to document it; never upload malware (SHA-256 only).
- Status is honest: `reported` when a public source points to it; `confirmed` only with official confirmation or own evidence ([ADR 0006](docs/adr/0006-fuentes-estados-y-fechas.md)).
- A new brand is created in the same change as its first case; an official domain needs a public source.
- Shared platforms (`vercel.app`, `blogspot.com`…): the indicator is the full subdomain, never the platform.
- Never edit `exports/` or `threats/INDEX.md` by hand.

## Language

See [ADR 0007](docs/adr/0007-english-for-code-and-docs.md).

- **English**: scripts, schema keys and enums, file names, comments, commits, branches, PR titles and descriptions, and every doc (`README`, `docs/`, ADRs, this file).
- **Neutral Spanish only for what people read in the data**: free-text fields of a record (`notes`, descriptions) and labels shown in exports.
- An existing Spanish doc is translated, whole, in the change that touches it.

## Workflow

- Branch prefixes `data/`, `feat/`, `fix/`, `docs/`, `chore/`. Small PRs. Conventional Commits in English, imperative.
- A change to a concept updates its doc or ADR in the same change.

## Cóndor-wide rules

From [ADR 0008](docs/adr/0008-condor-wide-working-rules.md); they apply in every Cóndor repo.

- **Honest numbers.** Every number or claim shown (README, exports, charts) comes from the data itself. No estimates or placeholders.
- **Defanged for people.** Malicious addresses in any human text are `hxxps://…[.]…`, never clickable.
- **One look.** Brand kit in `condor-web/brands/`, visual language in `condor-web/DESIGN.md`. The logo is one SVG, no tile behind it; color only with meaning.
- **See it before you hand it off.** Excel exports, README tables and charts: render them, look, fix, repeat.
- **Named processes**: long-running scripts set `setproctitle("condor-<role>")`.
- **Done**: every record validates against `schema/`, scripts run, CI is green.
