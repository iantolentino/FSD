# Enterprise readiness

**Enterprise-ready** = a big company can buy your product, connect it to its own systems, check that it's safe, and depend on it every day.
Most of the work is about four promises: each customer's data stays separate, their IT team stays in control, everything important is recorded, and the service comes back when something breaks.
Read this when your customers are companies, or when a contract, audit or security questionnaire is coming. Smaller projects don't need most of it yet.

**Contents:** 1. What enterprise readiness covers · 2. Build order — first step to last · 3. Best practices (complete list) (A. Separating customers; B. Single sign-on and user lifecycle; C. Roles and support access; D. Audit logs for customers; E. Reliability and disaster recovery; F. Change control and releases; G. Data location and control; H. Proof and audits) · 4. Security checks (Customer separation; Identity and access; Evidence and recovery) · 5. Review questions · Sources and what's new

---

## 1. What enterprise readiness covers

| Area | What it includes |
|------|------------------|
| Customer accounts | Organizations, members, many customers in one system (multi-tenancy) |
| Identity | Single sign-on (SSO), automatic user add/remove (SCIM), MFA rules per customer |
| Permissions | Custom roles, customer admins, support staff access |
| Audit logs | Records that customers can view, search and export |
| Reliability promises | SLAs, disaster recovery, status page |
| Change control | Approvals, traceable releases, notice before breaking changes |
| Data control | Data location, export, deletion, legal hold, customer-managed keys |
| Proof | SOC 2, ISO 27001, security questionnaires, penetration test reports |

---

## 2. Build order — first step to last

The first three steps are very expensive to add later, so decide them early even if you build the rest only when a customer needs it.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Organizations | Model customers as organizations; users join one or more | Every business record belongs to one organization | Separating customers (Section 3A) |
| 2. Isolation | Choose shared, separate or mixed, and enforce it in the database | A test proves customer A can't reach customer B's data | Separating customers (Section 3A) |
| 3. Audit log | Record important actions from the start | Who, what, when, where and which organization are stored | Audit logs for customers (Section 3D) |
| 4. Roles | Permissions grouped into roles, per organization | Same user can have different roles in two organizations | Roles and support access (Section 3C) |
| 5. SSO | SAML and OIDC, set up per organization | A test customer logs in through their own identity provider | Single sign-on and user lifecycle (Section 3B) |
| 6. SCIM | Customer's directory adds, changes and removes users | Removing a user there ends their access here | Single sign-on and user lifecycle (Section 3B) |
| 7. Recovery | Set recovery targets per system and practice | A full recovery drill met the targets | Reliability and disaster recovery (Section 3E) |
| 8. Change control | Every production change is approved and traceable | You can show who approved any release | Change control and releases (Section 3F) |
| 9. Data control | Export, deletion and location rules | Customer can get all their data out, and you can prove deletion | Data location and control (Section 3G) |
| 10. Proof | Collect evidence automatically; get audited when customers ask | Security questionnaire answered from ready documents | Proof and audits (Section 3H) |
| 11. Security check | Go through the checks below | All pass | All security checks (Section 4) |

**Common tools:** WorkOS, Auth0, Keycloak, Microsoft Entra ID, Okta (SSO/SCIM) · PostgreSQL row-level security · OpenFGA, Cedar (permissions) · Vanta, Drata (evidence) · Sigstore (signed builds) · Statuspage, Instatus (status pages)

---

## 3. Best practices (complete list)

### A. Separating customers
- A **tenant** is one customer organization. **Multi-tenancy** means many tenants use the same system without seeing each other.
- Three ways to separate them:

| Model | How it works | Good for | Cost |
|-------|--------------|----------|------|
| **Pool** (shared) | Everyone in the same tables, with an `organization_id` column | Most products, many small customers | Lowest; isolation depends on your code and database rules |
| **Bridge** (mixed) | Some parts shared, some separate (e.g., own schema or database) | A few customers with special needs | Medium |
| **Silo** (separate) | Own database or whole environment per customer | Strict contracts, regulated data, very large customers | Highest; more to deploy and update |

- Start with pool unless a contract or law says otherwise, and keep a path to move one big customer out.
- Take the organization from the **logged-in session on the server**, never from a value the browser sends without checking membership.
- Enforce it in **two layers**: in application code and in the database (e.g., PostgreSQL row-level security), so one forgotten filter doesn't leak data.
- PostgreSQL row-level security doesn't apply to superusers or, by default, the table owner. The app must connect as a different, limited role.
- Carry the organization everywhere: caches, file paths, search indexes, queues, background jobs, logs, exports and AI/vector search.
- Unique rules are usually per organization (`organization_id` + `invoice_number`), and indexes usually start with `organization_id`.
- Stop **noisy neighbors** (one customer slowing everyone): limits per organization for requests, jobs, storage and long queries.

