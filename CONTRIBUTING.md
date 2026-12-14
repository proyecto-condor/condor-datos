# Project rules

Thank you for joining **Proyecto Cóndor**. This database will be used by internet providers, banks and apps to block sites: a mistake on our side can leave someone without access to their bank or without protection. These rules exist to deserve that trust.

> If a rule gets in your way or makes no sense, open an issue and let's discuss it. What is not acceptable is skipping it.

---

## 🧭 The golden rules

1. **Every piece of data has a public source.** A record without at least one source that someone can open and read does not get in.
2. **Invent nothing.** No domains, no dates, no brands, no sources. If the source does not say something, the field is `null` and the doubt goes in `notes`. If there is no concrete site, the case goes to [`docs/cases-without-domain.md`](docs/cases-without-domain.md), not to `threats/`.
3. **A false positive is the worst error.** A brand's official domains are never blocked. Appeals are handled before everything else ([ADR 0005](docs/adr/0005-appeals-and-false-positives.md)).
4. **Zero personal data.** Neither of victims nor of anyone: no emails, no numbers, no query strings with identifiers.
5. **Focus: phishing and malware.** No disinformation, no spam, no "while we're at it".

---

## 🧪 Data rules

- **Defang URLs** in issues, PRs and documents: `hxxps://pagos-acueducto-bogota[.]com/login`. In the YAML, `indicator` and `domain` are not defanged (they are for machines) and `indicator_defanged` is defanged ([ADR 0004](docs/adr/0004-how-urls-are-stored.md)).
- **Do not visit the malicious site** to document it. Document from the sources.
- **Never upload malware**, neither as a file nor as an attachment. Only its `SHA-256` hash.
- **Screenshots**: only if they come from the source and its license allows it.
- **One file per threat** in `threats/<country>/<brand>/<id>.yaml`, validated against [`schema/`](schema/) ([ADR 0001](docs/adr/0001-yaml-as-source-format.md), [ADR 0002](docs/adr/0002-folder-structure.md)).
- **Honest status**: `reported` if a public source points to it; `confirmed` only with official confirmation (the brand, a CSIRT or an authority) or your own evidence. The `verification` field says who verified and how, and never claims something that did not happen ([ADR 0006](docs/adr/0006-sources-statuses-and-dates.md)).
- **Brand**: if the brand does not exist in `brands/`, create it in the same PR. An official domain is only added with a public source.
- **Shared platforms** (`vercel.app`, `duckdns.org`, `blogspot.com`…): the indicator is the full subdomain. Never the platform.
- **Do not modify `exports/` by hand**: the `condor-backend` job generates it. Neither `threats/INDEX.md`.
- **If a case turns out to be legitimate**, do not delete it: change it to `false_positive` with the `appeal` block.

---

## 🛠️ How we work

### 1. Everything starts in an issue

- Before changing something big (schema, structure, rules), **search for or open an issue** and ask to be assigned.
- For a new case, an issue with the [Report a site](../../issues/new?template=nuevo-caso.yml) template is enough, or a direct PR with a file.
- If you have gone more than a week without progress, comment: releasing a task is also helping.

### 2. Branches

- `main` is protected: **nobody pushes directly**. The only exception: the project maintainer ([@judare](https://github.com/judare)).
- Create your branch from `main` with a clear prefix:

| Prefix | What for |
|---|---|
| `data/` | New or corrected cases or brands |
| `feat/` | New functionality (validation, schemas) |
| `fix/` | Fixing an error |
| `docs/` | Documentation |
| `chore/` | CI, configuration |

Example: `data/acueducto-bogota-dominios-st`

### 3. Commits

[Conventional Commits](https://www.conventionalcommits.org/) format, in English and in the imperative, as in the rest of the Cóndor repositories:

```
feat: add Nequi phishing domains from EcuCERT alert
fix: mark example.com as false positive
docs: explain appeal process
```

For data, the type is `feat` if you add cases, `fix` if you correct, `docs` if you change documentation.

### 4. Pull requests

- **Small.** A PR with a few cases from the same source is reviewed in minutes.
- Link the issue in the description: `Closes #12`.
- Explain **which** source you used and **how** you verified each piece of data. Paste the source links.
- **At least 1 approval** is needed from [`@proyecto-condor/aprobadores`](https://github.com/orgs/proyecto-condor/teams/aprobadores) (see `CODEOWNERS`). The author does not count. The only exception: [@judare](https://github.com/judare), as maintainer, can merge without approval.
- Validation (when it exists) must be green.
- It is merged with **squash merge**; the PR title becomes the commit message, so write it in Conventional Commits format.
- Reviewing is as valuable as contributing: if you have time, review someone else's PR. When reviewing, open the source and check that it says what the record claims.

### 5. Language

Per [ADR 0007](docs/adr/0007-english-for-code-and-docs.md):

| What | Language |
|---|---|
| Code, docs, issues, PRs, commits, field names and values (`status`, `channel`…), identifiers | English |
| Free-text fields of the records that people read (`lure`, `evidence`, `notes`) | Neutral Spanish |

---

## 🚫 What we do not accept

- Cases without a public source, or with sources you did not open.
- Domains that are invented, guessed from a name or "tested" by visiting the site.
- Personal data, malware or live links.
- Blocking a brand's official domains or whole platforms.
- Content copied without a license compatible with MIT: we cite facts and links, we do not copy articles.
- Big changes without a previously discussed issue.

---

## 🤝 Community conduct

- Always respect. Criticize the data, not the person.
- Zero tolerance for harassment, discrimination or personal attacks.
- There are people here with many levels of experience: "basic" questions are welcome.
- Maintainers may edit, close or lock anything that breaks these rules.

---

## 🔐 Found a vulnerability?

Do not open a public issue. Follow [SECURITY.md](SECURITY.md).

By contributing, you agree that your contribution is published under the [MIT license](LICENSE).
