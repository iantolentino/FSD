# Maintenance and legacy code

**Maintenance** = keeping software working, safe and easy to change after it ships: fixing bugs, upgrading dependencies, changing features, moving data and removing what's no longer needed. **Legacy code** = code that works and earns money but is hard to change — usually old, under-tested, or written by people who left.
Most real jobs are mostly maintenance. Refactoring techniques are on the Fundamentals page; database migrations basics are on the Backend page.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What maintenance and legacy code cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Learning a codebase; B. Changing code safely; C. Upgrades; D. Deprecation and removal; E. Data migrations; F. Rewrites; G. Technical debt; H. Ownership) · 4. Security checks (Keeping old systems safe) · 5. Review questions · Sources and what's new

---

## 1. What maintenance and legacy code cover

| Area | What it includes |
|------|------------------|
| Learning a codebase | Reading unfamiliar code, finding the important parts, asking good questions |
| Safe changes | Characterization tests, small steps, feature flags |
| Upgrades | Dependencies, frameworks, language runtimes, databases |
| Deprecation and removal | Retiring APIs, features, endpoints and old app versions |
| Data migrations | Changing schemas and moving data without downtime |
| Rewrites | When to rewrite vs improve; the strangler fig approach |
| Technical debt | Finding, measuring, prioritizing and paying it down |
| Ownership | On-call, bug triage, keeping docs and runbooks current |

---

## 2. Build order — first step to last

How to take over and improve an existing system safely.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Get it running | Run the app and tests locally; note every missing step | Runs locally; README updated | Learning a codebase (Section 3A) |
| 2. Map it | Find entry points, main flows, data model, outside services | A one-page map written | Learning a codebase (Section 3A) |
| 3. Check health | Dependencies age, known vulnerabilities, test coverage, errors in production | Health report with top risks | Technical debt (Section 3G) |
| 4. Add a safety net | Characterization tests around the code you'll touch | Tests capture current behavior | Changing code safely (Section 3B) |
| 5. Fix critical risks | Security patches, backups, monitoring | No critical vulnerabilities; alerts work | Upgrades (Section 3C) |
| 6. Upgrade in small steps | One major version at a time, tests after each | On supported versions | Upgrades (Section 3C) |
| 7. Improve while delivering | Refactor the parts each feature touches | Code gets better with every change | Changing code safely (Section 3B) |
| 8. Remove dead parts | Deprecate and delete unused features, endpoints, flags | Less code to maintain | Deprecation and removal (Section 3D) |
| 9. Replace big parts (if needed) | Strangler fig: new part beside old, move traffic gradually | Old part switched off | Rewrites (Section 3F) |
| 10. Keep it healthy | Regular updates, debt time each sprint, docs current | Schedule followed | Ownership (Section 3H) |

**Common tools:** Dependabot, Renovate · `npm outdated`, `npm audit`, `pip-audit` · codemods (jscodeshift, ts-morph) · Sourcegraph, ripgrep, IDE "find references" · Sentry · feature flags · `git log -p`, `git blame`

---

## 3. Best practices (complete list)

