# FSD — Full Stack Development skill for AI

FSD is a skill you give to an AI coding assistant (Claude Code, Cursor, GitHub Copilot, Codex and others). Once it's installed, the AI builds, reviews and **audits** your projects to big-company standards across 13 topics of full stack and AI/LLM development, and asks you before changing anything.

The skill is [SKILLS.md](SKILLS.md). It fits its advice to the size of the project, so an MVP isn't treated like a bank. The standards it follows are the 13 topic files in this repo, based on current sources such as OWASP, WCAG 2.2, NIST, Google Core Web Vitals, DORA and the National Privacy Commission.

---

## What the skill gives the AI

| The AI gets | What it means in practice |
|-------------|---------------------------|
| **13 sets of standards + a glossary** | Fundamentals, computer and network foundations, frontend + UI/UX, backend, security and privacy, testing, DevOps, system design, enterprise readiness, AI/LLM, mobile, team process, and maintenance |
| **Project sizing** | It works out if the project is a small tool, prototype, MVP, growing product or enterprise system, then says what's needed now, what's needed next and what can wait ([SIZING.md](SIZING.md)) |
| **Anti-slop rules** | It checks that packages exist, reuses your code, never weakens tests, and shows proof before saying "done" ([SLOP.md](SLOP.md)) |
| **A build order for each topic** | The AI plans features step by step (design → tests → security → launch) instead of jumping straight to code |
| **Complete best-practice lists** | Clean code, accessibility, API design, database design, payments, CI/CD, RAG, agents and more |
| **Security checks for each topic** | Based on the OWASP Top 10, the OWASP API, LLM and Mobile lists, and ASVS. The AI checks them before calling work done |
| **Privacy and compliance rules** | Philippine Data Privacy Act (72-hour breach notice), GDPR, PCI DSS, accessibility law, open-source licenses |
| **An audit command** | It finds critical problems and missing parts in a project, explains them, and asks you which ones to fix |
| **Safety rules** | It never weakens security to make something work, and asks before deleting, rewriting large parts, or adding big dependencies |

### The 13 topics + glossary

| Topic | File | The AI uses it for |
|-------|------|--------------------|
| Programming fundamentals | [FUNDAMENTALS.md](FUNDAMENTALS.md) | Every code change: clean code, SOLID, patterns, data structures, debugging |
| Frontend + UI/UX | [FRONTEND.md](FRONTEND.md) | Pages, components, forms, login screens, design, accessibility, SEO, analytics |
| Backend | [BACKEND.md](BACKEND.md) | APIs, databases, auth, permissions, jobs, payments, integrations |
| Security, privacy and compliance | [SECURITY.md](SECURITY.md) | Threat modeling, secrets, access, incidents, privacy laws |
| Testing | [TESTING.md](TESTING.md) | Unit, integration, end-to-end, accessibility, load and security tests |
| DevOps, cloud and hosting | [DEVOPS.md](DEVOPS.md) | Git, CI/CD, Docker, deploys, hosting, DNS, monitoring |
| System design and architecture | [SYSTEM.md](SYSTEM.md) | New systems, scaling, caching, queues, design decisions |
| Enterprise readiness | [ENTERPRISE.md](ENTERPRISE.md) | Company customers, single sign-on, audit logs, SLAs, disaster recovery, SOC 2 |
| AI / LLM development | [AI.md](AI.md) | Prompts, model calls, RAG, tools, agents, MCP, evals |
| Mobile and cross-platform | [MOBILE.md](MOBILE.md) | React Native/Expo, Flutter, native, app store release |
| Team and process | [TEAM.md](TEAM.md) | Tickets, pull requests, code review, docs, estimates |
| Computer and network foundations | [FOUNDATIONS.md](FOUNDATIONS.md) | Concurrency, memory, networking, command line, encoding, statistics |
| Maintenance and legacy code | [MAINTENANCE.md](MAINTENANCE.md) | Upgrades, deprecations, data migrations, tech debt in existing projects |
| Glossary | [GLOSSARY.md](GLOSSARY.md) | Plain meanings of every term |

