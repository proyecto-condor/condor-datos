# Security policy

Cóndor protects people who know nothing about cybersecurity. A failure on our side does not only affect us: it can expose the people who trust the app. That is why we take every report seriously.

## 🔐 How to report a vulnerability

**Do not open a public issue, and do not comment on it in a PR or on social media.**

Report it privately from GitHub:

👉 **[Report a vulnerability](https://github.com/proyecto-condor/condor-datos/security/advisories/new)**
(**Security** tab → **Report a vulnerability**)

Include, if you can:

- What is affected (schemas, validation, exports, publishing flow, a specific record).
- Steps to reproduce it and the impact you imagine.
- Version, commit or date when you saw it.
- A minimal proof of concept. **No real malware**: use `SHA-256` hashes and defanged URLs (`hxxps://ejemplo[.]com`).

## ⏱️ What you can expect

| Stage | Time frame |
|---|---|
| We confirm we received your report | 72 hours |
| Initial assessment and severity | 7 days |
| Fix for critical flaws | As soon as possible, 30 days at most |
| Coordinated public disclosure | Up to 90 days, agreed with you |

We work in our spare time: if something takes longer, we will tell you. We will keep you posted in the same report.

## 🎯 What matters most to us

Given the nature of the project, these flaws are **top priority**:

- **List poisoning**: getting the database to include legitimate sites (an official brand domain, a whole platform) or to stop including malicious sites.
- **Tampering with the exports**: `exports/` publishing something different from what `threats/` and `brands/` say, or someone modifying it without review.
- **Personal data leaks**: any victim data, an email, a number or an identifier inside a record, an evidence field or the history.
- **Malware or live links**: a binary, a screenshot with data or a non-defanged URL where it does not belong.
- **Abuse of the appeals or reporting flow**: using the database to harm a legitimate business.
- **Infrastructure compromise**: write permissions, CI, keys or credentials.

## ✅ Good-faith research

If you research in good faith and follow this policy, we will take no action against you and we will thank you publicly (if you want). In return we ask you to:

- Not access, modify or delete other people's data.
- Not carry out denial-of-service attacks or tests that degrade the service.
- Not use social engineering against the team, partners or users.
- Test only against your own accounts, devices or a local environment.
- Give us a reasonable time to fix it before publishing.

## ℹ️ This is not a Cóndor vulnerability

| Case | Where it goes |
|---|---|
| You found a **phishing site** or a **malicious download** | [Public issue](https://github.com/proyecto-condor/condor-datos/issues/new?template=nuevo-caso.yml) with the URL defanged |
| A **legitimate site** ended up in the database | Issue with the `Falso positivo` template (label `falso-positivo`) |
| You were **scammed** | Report it to the authority in your country (in Colombia, the Fiscalía or the Police's CAI Virtual) and contact your bank immediately |

## 🏅 Recognition

We have no cash bounty program: nobody makes money from this project. We do credit those who report responsibly in the release notes of the version that fixes the flaw.

## 📦 Supported versions

This repository has no versions: only the `main` branch and the exports generated from it are supported.
