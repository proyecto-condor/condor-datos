# 0005 · Appeals and false positives

- **Status:** Proposed
- **Date:** 2026-12-07

## Context

Blocking a legitimate business is the worst possible error. The database is public and third parties use it: a false positive must be corrected quickly and visibly.

## Decision

- **How to appeal:** anyone opens an issue with the `Falso positivo` template (label `falso-positivo`) with the domain, who owns it and how to verify it. The backend form route is also accepted when it exists (`app/threats/(appeals)`).
- **Priority:** it takes priority over any other work. Goal: first response within 72 hours.
- **How it is resolved:** it is checked against `brands/` (official domains), the original source and the domain registration. If it was legitimate: `status: false_positive`, plus the `appeal` block with the link to the issue and the resolution. If it is kept, we reply with the evidence.
- **What happens to the record:** it is not deleted. It stays as `false_positive` for traceability and **leaves the block lists in the same export**.
- **Prevention:** a domain in `official_domains` can never be an `indicator` (nor its subdomains), and shared platforms are recorded by subdomain ([ADR 0004](0004-how-urls-are-stored.md)). CI validation checks it.
- **Who resolves:** an approver (`CODEOWNERS`) other than whoever created the record.

## Rejected alternatives

- **Deleting the record:** it loses the history and leaves consumers not knowing there was an error.
- **Appealing by private email:** it leaves no public trace and imposes no deadline.

## Consequences

- Consumers must treat `false_positive` as "remove from the list" as soon as they see it.
- Response time needs to be measured and published once there is volume.