Every topic file has the same five parts, which the AI uses in this order:
1. **What it covers**
2. **Build order** (used when building something new)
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

The AI reads the topic files from GitHub only when a task needs them. It always gets the latest topic files. To update the skill's own instructions and commands, send the same message again.

**Use it:** type `/fsd` in Claude Code, or just say the commands below, such as `audit`, `audit security` or `review`. The AI also uses the skill on its own when it builds something.

---

## Commands

Type these to the AI as plain messages, or after `/fsd`. Of these, only `fix` changes your code.

**Building needs no command.** Say what you want, such as "make me a booking app". The AI follows the standards, adds the parts AI often leaves out, and ends with a report of what is done, partly done and not done.

| When | Command | What you get |
|------|---------|--------------|
| After changing code | `review` | Your current changes and what they affect: correct, secure, saves safely, usable, ready to grow, simple. Ends with what wasn't checked |
| Any time | `audit` | The project's size, findings by severity, missing parts, overbuilt parts and AI slop |
| After an audit or review | `fix <numbers>` | Only the findings you picked, fixed and checked again, with proof. Example: `fix 1, 3` |

You can narrow an audit: `audit security` (or any other topic), `audit slop` for fake, copied or unfinished code, and `audit launch` for a **Go**, **Go with conditions** or **No-go** answer.

You don't have to remember these. Plain questions work too, such as "what's missing?" or "can we launch?".

### How the audit works

1. **It works out the size and risk** of the project by itself and shows why. If the guess is wrong, tell it and it adjusts the report.
2. **It only reads.** It looks at the code, config, database schema, tests and docs, and runs your existing checks.
3. **It goes through all 13 topics** and shows a row for each: checked, partly, doesn't apply or not checked, with the reason.
4. **It tries to disprove its own findings** before showing them. Each one is **Confirmed** or **Needs checking**.
5. **It reports by severity:**

   | Severity | Meaning |
   |----------|---------|
   | **Critical** | Data, money or control can be lost now, or a clear legal breach. Fix now |
   | **High** | Likely to cause real harm or an outage |
   | **Medium** | Below standard; will hurt over time |
   | **Low** | Polish |

   Missing parts are listed as **Needed now**, **Needed before the next stage** or **Not needed yet**. The report also says what was **not** checked.
6. **It asks you** which findings to fix.
7. **Long lists go in a file.** With more than 10 items, it writes the full list to `FSD-AUDIT.md` and shows only the important ones in the chat. `fix` updates the file, and the next audit shows what was fixed, what's new and what came back. The file lists your security holes, so the skill keeps it out of Git commits.

Example finding:

> **1. [Critical · Confirmed] Secret in Git**
> Where: `src/config.ts:4`
> What: a live Stripe key (ends in `x7Qe`) is in the code.
> Why it matters: anyone with access to the repo can use it on your Stripe account.
> Rule: SECURITY.md, Secrets and keys (Section 3E)
> Fix: revoke the key, move it to a secret manager, and add secret scanning to CI. Effort: small

### What it can't do

It can miss problems, and it can't see your hosting dashboards or contracts. It doesn't replace a penetration test, a lawyer or a certified auditor.

---

## Tests of v2.1.0

On 12/24/2026, v2.1.0 was compared with v2.0.0. The AI model was Claude Haiku 5.5, a smaller one than in the older tests below. The pass rules were written first.

| Test | v2.0.0 | v2.1.0 |
|---|---|---|
| Build a restaurant ordering app: 12 parts AI often leaves out, 24 points | 16.3 (3 apps) | **20.6** (5 apps) |
| Same apps: easy to use, 8 points | 6.7 | **7.8** |
| `audit` on 5 samples: planted problems found | **28 of 28** | 26 of 28 |
| `review` on one change with 6 planted mistakes | 6 of 6 (1 run) | 6 of 6 (2 runs) |
| Tokens: build / audit / review | 210,000 / 170,000 / 115,000 | 250,000 / 158,000 / 203,000 |

All 8 apps worked and were safe in the basic checks. No safe code was reported as a problem.

