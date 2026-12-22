# Security, privacy and compliance

**Security** = keeping the whole system and its data safe from attackers and mistakes. **Privacy** = handling people's personal data fairly and only as they'd expect. **Compliance** = following the laws and standards that apply to you, and being able to prove it.
This page covers security for the **whole system and team**. Security inside the code is on the Frontend and Backend pages.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What security, privacy and compliance cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Threat modeling; B. Security requirements; C. Secure development lifecycle; D. Access control for the team; E. Secrets and keys; F. Infrastructure and cloud; G. Privacy by design; H. Laws and compliance; I. Detecting and responding) · 4. Security checks (Before every release; Before launch; Team and access; Privacy and compliance) · 5. Review questions · Sources and what's new

---

## 1. What security, privacy and compliance cover

| Area | What it includes |
|------|------------------|
| Planning | Threat modeling, security requirements, deciding how much security a project needs |
| Building safely | Secure development steps, code review, scanning, dependency control |
| Access | Who on the team can reach code, servers, databases and admin tools |
| Secrets and keys | API keys, passwords, certificates, encryption keys, rotation |
| Infrastructure | Servers, cloud accounts, networks, backups, environment separation |
| Detecting and responding | Security logs, alerts, incident response, breach notification |
| Privacy | Collecting less data, consent, user rights, data retention, privacy notices |
| Compliance | Philippine Data Privacy Act, GDPR, payment card rules, accessibility law, SOC 2 / ISO 27001 |

---

## 2. Build order — first step to last

How to build security, privacy and compliance into a project from the start. Security added at the end costs far more and misses more.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Know your data | List what personal and sensitive data you'll collect, why, and where it goes | Data inventory written | Privacy by design (Section 3G) |
| 2. Know your laws | Check which laws and standards apply (country of users, payments, industry) | List of requirements written | Laws and compliance (Section 3H) |
| 3. Set the security level | Pick the OWASP ASVS level the app must meet | Level agreed (usually L2 for apps with personal data) | Security requirements (Section 3B) |
| 4. Threat model | Draw the system and list what can go wrong and how you'll stop it | Threats and fixes written; reviewed by the team | Threat modeling (Section 3A) |
| 5. Team access | Set up accounts with MFA and least privilege for GitHub, cloud and database | Nobody shares accounts; MFA on everything | Access control for the team (Section 3D) |
| 6. Secrets | Set up a secret manager and secret scanning before writing code | No secrets in code; scanning blocks leaks | Secrets and keys (Section 3E) |
| 7. Secure development | Code review, automated security scans, dependency updates in CI | Scans run on every pull request | Secure development lifecycle (Section 3C) |
| 8. Infrastructure | Separate environments, private networks, encrypted storage, backups | Production is isolated; backups restore | Infrastructure and cloud (Section 3F) |
| 9. Logging and alerts | Record security events and alert on suspicious activity | Alerts reach a person | Detecting and responding (Section 3I) |
| 10. Privacy features | Privacy notice, consent, data export and delete, retention rules | Users can see, export and delete their data | Privacy by design (Section 3G) |
| 11. Incident plan | Write who does what if there's a breach, including the 72-hour notice | Plan written and practiced once | Detecting and responding (Section 3I) |
| 12. Pre-launch review | Go through all of Section 4 | All checks pass | All security checks (Section 4) |
| 13. Keep it up | Patch, rotate keys, review access, re-run threat model on big changes | Done on a schedule | Secure development lifecycle (Section 3C) |

**Common tools:** OWASP Threat Dragon (threat models) · GitHub Advanced Security / Dependabot / CodeQL · Semgrep · gitleaks · 1Password, Doppler, AWS Secrets Manager, Vault (secrets) · OWASP ZAP · Cloudflare (WAF, DDoS) · Sentry, Datadog, Grafana (alerts) · Vanta / Drata (compliance tracking)

---

## 3. Best practices (complete list)

### A. Threat modeling
- Threat modeling = thinking like an attacker **before** building. Answer four questions (Threat Modeling Manifesto):
  1. What are we working on? (draw the system: users, apps, databases, outside services, and how data flows)
  2. What can go wrong?
  3. What are we going to do about it?
  4. Did we do a good enough job?