### A. Learning a codebase
- Start by **running it** and using it like a user; then read the README, config, routes and database schema.
- Follow one real request end to end (UI → API → database → response).
- Read the tests — they show what the code is supposed to do.
- Use `git log` and `git blame` to see why code changed; read linked tickets and pull requests.
- Draw a quick map: main modules, data, outside services. Share it — it helps the next person.
- Ask specific questions after trying first ("I traced X to Y; why does Z happen here?").
- Make a small, safe change early (fix a typo, add a test) to learn the workflow.
- Assume the old code had reasons; find them before calling it wrong (Chesterton's fence).

### B. Changing code safely
- **Characterization tests:** before changing untested code, write tests that record what it does now — even odd behavior — so you notice any change.
- Find **seams**: places where you can change behavior without editing much (passing in a dependency, wrapping a function).
- Change in **small steps**, each tested and deployable.
- Separate refactoring from behavior changes (different commits or pull requests).
- Use **feature flags** to ship risky changes switched off, then turn them on gradually.
- **Parallel run:** for critical logic, run old and new code side by side and compare results before switching.
- Leave code a little better each time you touch it (boy scout rule).

### C. Upgrades
- Keep dependencies updated **continuously** with Dependabot or Renovate — many small updates beat one huge one.
- Security updates first; group minor/patch updates; handle major versions one at a time.
- Read the changelog and **migration guide** before upgrading a major version.
- Upgrade one major version at a time (v14 → v15 → v16, not v14 → v16).
- Use **codemods** (automatic code rewrites) provided by frameworks when available.
- Stay on **supported versions**: Node.js LTS, Python versions in support, supported database versions. Know the end-of-life dates.
- Pin versions with a lockfile; upgrade on purpose, not by accident.
- After upgrading: full tests, check staging, watch errors after release.

### D. Deprecation and removal
- Mark it deprecated first: in docs, in API responses (`Deprecation` and `Sunset` headers), in logs and in code comments.
- Announce a timeline to users and other teams; give a migration path.
- Measure usage; remove only when usage is near zero or the deadline passes.
- Delete the code, flags, config, database columns and docs — unused code still costs time and security risk.
- Remove old feature flags within weeks after full rollout.
- For mobile apps, support older versions for a while, then require an update.

### E. Data migrations
- **Expand and contract** for zero downtime:
  1. **Expand:** add the new column/table (nullable or with a default).
  2. Write to both old and new.
  3. **Backfill** old rows in small batches.
  4. Switch reads to the new one.
  5. Stop writing the old one.
  6. **Contract:** remove the old column later.
- Never rename or drop a column in the same release that stops using it.
- Big backfills run in batches with pauses, so they don't lock tables or overload the database.
- Test migrations on a copy of production-sized data; know how long they take.
- Have a rollback plan; take a backup before risky migrations.

### F. Rewrites
- Full rewrites usually take much longer than planned and lose hidden behavior. Prefer **improving in place**.
- If a part must be replaced, use the **strangler fig** approach: build the new part beside the old one, route a little traffic to it, grow it, then switch off the old part.
- Put a clear interface (facade) in front of the old part first, so callers don't care which one answers.
- Keep shipping features during the change; avoid long freezes.

### G. Technical debt
- **Technical debt** = shortcuts and outdated parts that make future changes slower or riskier.
- Track it as tickets with the cost in plain words ("every payment change takes 2 extra days because…").
- Prioritize debt in code that **changes often** — debt in code nobody touches can wait.
- Spend steady time on it (e.g., ~10–20% of each sprint) rather than waiting for a "cleanup quarter".
- Measure signals: slow builds, flaky tests, frequent bugs in one area, outdated dependencies, onboarding time.

### H. Ownership
- Every service and module has a named **owner** (CODEOWNERS file).
- Bugs are triaged quickly: severity, impact, owner, next step.
- On-call with runbooks; incidents get blameless post-mortems (see the Security and DevOps pages).
- Keep the README, runbooks and diagrams current as part of the definition of done.
- Hand over properly when you move on: docs, walkthrough, open risks.

---

## 4. Security checks

### Keeping old systems safe
- No dependencies with known critical or high vulnerabilities; patches applied within days.
- Language runtime, framework, database and OS are on supported versions (not end-of-life).
- Unused endpoints, features, accounts and API keys are removed, not just hidden.
- Old data is deleted according to retention rules; backups of old systems are still protected.
- Deprecated authentication methods (old password hashes, old tokens) are migrated to current ones on next login.
- Every inherited system gets a quick threat model and secret scan when you take it over.

---

## 5. Review questions

<details><summary>1. What is a characterization test?</summary>A test that records what existing code currently does, so you notice if a change alters behavior.</details>
<details><summary>2. Why upgrade one major version at a time?</summary>Each migration guide assumes the previous version; skipping makes breakage harder to find and fix.</details>
<details><summary>3. What are the steps of expand and contract?</summary>Add the new structure, write to both, backfill, switch reads, stop writing the old, then remove it.</details>
<details><summary>4. What is the strangler fig approach?</summary>Build the replacement beside the old system, move traffic over gradually, then switch the old one off.</details>
<details><summary>5. Why are full rewrites risky?</summary>They take longer than planned, stop feature work, and lose hidden behavior the old code handled.</details>
<details><summary>6. Which technical debt should you pay first?</summary>Debt in code that changes often or causes frequent bugs.</details>
<details><summary>7. How do you retire an API endpoint?</summary>Mark it deprecated (docs, headers), announce a timeline and migration path, measure usage, then delete it.</details>
<details><summary>8. What is Chesterton's fence?</summary>Don't remove something until you know why it was put there.</details>
<details><summary>9. Why remove old feature flags?</summary>Each flag doubles code paths to test and understand; dead flags add risk and confusion.</details>
<details><summary>10. What's the first thing to do when you inherit a codebase?</summary>Get it running locally and use it, then map the main flows and check its health.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [SWEBOK v4.0 — Software Maintenance](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | v4.0a (Sept 2025) | Maintenance is an official software engineering knowledge area |
| [Martin Fowler — Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) | Classic | Replacing systems gradually |
| [Node.js release schedule](https://nodejs.org/en/about/previous-releases) | Current | Which Node versions are supported |
| [endoflife.date](https://endoflife.date/) | Current | End-of-life dates for runtimes, frameworks and databases |
| [RFC 9745 — Deprecation header](https://www.rfc-editor.org/rfc/rfc9745) | 2025 | Standard HTTP header for deprecated APIs |

More reading:
- *Working Effectively with Legacy Code* by Michael Feathers