### B. Single sign-on and user lifecycle
- **SSO** lets employees log in with their company account. Support **SAML 2.0 and OIDC**; customers use different ones.
- Settings are **per organization**: each customer has its own identity provider, certificates and role mapping.
- **Verify the email domain** (DNS record) before a customer can claim it, and don't link accounts by email alone.
- Use a well-known library or service for SAML. Its signature checks are easy to get wrong.
- Let customer admins **require SSO** and turn off password login, with a safe emergency account.
- Warn before SAML certificates expire; an expired one locks out the whole company.
- **SCIM** is the standard for the customer's directory to create, update and deactivate users automatically.
- Deactivating a user ends their **sessions and API tokens too**, right away. Deactivate first; delete later under the retention rules.
- Sync groups to roles, so a job change also changes permissions.

### C. Roles and support access
- Check **permissions** in code (`invoice.approve`), and group them into roles. Don't check role names all over the code.
- Offer good default roles first; add customer-made roles when customers ask.
- Roles are **per organization**: an admin in one is not an admin in another.
- Always keep at least one owner, and stop people from giving themselves more access.
- **Separation of duties** for risky work: the person who creates a payment can't also approve it.
- Ask for login again (**step-up**) before exports, billing changes and permission changes.
- **Support access** (your staff viewing as a customer): needs a reason, a time limit, a visible banner and an audit record. Read-only by default, ideally with the customer's approval.
- Customers get **service accounts** for integrations, with limited scopes and an expiry, not shared personal keys.

### D. Audit logs for customers
- Record: logins, permission changes, data exports, deletions, setting changes, API key use, support access and actions by AI agents.
- Each entry has: who, which organization, what action, on what, when (UTC), from where, and the result.
- **Append-only:** nobody edits or deletes entries, including your own admins.
- Write the entry in the same transaction as the change (or use an outbox), so a change can't happen without its record.
- Customer admins can **view, filter and export** their own organization's log, and send it to their security tools (SIEM).
- Never store passwords, tokens or full personal records in the log.
- Agree on how long entries are kept; contracts often name a period.
- Audit logs are not debug logs. Keep them separate.

### E. Reliability and disaster recovery
- An **SLA** is the uptime you promise in a contract; an **SLO** is your stricter internal target. Never promise more than you measure.
- Know what the promise means: 99.9% allows about 43 minutes down in a 30-day month; 99.99% allows about 4 minutes.
- Your uptime can't be better than the services you fully depend on.
- Set recovery targets (RPO and RTO, see System design) **for each system by business impact**, not one number for everything.
- Choose the cheapest recovery plan that meets the target:

| Plan | How it works | Recovery | Cost |
|------|--------------|----------|------|
| **Backup and restore** | Rebuild from backups and code | Hours | Lowest |
| **Pilot light** | Data copied live; app servers off until needed | Tens of minutes | Low |
| **Warm standby** | A small running copy, scaled up when needed | Minutes | Medium |
| **Active/active** | Two or more places serve users all the time | Near zero | Highest |

- Copies are not backups: a bad delete is copied too. Keep point-in-time backups as well.
- Run a **recovery drill** at least once a year: restore for real, time it, write down what broke.
- Run small **failure tests** (game days): turn off a dependency in staging and see what happens.
- Critical systems have a 24/7 on-call rota and an escalation path.
- Have a public **status page** hosted away from your own system, and tell customers early.

### F. Change control and releases
- Every production change goes through a pull request with approval from someone else and passing checks. Nobody edits production by hand.
- You can trace any release: ticket → pull request → approval → build → deploy.
- Have an **emergency path** for urgent fixes: faster, but still recorded and reviewed afterwards.
- **Signed builds and provenance** (SLSA) prove which code and which build system made a release.
- Give each release an **SBOM** (list of everything inside it); some customers ask for it.
- Roll out in steps, starting with a small group of customers, and stop on errors.
- Breaking API changes get a new version, written notice and enough time to move. Contracts often set the notice period.
- Offer a **sandbox** so customers can test integrations without real data.

### G. Data location and control
- **Data residency** = data stays in an agreed country or region. Check every copy: backups, logs, analytics, support tools and AI providers.
- Don't build many regions until a real contract or law needs it, but do store the region on the organization record.
- Customers can **export** all their data in a common format without asking support.
- When a contract ends: export window, then deletion, including backups after their normal expiry, then written confirmation.
- **Legal hold:** pause deletion for specific data when lawyers require it, with a record of who and why.
- Retention periods can be set per organization where contracts differ.
- **Customer-managed keys** (they control the encryption key) are a late, expensive feature. Add them only for a signed need, and plan for what happens when the key is revoked.
- Publish a list of **subprocessors** (outside companies that handle customer data) and give notice before adding one.