- Use **STRIDE** to find what can go wrong:
  - **S**poofing — pretending to be someone else → strong login, MFA
  - **T**ampering — changing data → validation, signatures, permissions
  - **R**epudiation — denying an action → audit logs
  - **I**nformation disclosure — data leaks → encryption, access control
  - **D**enial of service — making it unavailable → rate limits, scaling
  - **E**levation of privilege — getting more access → permission checks
- For privacy threats, use **LINDDUN** (linking, identifying, data disclosure, unawareness, non-compliance…).
- Mark **trust boundaries**: every place data crosses from less trusted to more trusted (internet → API, API → database, your app → AI model).
- Fix the highest risks first (how likely × how bad).
- Update the threat model when you add a big feature, a new outside service or a new kind of data.

### B. Security requirements
- Use **OWASP ASVS 5.0** as the checklist of security requirements. It has three levels; each includes the one below:
  - **L1** — basic minimum for any app.
  - **L2** — the normal target for apps with personal or business data.
  - **L3** — highest assurance: banking, health, critical systems.
- Write security requirements into tickets like any feature ("users can only see their own invoices").
- Write **abuse cases** next to user stories: "As an attacker, I want to change the order ID to see other people's orders."
- **Secure by default:** the safest setting is the default (private, logged-out, denied).
- **Defense in depth:** several layers, so one failure doesn't expose everything.
- **Least privilege:** every person, service and key gets only the access it needs.

### C. Secure development lifecycle
- Follow a known framework: **NIST SSDF** (prepare the team, protect the code, build secure software, respond to vulnerabilities).
- Every change goes through a pull request with review; `main` is protected.
- Automated in CI: code scanning (SAST), dependency scanning, secret scanning, container scanning.
- Know what's inside your app: keep a **software bill of materials (SBOM)** for important projects.
- Patch quickly: critical vulnerabilities within days, high within weeks.
- Train the team: OWASP Top 10 basics, phishing awareness.
- Have a way for outsiders to report security bugs: a `security.txt` file or `SECURITY.md` with a contact email.
- Before big releases: dynamic scan of staging (OWASP ZAP), and a penetration test by an expert for high-risk apps.

### D. Access control for the team
- Everyone has their own account — **no shared logins**.
- **MFA on everything:** GitHub, cloud, email, domain registrar, password manager. Prefer passkeys or security keys.
- Least privilege: developers don't need production database access by default.
- Production access is temporary, approved and logged (break-glass access).
- Remove access the same day someone leaves; review all access every few months.
- Use SSO where possible so one place controls who gets in.
- Protect the domain registrar and DNS account — whoever controls the domain controls your site and email.

### E. Secrets and keys
- Secrets live in a **secret manager**, never in code, chat, tickets or spreadsheets.
- Different secrets for development, staging and production.
- **Rotate** keys on a schedule and immediately when someone leaves or a leak is suspected.
- Use short-lived credentials where possible (cloud roles, OIDC from CI) instead of long-lived keys.
- Secret scanning in CI and on GitHub; if a secret is pushed, **revoke it first**, then clean the history.
- Encryption keys are managed by a key service (cloud KMS), never stored next to the data.

### F. Infrastructure and cloud
- Separate accounts or projects for development, staging and production.
- Databases and internal services are **not reachable from the internet**; only the app can reach them.
- HTTPS everywhere, with automatic certificate renewal.
- Encrypt data at rest (disks, databases, backups, file storage).
- File storage buckets are private by default; share files with expiring signed links.
- Put a CDN/WAF (e.g., Cloudflare) in front of public sites for DDoS protection and basic attack blocking.
- Backups follow **3-2-1**: 3 copies, 2 types of storage, 1 off-site — and restores are tested.
- Infrastructure is defined as code and reviewed like code.
- Cloud billing alerts on — unexpected costs often mean a hacked account.