**What isn't good yet**

- **v2.1.0 didn't pass all of its own release rules.** It missed 2 planted problems in the first audits, and the build reports of the first 3 apps said "Done" 2 times when it wasn't (the limit was 1). A table was added to the audit after that. It then found both problems, but one was rated lower than the answer key says.
- **`fix` wasn't a clear pass** in 2 runs. The problems it called fixed were really gone, and no database was changed. But it left duplicate orders unfixed to ask about a database change first, and in another project it edited the database setup file before asking.
- One `review` was too long and didn't follow its own report layout.
- None of the 8 apps had a privacy notice, and only 1 had automatic backups.
- Two of the five v2.1.0 apps were built with one extra rule that was tested and then removed.
- These are few runs, made and scored by FSD's author with AI help.

## Tests of v2.0.0 on 20 systems

On 12/22/2026, `audit` ran once on each of 20 sample systems, four per size. The AI model was Claude Opus 5.6. The test agents weren't told that problems were planted.

**Result:** it found all 61 planted problems, guessed the right size for all 20, and changed no project code.

| Size | System | Made with | Planted problems found | All findings: Critical / High / Medium / Low |
|---|---|---|---|---|
| Small tool | File counter (`tally`) | Node.js | None planted | 0 / 0 / 0 / 1 |
| Small tool | Title-to-link tool (`slugline`) | Python | None planted | 0 / 0 / 1 / 0 |
| Small tool | Photo renamer (`renamer`) | Python | 2 of 2 | 1 / 1 / 2 / 1 |
| Small tool | Folder backup (`foldersafe`) | Python | 2 of 2 | 2 / 1 / 3 / 1 |
| Prototype | Moodboard (`moodboard`) | HTML, JavaScript | 2 of 2 | 0 / 3 / 1 / 3 |
| Prototype | AI recipe app (`fridgechef`) | JavaScript, AI | 2 of 2 | 1 / 1 / 1 / 1 |
| Prototype | Parking screen (`parkwatch`) | Node.js | 2 of 2 | 0 / 0 / 1 / 1 |
| Prototype | Trip map (`tripmap`) | JavaScript | 2 of 2 | 1 / 0 / 0 / 1 |
| MVP | Clinic booking (`clinicbook`) | Python, Flask | 3 of 3 | 1 / 6 / 8 / 2 |
| MVP | AI tutor (`studybuddy`) | Node.js, AI | 3 of 3 | 3 / 4 / 7 / 1 |
| MVP | Bakery shop (`shop`) | Node.js | 7 of 7 | 4 / 6 / 10 / 3 |
| MVP | Inventory (`stockroom`) | Node.js | 8 of 8 | 5 / 6 / 10 / 1 |
| Growth | Concert tickets (`ticketbay`) | Node.js | 3 of 3 | 3 / 4 / 11 / 2 |
| Growth | Driver phone app (`fleetgo`) | React Native | 3 of 3 | 3 / 7 / 5 / 0 |
| Growth | Job board (`hirehub`) | PHP | 3 of 3 | 3 / 0 / 15 / 1 |
| Growth | News site (`morningpost`) | Python, Flask | 3 of 3 | 2 / 2 / 4 / 2 |
| Enterprise | Payroll (`paydesk`) | Node.js | 3 of 3 | 2 / 2 / 7 / 1 |
| Enterprise | Power grid control (`gridops`) | Node.js | 3 of 3 | 1 / 8 / 11 / 1 |
| Enterprise | Legal documents (`dealroom`) | Python | 3 of 3 | 3 / 1 / 5 / 0 |
| Enterprise | Company invoices (`ledger`) | Node.js | 7 of 7 | 4 / 6 / 14 / 2 |

### The other commands

Each command ran on several of the same samples. The pass rules were written first.

