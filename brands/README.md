# `brands/` · Impersonated brands

One file per brand, entity or program that criminals impersonate: `brands/<slug>.yaml` ([schema](../schema/brand.schema.json)).

What it is for:

- **Protecting the legitimate.** `official_domains` is the list of what is **never** blocked. It is the first defense against false positives.
- **Knowing whom to notify.** `security_contact` is the security contact the brand publishes, if any. It is never invented or taken from non-public sources.
- **Giving the brand a stable name.** The `slug` (kebab-case, e.g. `acueducto-bogota`) is the same one `threats/` and `condor-backend` use.

## Rules

1. An official domain only gets in with a public source (the brand, an authority or a news outlet quoting the brand). If there is none, `official_domains: []`.
2. A new brand is created in the same PR as its first threat.
3. Changing a `slug` is a breaking change: it is avoided; if unavoidable, an ADR.
