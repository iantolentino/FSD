# Project sizing

How the FSD skill decides what a project needs **now**, what it needs **next**, and what it should **not** build yet.
Used by `audit` and `review`, and when building something new. The stages are FSD's own working model, not an official standard.

**Contents:** 1. Find the stage · 2. Find the risk level · 3. What each stage needs · 4. How to label missing parts · 5. Signs of overbuilding

---

## 1. Find the stage

Pick the stage from **how the project is used**, not from how much code it has.

| Stage | Who uses it | Signals in the project |
|-------|-------------|------------------------|
| **Small tool** | One person or a few, on their own computer; also a small library | Finished and useful, nothing deployed, no accounts |
| **Prototype** | Nobody real; it tests an idea | Local only, sample data, no deployment, "demo" or "poc" in the docs |
| **MVP** | First real users | Deployed, real sign-ups, one environment, one or two developers |
| **Growth** | Many users or paying customers; people rely on it daily | Payments, several developers, CI, background jobs, support requests |
| **Enterprise** | Companies with contracts, security reviews or regulators | Organizations/tenants, SSO, SLA, audit log, compliance documents |

**Rules**
- **Decide from the project itself** and show the evidence; don't ask first (see AUDIT.md, "Project profile"). Code can't show the number of users, contracts or plans, so the user can correct the guess.
- One signal isn't enough to move up a stage; look for at least two. Daily use by a small team alone is still an **MVP**.
- If signals disagree, choose the lower stage for features and name what points higher. Example: a booking app run by one person for a few local clinics is an **MVP**, even with paying customers; it becomes Growth when more developers join or an outage costs real money.
- A **small tool** isn't a step towards the other stages. Judge only what it promises.
- An internal tool counts by how much the company depends on it, not by its number of users.

---

## 2. Find the risk level

Risk is separate from stage. A tiny app with health records is small **and** high risk.

| Risk | The project has | Effect |
|------|-----------------|--------|
| **High** | Health, financial, government ID, children's or location-tracking data; holds or moves money itself, or approves payments; controls physical things; an AI agent that acts by itself on real systems | Use the security, privacy, backup, audit log and testing rows from **one stage higher**; aim for ASVS Level 2, or Level 3 where failure is severe |
| **Normal** | Accounts, emails, home addresses, ordinary business data, or a shop that pays through a hosted checkout | Use the stage as it is; ASVS Level 2 for personal data |
| **Low** | No accounts, no personal data, public content only | Skip login, privacy and permission rows that don't apply |

Higher risk never adds scaling, SSO or multi-region work. It only raises protection. An Enterprise project is already at the top stage, so high risk there means stricter proof: every ENTERPRISE.md security check, tested.

Taking payments is always worth a close look, at any risk level: payment confirmed by the provider on the server, amounts checked, repeats ignored, and tests.

---

## 3. What each stage needs

From Prototype up, each stage includes everything before it. Skip rows that don't apply (no payments → no payment rows).

### Always, at every stage
- No secrets in code or Git; no known way to run someone else's code or query.
- No real personal data in demos, tests or AI prompts without a reason.
- Code runs from the README steps. Dependencies are real, maintained and locked to versions.
- Permission checks on the server wherever there are accounts.

### Small tool
- Does what the README says, with clear errors and tests on the main behavior.
- No CI, monitoring, login or hosting needed. Add CI when others contribute or it's published.

### Prototype
- One clear question it should answer, and a date to decide: throw away or rebuild.
- Marked as a prototype. Not reachable by the public if it has weak security.
- Mock data is fine **when it's clearly labeled**.

### MVP

| Area | Needed |
|------|--------|
| Security | Proven login service or library, permission check on every record, input validation, rate limits on login, HTTPS, security headers |
| Data | Migrations, constraints, automatic backups, **one tested restore** |
| Versions | Language, framework, database and server still get security updates |
| Testing | Tests on the flows that would hurt most: login, permissions, payments, main action |
| Delivery | CI runs lint, types and tests; a repeatable deploy; a way to roll back |
| Running it | Error tracking, uptime check, basic logs without personal data |
| Interface | Works on phones and keyboards; loading, empty and error states |
| Legal | Privacy notice, account deletion, consent where needed |
| Shape | One app (monolith), one database, managed hosting |

### Growth

| Area | Needed |
|------|--------|
| Delivery | Staging like production, pull request reviews, step-by-step releases, migrations with no downtime |
| Running it | Metrics, traces, SLOs, useful alerts, on-call owner, runbooks, incident reviews |
| Speed | Load test at expected peak, slow query review, indexes, pagination everywhere |
| Scale | Stateless servers, background queue; caching and read replicas **only where measured** |
| Failure | Timeouts, limited retries, idempotent payments and jobs, plan for each outside service going down |
| Security | Threat model, dependency and code scanning in CI, secret rotation, MFA for the team, access reviews |
| Data | Retention rules, data export, audit log for admin actions |
| Team | Architecture decisions written down, code owners, at least two people who can deploy |
| Cost | Budget alerts, cost per customer or feature known |

### Enterprise
Follow **ENTERPRISE.md**: customer separation, SSO and SCIM, roles and support access, customer audit logs, SLA and disaster recovery, change control, data location, and proof for audits.

---

## 4. How to label missing parts

Compare the project with its stage and its risk level.

| Label | Use it when | What to say |
|-------|-------------|-------------|
| **Needed now** | The current stage (after the risk adjustment) requires it | What can go wrong today, and the smallest fix |
| **Needed before [next stage]** | Only the next stage requires it. List the few that matter most | The event that triggers it, e.g., "before the first company customer" |
| **Not needed yet** | It would add cost without solving a current problem | Why it can wait, and the sign that it's time |

**Decide early exception:** some parts are cheap now and very expensive later. Mention them one stage ahead as a **decision**, not a build task: organization ID on business data, stable IDs, UTC times, audit events for important actions, API versioning, and where data is stored.

A missing part never lowers the severity of a real security hole. A leaked key is Critical in a prototype too.

---

## 5. Signs of overbuilding

Report these too. Too much is also a problem.

- Microservices, Kubernetes or an event bus for one small team and one product.
- Many regions, sharding or a cache with no measurement showing the need.
- Interfaces, factories or settings with only one use.
- Custom login, payments, queue or design system where a proven one fits.
- SSO, SCIM or custom roles with no company customer asking.
- Several tools doing the same job.

Suggest the simpler option, and say what would justify the bigger one later.
