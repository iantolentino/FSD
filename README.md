# FSD — Full Stack Development skill for AI

FSD is a skill you give to an AI coding assistant (Claude Code, Cursor, GitHub Copilot, Codex and others). Once it's installed, the AI builds, reviews and **audits** your projects to big-company standards across 10 topics of full stack and AI/LLM development, and asks you before changing anything.

The skill is [SKILLS.md](SKILLS.md). The standards it follows are the 10 topic files in this repo, based on current sources such as OWASP, WCAG 2.2, NIST, Google Core Web Vitals, DORA and the National Privacy Commission.

---

## What the skill gives the AI

| The AI gets | What it means in practice |
|-------------|---------------------------|
| **10 sets of standards** | Fundamentals, frontend + UI/UX, backend, security and privacy, testing, DevOps, system design, AI/LLM, mobile, and team process |
| **A build order for each topic** | The AI plans features step by step (design → tests → security → launch) instead of jumping straight to code |
| **Complete best-practice lists** | Clean code, accessibility, API design, database design, payments, CI/CD, RAG, agents and more |
| **Security checks for each topic** | Based on the OWASP Top 10, the OWASP API, LLM and Mobile lists, and ASVS. The AI checks them before calling work done |
| **Privacy and compliance rules** | Philippine Data Privacy Act (72-hour breach notice), GDPR, PCI DSS, accessibility law, open-source licenses |
| **An audit command** | It finds critical problems and missing parts in a project, explains them, and asks you which ones to fix |
| **Safety rules** | It never weakens security to make something work, and asks before deleting, rewriting large parts, or adding big dependencies |

### The 10 topics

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

Every topic file has the same five parts, which the AI uses in this order:
1. **What it covers**
2. **Build order** (used for planning)
3. **Best practices** (used while building)
4. **Security checks** (used before calling work done)
5. **Review questions**

---

## Install

No cloning needed. You install one file, `SKILLS.md`, and the AI reads the topic files from this GitHub repo when a task needs them, so you always get the latest standards.

### Claude Code: install as a skill command

**For all your projects** (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills\fsd" | Out-Null; Invoke-WebRequest https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md -OutFile "$HOME\.claude\skills\fsd\SKILL.md"
```

**For all your projects** (macOS / Linux):

```bash
mkdir -p ~/.claude/skills/fsd && curl -fsSL https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md -o ~/.claude/skills/fsd/SKILL.md
```

**For one project only:** use `.claude\skills\fsd` (or `.claude/skills/fsd`) in the project folder instead of the home folder.

**Use it:**
- Type **`/fsd`** in Claude Code to start it, or `/fsd audit`, `/fsd audit security`, `/fsd plan login page`, `/fsd review`.
- Claude also uses it on its own for full stack work.
- To update to the newest version, run the install command again.

### Cursor, GitHub Copilot, Codex and other assistants

Download `SKILLS.md` into the file your assistant reads for project instructions:

| Assistant | Command (run in your project folder) |
|-----------|--------------------------------------|
| Cursor | `Invoke-WebRequest https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md -OutFile .cursor\rules\fsd.mdc` |
| GitHub Copilot | `Invoke-WebRequest https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md -OutFile .github\copilot-instructions.md` |
| Codex and other agents | `Invoke-WebRequest https://raw.githubusercontent.com/iantolentino/FSD/main/SKILLS.md -OutFile AGENTS.md` |

Make the folder first if it doesn't exist (`New-Item -ItemType Directory -Force .cursor\rules`). If you already have one of these files, add the contents of `SKILLS.md` to it instead of replacing it.

### Any chat assistant

Paste the contents of [SKILLS.md](SKILLS.md) into the chat. The assistant will read the topic files from GitHub, or you can paste the ones the task needs.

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
