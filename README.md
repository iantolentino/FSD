# FSD — Full Stack Development skill for AI

FSD is a skill you give to an AI coding assistant (Claude Code, Cursor, GitHub Copilot, Codex and others). Once it's installed, the AI builds, reviews and **audits** your projects to big-company standards across 12 topics of full stack and AI/LLM development, and asks you before changing anything.

The skill is [SKILLS.md](SKILLS.md). The standards it follows are the 12 topic files in this repo, based on current sources such as OWASP, WCAG 2.2, NIST, Google Core Web Vitals, DORA and the National Privacy Commission.

---

## What the skill gives the AI

| The AI gets | What it means in practice |
|-------------|---------------------------|
| **12 sets of standards + a glossary** | Fundamentals, computer and network foundations, frontend + UI/UX, backend, security and privacy, testing, DevOps, system design, AI/LLM, mobile, team process, and maintenance |
| **A build order for each topic** | The AI plans features step by step (design → tests → security → launch) instead of jumping straight to code |
| **Complete best-practice lists** | Clean code, accessibility, API design, database design, payments, CI/CD, RAG, agents and more |
| **Security checks for each topic** | Based on the OWASP Top 10, the OWASP API, LLM and Mobile lists, and ASVS. The AI checks them before calling work done |
| **Privacy and compliance rules** | Philippine Data Privacy Act (72-hour breach notice), GDPR, PCI DSS, accessibility law, open-source licenses |
| **An audit command** | It finds critical problems and missing parts in a project, explains them, and asks you which ones to fix |
| **Safety rules** | It never weakens security to make something work, and asks before deleting, rewriting large parts, or adding big dependencies |

### The 12 topics + glossary

| Topic | File | The AI uses it for |
|-------|------|--------------------|
| Programming fundamentals | [FUNDAMENTALS.md](FUNDAMENTALS.md) | Every code change: clean code, SOLID, patterns, data structures, debugging |
| Frontend + UI/UX | [FRONTEND.md](FRONTEND.md) | Pages, components, forms, login screens, design, accessibility, SEO, analytics |
| Backend | [BACKEND.md](BACKEND.md) | APIs, databases, auth, permissions, jobs, payments, integrations |
| Security, privacy and compliance | [SECURITY.md](SECURITY.md) | Threat modeling, secrets, access, incidents, privacy laws |
| Testing | [TESTING.md](TESTING.md) | Unit, integration, end-to-end, accessibility, load and security tests |
| DevOps, cloud and hosting | [DEVOPS.md](DEVOPS.md) | Git, CI/CD, Docker, deploys, hosting, DNS, monitoring |
| System design and architecture | [SYSTEM.md](SYSTEM.md) | New systems, scaling, caching, queues, design decisions |
| AI / LLM development | [AI.md](AI.md) | Prompts, model calls, RAG, tools, agents, MCP, evals |
| Mobile and cross-platform | [MOBILE.md](MOBILE.md) | React Native/Expo, Flutter, native, app store release |
| Team and process | [TEAM.md](TEAM.md) | Tickets, pull requests, code review, docs, estimates |
| Computer and network foundations | [FOUNDATIONS.md](FOUNDATIONS.md) | Concurrency, memory, networking, command line, encoding, statistics |
| Maintenance and legacy code | [MAINTENANCE.md](MAINTENANCE.md) | Upgrades, deprecations, data migrations, tech debt in existing projects |
| Glossary | [GLOSSARY.md](GLOSSARY.md) | Plain meanings of every term |

Every topic file has the same five parts, which the AI uses in this order:
1. **What it covers**
2. **Build order** (used for planning)
3. **Best practices** (used while building)
4. **Security checks** (used before calling work done)
5. **Review questions**

---

## Install

No commands to run. Send this message to Claude Code, Cursor, Copilot, Codex or any AI assistant:

```
Install the FSD skill from https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md
```

The AI saves it where it keeps skills or project instructions. For example, Claude Code saves it as the `/fsd` skill, and Cursor saves it as a rule. If the AI can't save files (a plain chat), it reads the skill and follows it for the rest of the conversation.

The AI reads the topic files from GitHub only when a task needs them, so you always get the latest standards. To update, send the same message again.

**Use it:** type `/fsd` in Claude Code, or just say the commands below, such as `audit`, `audit security`, `plan login page` or `review`. The AI also uses the skill on its own for full stack work.

---

## Commands

Type these to the AI as plain messages.

### `audit`

Checks the whole project against every topic that applies.

1. **It only reads.** The AI looks at the code, config, CI, database schema, tests and docs, and changes nothing.
2. **It reports findings by severity:**

   | Severity | Meaning |
   |----------|---------|
   | **Critical** | Security hole, data loss or legal risk. Fix now |
   | **High** | A core standard is missing and will cause real problems |
   | **Medium** | Below standard. Fix soon |
   | **Missing** | A part the project doesn't have yet |
   | **Low** | Polish |

   Each finding says **what** is wrong, **where** (file and line), **why it matters**, **which FSD rule** it breaks, and the **fix** it proposes. The report ends with a count per severity and the top 3 things to fix first.
3. **It asks you** which findings to fix, for example "all Critical" or "1, 3 and 7".
4. **It fixes only what you approve,** then checks those items again and reports what changed.

Example finding:

> **Critical — Secrets in Git**
> `src/config.ts:4` has a live Stripe key.
> Anyone with access to the repo can charge cards in your name.
> Breaks: SECURITY.md, Secrets and keys (Section 3E).
> Fix: revoke the key, move it to an environment variable or secret manager, and add secret scanning to CI.

### `audit <topic>`

The same audit, for one topic: `audit security`, `audit frontend`, `audit backend`, `audit testing`, `audit devops`, `audit ai`, `audit mobile` and so on.

### `plan <feature>`

Writes the build-order steps for a feature, each with its "Done when" check, before any code. You confirm the plan before it starts building.

### `review`

Reviews your current changes like a senior reviewer, using the code review rules (TEAM.md, Section 3E) and the security checks. Each comment is labeled **blocking**, **nit** or **question**. It doesn't change code unless you ask.

---

## Reading it yourself

The same standards are a study book you can read in the browser.

- Read it online at **https://daily-fsd.vercel.app**, or run `python build.py` and open **`index.html`** for a home page with a card for each topic. Each topic page has a menu on the left, links that jump between sections, and review questions that reveal their answers when you click.
- **Last Read:** run **`start.bat`** and change a topic's date on the home page. The date is saved into the topic's `.md` file, committed and pushed to GitHub. If you open the pages directly or on GitHub Pages, the date stays in that browser only.

## Maintaining FSD

| File | What it is |
|------|------------|
| `SKILLS.md` | The skill: how the AI uses the standards, and the commands |
| Topic `.md` files | The standards. Edit these |
| `*.html` | The generated pages. Don't edit them by hand |
| `build.py` | Turns the `.md` files into `.html` pages and checks every "Where to read" link |
| `serve.py`, `start.bat` | Run FSD locally and save Last Read to GitHub |

After editing a topic, rebuild the pages (needs Python 3 and `pip install markdown`):

```powershell
python build.py
```

**Adding a topic:**
1. Write the `.md` file in the same five-part layout. "Where to read" links are written like `Database (Section 3C)` or `Security: Login screens (Section 4)`.
2. Add it to `TOPICS` in `build.py`.
3. Add it to the topics table in `SKILLS.md`.
4. Run `python build.py`.
