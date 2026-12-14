# 0004 · How URLs are stored: raw for machines, defanged for people

- **Status:** Proposed
- **Date:** 2026-12-07

## Context

A file with live malicious links becomes a risk: someone clicks, a chat client turns them into links, or a mail scanner flags them. But a blocker needs the exact value.

## Decision

Every record stores both, derived from each other:

- `indicator`: the **raw** domain or URL, in lowercase, without wildcards, in punycode if internationalized. It is the only field machines use.
- `indicator_defanged`: the same value defanged (`hxxps://sitio[.]com/ruta`, dots as `[.]`). It is the one shown to people in README, issues, PRs and documents.
- `domain`: the site to block in DNS: the domain itself or, if the indicator is a URL, its host (`https://mybank.toc.com.ec/login` → `mybank.toc.com.ec`). **Every record has one**: without a concrete site there is no record. `exports/domains.txt` comes from here.
- `indicator_kind`: `domain` blocks the domain and its subdomains; `url` only that path. `domain` is preferred when the source names a domain, and `url` only when the source shows the path.
- No query strings or victim identifiers: personal data is never stored.
- What the source writes is what gets recorded. If the source gives it defanged, it is re-armed by removing `[.]` without adding or changing anything else.
- On a domain of a legitimate platform (`vercel.app`, `replit.app`, `blogspot.com`) the indicator is the full subdomain and a warning goes in `notes`: the platform is never blocked.

## Rejected alternatives

- **Only the defanged version:** it forces every consumer to re-arm it and to keep its own rule.
- **Only the raw one:** unsafe for human reading.
- **A hash of the domain:** hashes are for the apps ([ADR 0005 of condor-apps](https://github.com/proyecto-condor/condor-apps/blob/main/docs/adr/0005-anonymous-signals.md)), but the open database is public and verifiable.

## Consequences

- Validation must check that `indicator_defanged` matches `indicator` and that `domain` is the host of `indicator`.
- Cases without a concrete domain or URL are not records: they go to [`docs/cases-without-domain.md`](../cases-without-domain.md).
- The YAML files contain real malicious domains as text: do not open them in a browser or turn them into links.