### H. Proof and audits
- Security customers can't see doesn't count in a sale. Keep a **trust page**: certifications, subprocessors, uptime, security contact.
- **SOC 2 Type I** checks that controls are designed well on one date; **Type II** checks that they worked over a period of months. Big customers usually want Type II.
- **ISO 27001** certifies your whole security management system and is asked for more outside the US.
- Collect evidence **automatically** from real tools (access reviews, pull request approvals, backup tests), not screenshots before the audit.
- Keep a ready answer set for security questionnaires. Never claim a control you don't have.
- Get a yearly **penetration test** by an outside company, fix the findings, and keep a summary to share.
- **Zero trust:** being inside the company network or VPN gives no access by itself. Every request is checked for user, device and permission.
- Each system has a named owner, a written risk list and a date for the next review.
- A skill, tool or AI audit can prepare you, but **only an accredited auditor can certify you**.

---

## 4. Security checks

### Customer separation
- Automated tests try to read, change, delete, search and export another organization's data, and all fail.
- Background jobs, caches, file links and AI search are tested for the same thing.
- Changing an organization ID in the URL, body or header gives no access.
- The app's database user can't bypass row-level security.

### Identity and access
- SAML responses are checked for signature, audience, expiry and reuse.
- A user from one identity provider can't log in to another organization.
- Deactivated users lose sessions and tokens right away.
- Support access is time-limited, has a reason, and shows up in the customer's audit log.
- No one can raise their own permissions.

### Evidence and recovery
- Audit entries can't be changed or deleted, even by an admin.
- The last recovery drill met its targets and is less than a year old.
- Every production release can be traced to an approval.
- Exports are permission-checked, logged and use links that expire.

---

## 5. Review questions

<details><summary>1. What is a tenant?</summary>One customer organization in a system shared by many customers.</details>
<details><summary>2. Pool vs silo vs bridge?</summary>Pool: customers share the same tables or servers. Silo: each customer has its own. Bridge: some parts are shared and some are separate.</details>
<details><summary>3. Why enforce customer separation in both the code and the database?</summary>One forgotten filter in code would leak data; the database rule still blocks it.</details>
<details><summary>4. When does PostgreSQL row-level security not protect you?</summary>When the app connects as a superuser, a role that can bypass it or (by default) the table owner.</details>
<details><summary>5. SSO vs SCIM?</summary>SSO handles logging in with the company account. SCIM adds, updates and removes users automatically from the company's directory.</details>
<details><summary>6. What must happen when a user is deactivated?</summary>Their sessions and API tokens stop working right away, and their records stay for the audit trail.</details>
<details><summary>7. What makes support access safe?</summary>A reason, a time limit, read-only by default, a visible banner and an audit record the customer can see.</details>
<details><summary>8. SLA vs SLO?</summary>SLA: the promise in the contract. SLO: your own stricter target, so you notice before breaking the promise.</details>
<details><summary>9. How long can you be down in a 30-day month at 99.9%?</summary>About 43 minutes.</details>
<details><summary>10. Name the four disaster recovery plans from cheapest to most expensive.</summary>Backup and restore, pilot light, warm standby, active/active.</details>
<details><summary>11. Why isn't a live copy of the database a backup?</summary>Mistakes and deletions are copied too. You need point-in-time backups to go back.</details>
<details><summary>12. SOC 2 Type I vs Type II?</summary>Type I: controls are designed well on one date. Type II: they worked over a period of months.</details>
<details><summary>13. What does zero trust mean?</summary>Being on the internal network gives no access by itself; every request is checked.</details>
<details><summary>14. Which enterprise parts are the most expensive to add late?</summary>Organizations, customer separation and audit logs, because they touch almost every table and action.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html) | Current | Silo, pool and bridge models |
| [PostgreSQL — Row security policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | Current | How row-level security works and who bypasses it |
| [SCIM (RFC 7644)](https://www.rfc-editor.org/rfc/rfc7644) | 2015 | The standard for automatic user management |
| [OWASP SAML Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SAML_Security_Cheat_Sheet.html) | Current | What to check in SAML responses |
| [AWS — Disaster recovery options](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) | Current | The four recovery plans |
| [AWS — Recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_planning_for_recovery_objective_defined_recovery.html) | Current | Set recovery targets by business impact |
| [SLSA](https://slsa.dev/spec/v1.2/) | v1.2 | Proof of where a build came from |
| [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) | 2020 | Zero trust architecture |
| [AICPA — SOC 2](https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2) | Current | What SOC 2 reports cover |

More reading:
- [WorkOS — Enterprise readiness checklist](https://workos.com/blog/enterprise-readiness-checklist-2026) (from a vendor that sells these features)
- [Atlassian — Operational readiness](https://www.atlassian.com/devops/what-is-devops/operational-readiness) (example of service tiers)
