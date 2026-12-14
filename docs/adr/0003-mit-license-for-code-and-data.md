# 0003 · MIT for code and for data

- **Status:** Proposed
- **Date:** 2026-12-07

## Context

Any internet provider, bank or researcher must be able to use the database without legal friction, and the other Cóndor repositories are already MIT. The data are facts (a domain, a date, a link to a source) with short descriptions written by us.

## Decision

The whole repository, code and data, is offered under **MIT** with a single `LICENSE`. We do not use CC BY 4.0 separately. What we cite from third parties (articles, reports) is not copied: only the facts and the link; the rights remain with their authors.

## Rejected alternatives

- **CC BY 4.0 for the data:** it is the "right" license for data with authorship, but it forces us to explain two regimes, and a DNS blocker that integrates the list would have to meet attribution with a different text from the rest of the project. MIT also requires keeping the copyright notice, which covers the same thing.
- **CC0:** it removes even the authorship notice; we prefer that the project be recognized.
- **A license that forbids commercial use:** the goal is for banks and operators to block these threats; we do not want to slow them down.

## Consequences

- One license to explain and verify.
- Content under an incompatible license cannot be added (screenshots or texts copied without permission). Screenshots only if the source allows it.
- If a partner needs CC BY by policy, it can be reconsidered with a new ADR.
