# 0006 · Sources, statuses and dates of a record

- **Status:** Proposed
- **Date:** 2026-12-07

## Context

The first batch comes from public sources (official alerts, CSIRTs, press, security-vendor research and community databases), not from our analyzer. We need to make clear how much backing each record has.

## Decision

- **Mandatory source:** `sources` has at least one entry that was actually read, with `url`, `publisher`, `date` and `kind`.
- **Source types (`kind`):** `news`, `official_alert`, `csirt`, `community_db` and `vendor_research` (a technical report from a security vendor with indicators). The last one is added to the four foreseen in the SPEC because it is the most common and is neither press nor an official alert.
- **Statuses:**
  - `reported`: a public source points to it. It is the default value.
  - `confirmed`: confirmed by an official source (the impersonated brand, a CSIRT or an authority) or verified by us with our own evidence.
  - `down`: it stopped responding.
  - `false_positive`: it was legitimate ([ADR 0005](0005-appeals-and-false-positives.md)).
- **`first_seen`:** the earliest date we know of from a public source. If the source only gives its publication date, that is the one. It is not the domain registration date.
- **`verification`:** says who verified and how ("official CSIRT alert", "automatic verdict from urlquery", "reading of the article; the site was not visited"). A verification that did not happen is never claimed.
- **`reported_at`:** the publication date of the main source (`sources[0]`). This way both are visible: when the site appeared (`first_seen`) and when it was published (`reported_at`).
- **Context data for each case:** `brand_name` (impersonated company) and `sector`; `channel` (`sms`, `whatsapp`, `email`, `social_media`, `search_ads`, `web`, `unknown`); `lure` (the hook in one line); `data_targeted` (`credentials`, `card`, `otp`, `personal_id`, `bank_data`, `bank_transfer`, `app_install`); `infrastructure` (`ip`, `hosting`, `registrar`, `tld`, `created_at`, only if a source states it); `campaign` and `actor` (only if a source names them).
- **Golden rule for context data:** if the source does not say it, the field is `null` (or `unknown` in `channel`) and the doubt is explained in `notes`. It is never deduced from a domain name or filled in from memory. The only calculated field is `tld`, which comes from the domain itself.
- **Out of scope:** a source without a concrete domain does not generate a record; it goes to `docs/cases-without-domain.md`.

## Rejected alternatives

- **Marking everything as `confirmed`:** it gives a false sense of certainty to whoever blocks.
- **Requiring two sources:** it leaves out real cases that only an official alert documents.

## Consequences

- Whoever consumes the database decides which statuses to block (recommended: `confirmed` always; `reported` if they accept the risk).
- The `down` and `false_positive` statuses are updated over time; source dates may become old. An old record does not imply it is still active.