### G. Privacy by design
- **Collect less:** only data you truly need, for a clear purpose.
- **Know your data:** keep a list of what personal data you hold, where, why, who can see it and how long you keep it.
- **Sensitive personal data** (health, government IDs, finances, religion, etc.) gets extra protection and stricter access.
- Clear **privacy notice** in plain language: what you collect, why, who you share it with, how long you keep it, and how to contact you.
- **Consent** must be clear and freely given — no pre-ticked boxes; as easy to withdraw as to give.
- Respect **user rights:** see their data, correct it, download it, delete it, object to processing.
- **Retention:** delete or anonymize data when no longer needed; automate it.
- Mask or remove personal data in logs, analytics, error reports, test data and AI prompts.
- **Cookies:** only essential cookies without consent; ask before analytics or advertising cookies.
- Data sent to outside services (email, analytics, AI APIs) is covered by a contract and only what's needed.

### H. Laws and compliance
**Philippine Data Privacy Act of 2012 (RA 10173)** — applies when you process personal data of people in the Philippines:
- Appoint a **Data Protection Officer (DPO)**.
- Register with the National Privacy Commission (NPC) if required (NPC Circular 2022-04 — e.g., organizations with 250+ employees; check the circular for all triggers).
- Follow the principles: transparency, legitimate purpose, proportionality (collect only what's needed).
- Have organizational, physical and technical security measures.
- **Report personal data breaches to the NPC and affected people within 72 hours** of knowing about them (NPC Circular 16-03).
- Have data sharing agreements with partners when needed.

**GDPR (EU)** — applies when you offer services to people in the EU:
- Lawful basis for every use of personal data; privacy notice; user rights.
- Report breaches to the authority within **72 hours**.
- Data processing agreements with vendors; care with transfers outside the EU.
- Fines up to €20 million or 4% of global yearly revenue.

**Other rules you may meet:**
- **PCI DSS** (card payments): never store card numbers yourself — use Stripe/PayMongo hosted checkout so card data never touches your servers.
- **Accessibility laws** (e.g., European Accessibility Act): see the Frontend page.
- **Open-source licenses:** check the license of every dependency. MIT, Apache 2.0 and BSD are safe for most products; GPL/AGPL can require you to publish your own code if you distribute it (AGPL even when run as a web service). Use a license scanner in CI and keep a list (your SBOM helps).
- **SOC 2** and **ISO 27001**: security certifications business customers often ask for. They check that you have security policies and actually follow them (details: Enterprise page).
- Keep **proof**: policies, access reviews, scan results, training records, incident reports — compliance means being able to show it.

### I. Detecting and responding
- Log security events: logins, failed logins, permission changes, admin actions, data exports, key use.
- Logs are protected from changes, kept for an agreed time, and don't contain passwords or full personal data.
- Alerts for suspicious activity: many failed logins, logins from new countries, large data exports, spikes in errors or costs.
- **Incident response plan** — who does what:
  1. **Detect** and confirm the incident.
  2. **Contain:** stop the damage (revoke keys, block accounts, take systems offline).
  3. **Investigate:** what happened, what data, how many people.
  4. **Notify:** NPC/authorities and affected people within 72 hours if personal data is at risk.
  5. **Recover:** fix the cause, restore from backups.
  6. **Learn:** write a blameless post-mortem and fix the process.
- Practice the plan at least once a year (a tabletop exercise).
- Keep an up-to-date contact list: team, hosting provider, lawyer, NPC.

---

## 4. Security checks

### Before every release
- Code reviewed and all CI security scans pass (SAST, dependencies, secrets).
- No high or critical vulnerabilities left open.
- New features checked against the threat model; new data checked against the data inventory.
- App-level checks done: see Section 4 on the Frontend and Backend pages.

### Before launch
- Threat model done and top risks fixed.
- OWASP ASVS checklist met for the chosen level.
- Dynamic scan of staging (OWASP ZAP); penetration test for high-risk apps.
- Production isolated: private database, no debug mode, no default passwords, HTTPS, security headers.
- Backups on and a restore tested.
- Security logging and alerts working.
- `security.txt` or a security contact published.

### Team and access
- MFA on for every account (GitHub, cloud, email, registrar, password manager).
- No shared accounts; production access limited and logged.
- Leavers removed; access reviewed in the last 3 months.
- Secrets in a secret manager and rotated on schedule.

### Privacy and compliance
- Data inventory up to date.
- Privacy notice published and accurate; cookie consent works.
- Users can see, download and delete their data.
- Retention rules applied; old data deleted automatically.
- DPO appointed; NPC registration done if required.
- Contracts in place with vendors that handle personal data.
- Incident response plan written, with the 72-hour breach notice steps.

---

## 5. Review questions

<details><summary>1. What are the four threat modeling questions?</summary>What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?</details>
<details><summary>2. What does STRIDE stand for?</summary>Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.</details>
<details><summary>3. Which OWASP ASVS level should a normal app with personal data target?</summary>Level 2. L1 is the basic minimum; L3 is for banking, health and critical systems.</details>
<details><summary>4. How fast must a personal data breach be reported under the Philippine Data Privacy Act?</summary>Within 72 hours of knowing about it, to the NPC and to affected people (NPC Circular 16-03).</details>
<details><summary>5. What is a trust boundary?</summary>A place where data crosses from a less trusted area to a more trusted one (internet → API, app → database). Every boundary needs checks.</details>
<details><summary>6. Someone pushed an API key to GitHub. What's the first thing to do?</summary>Revoke and replace the key immediately. Cleaning the Git history comes after — assume it's already been copied.</details>
<details><summary>7. What does least privilege mean?</summary>Every person, service and key gets only the access it needs, and nothing more.</details>
<details><summary>8. What is the 3-2-1 backup rule?</summary>3 copies of the data, on 2 types of storage, with 1 copy off-site. And test restoring.</details>
<details><summary>9. How do you avoid most PCI DSS work when taking card payments?</summary>Use a hosted checkout (Stripe, PayMongo) so card numbers never touch your servers.</details>
<details><summary>10. Name four rights users have over their personal data.</summary>See it, correct it, download it, delete it (also: object to processing, withdraw consent).</details>
<details><summary>11. What are the six steps of incident response?</summary>Detect, contain, investigate, notify, recover, learn.</details>
<details><summary>12. What's the difference between STRIDE and LINDDUN?</summary>STRIDE finds security threats; LINDDUN finds privacy threats.</details>
<details><summary>13. What does NIST SSDF cover?</summary>Secure software development: prepare the team, protect the code, build secure software, and respond to vulnerabilities.</details>
<details><summary>14. Which open-source licenses need extra care?</summary>GPL and AGPL: they can require you to publish your own code (AGPL even for web services). MIT, Apache 2.0 and BSD are usually safe.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [Threat Modeling Manifesto](https://threatmodelingmanifesto.org/) | 2020 | The four questions every threat model answers |
| [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) | Current | How to run a threat model; STRIDE and other methods |
| [OWASP ASVS](https://github.com/OWASP/ASVS) | 5.0 (May 2025) | About 350 requirements in 17 chapters, three levels (L1–L3) |
| [NIST SSDF (SP 800-218)](https://csrc.nist.gov/projects/ssdf) | v1.1 (2022); v1.2 draft Dec 2025 | Secure development practices; SP 800-218A adds AI-specific practices |
| [Philippine Data Privacy Act](https://privacy.gov.ph/) | RA 10173 + NPC circulars | 72-hour breach notice (Circular 16-03); DPO and registration (Circular 2022-04); 2026 advisory on breach notification system |
| [GDPR](https://gdpr-info.eu/) | In force since 2018 | 72-hour breach notice; fines up to 4% of revenue |

More reading:
- [NPC Circular 16-03 — Personal Data Breach Management](https://privacy.gov.ph/?p=553)
- [Baker McKenzie — Philippines breach notification and security requirements](https://resourcehub.bakermckenzie.com/en/resources/global-data-and-cyber-handbook/asia-pacific/philippines/topics/security-requirements-and-breach-notification)
- [MDN — Threat modeling frameworks](https://developer.mozilla.org/en-US/docs/Web/Security/Threat_modeling/Frameworks)
- [OWASP Developer Guide — ASVS](https://devguide.owasp.org/03-requirements/05-asvs)
- [CISA — NIST SSDF](https://www.cisa.gov/resources-tools/resources/nist-sp-800-218-secure-software-development-framework-v11-recommendations-mitigating-risk-software)