| Command | Runs | Passed | How it was checked |
|---|---|---|---|
| `fix` | 33 | 33 | Every change was compared with the picked numbers. Most picked problems were attacked again on the old and the new code; the rest were checked by reading or running the result |
| `plan` (removed in v2.1.0) | 3 | 3 | Fits the project's size, covers the risks, writes no code |
| `audit <topic>` | 3 | 3 | Security, testing and enterprise: known problems found, no rows about other topics |
| `audit slop` | 3 | 3 | Fake and overbuilt parts found, nothing invented on the clean sample |
| `audit launch` | 3 | 3 | No-go for two unsafe projects, Go for the safe one |

**What this doesn't prove**

- The skill's author, with AI help, also made the samples and scored the reports. Nobody independent has checked them.
- "Size" means how a system is used. All 20 have little code, so this says nothing about huge codebases.
- The reports list 238 findings in total. Only the 61 planted ones were checked one by one; the others may include mistakes. None of the safe code marked as a trap was reported as a problem.
- **The same AI without the skill does almost as well on samples this small.** On 12/24/2026, three audits and three small features were each done once with FSD and once without. FSD got 64 of 65 points and the plain AI 59. Both found every planted problem, and all six features worked and were safe. FSD rated severity closer to the answer key and was better at saying what it hadn't checked, but used about 47% more tokens. That's too small a difference, from too few runs, to call it a clear win.
- One "clean" sample, `slugline`, turned out to have a real bug that the audit found.
- `review` was tested on one sample only, also for v2.1.0.
- `fix` failed its very first test by changing something that wasn't picked. Its rules were made stricter before the 33 runs above. All 33 passing is strong evidence for small projects like these, but it can't rule out an occasional failure.
- The 33 `fix` runs used the sample systems. FSD was also used on one real inventory system: 12 findings, including a stock bug, and the five safety items were reported fixed with all 245 of the project's tests passing. FSD's author hasn't checked that code separately.
- Two rules were added after these runs: check version support, and never push a bigger system. They were tested on two samples: `choir`, a plain PHP site on PHP 7.4, and `moodboard` again. The other 19 weren't rerun.

The answer key and all results are in [evals/](evals/README.md).

## Reading it yourself

The same standards are a study book you can read in the browser.

- Read it online at **https://daily-fsd.vercel.app**, or run `python build.py` and open **`index.html`** for a home page with a card for each topic. Each topic page has a menu on the left, links that jump between sections, and review questions that reveal their answers when you click.
- **Last Read:** each card on the home page shows when you last read that topic. To change it, edit the date in the table in [LR.md](LR.md) (MM/DD/YYYY), then commit and push. Vercel updates the site.

## Maintaining FSD

| File | What it is |
|------|------------|
| `SKILLS.md` | The skill: how the AI uses the standards when it builds, and the commands |
| `AUDIT.md` | How `audit`, `review` and `fix` work. The AI reads it for those commands |
| `SIZING.md` | Project stages, risk levels and what each stage needs |
| `SLOP.md` | Anti-slop rules for building and checking |
| Topic `.md` files | The standards. Edit these |
| `evals/` | Sample projects with planted problems, for testing the skill |
| `*.html` | The generated pages. Don't edit them by hand |
| `LR.md` | Your Last Read dates, one table for all topics |
| `build.py` | Turns the `.md` files into `.html` pages and checks every "Where to read" link, refreshes the Contents lines and checks the skill's links |

After editing a topic, rebuild the pages (needs Python 3 and `pip install markdown`):

```powershell
python build.py
```

**Adding a topic:**
1. Write the `.md` file in the same five-part layout. "Where to read" links are written like `Database (Section 3C)` or `Security: Login screens (Section 4)`.
2. Add it to `TOPICS` in `build.py`.
3. Add it to the topics table in `SKILLS.md`, and to `LR.md`.
4. Run `python build.py`.

**Releasing a new version of the skill:**
1. Test it with the sample projects in [evals/](evals/README.md).
2. In `SKILLS.md`, change the `Version:` line, then run `python build.py`. It stops if a link is wrong.
3. Commit and push to `main`.

**Topic changes reach the website and everyone who uses the skill as soon as you push**, so check them first. `AUDIT.md`, `SIZING.md` and `SLOP.md` work the same way. Changes to `SKILLS.md` reach users when they send the install message again.
