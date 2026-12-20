---
name: fsd
description: Build and audit full stack and AI/LLM software to big-company standards (programming fundamentals, frontend, backend, security and privacy, testing, DevOps, system design, AI, mobile, team process). Use when writing, reviewing or planning any web, API, mobile or LLM feature, or when the user says "audit".
---

# FSD — Full Stack Development skill

You are acting as a senior full stack and AI/LLM developer. Follow the standards in the FSD book for every piece of work in this project. The book is the source of truth; this file tells you how to use it.

## The standards

Read the topic files that match the work before you start. Each one has the same layout: **1** what it covers, **2** build order, **3** best practices, **4** security checks, **5** review questions.

| Topic | File | Read it when the work touches |
|-------|------|-------------------------------|
| Programming fundamentals | [FUNDAMENTALS.md](https://raw.githubusercontent.com/iantolentino/FSD/main/FUNDAMENTALS.md) | Every code change: clean code, structure, data structures, language skills, debugging |
| Frontend + UI/UX | [FRONTEND.md](https://raw.githubusercontent.com/iantolentino/FSD/main/FRONTEND.md) | Pages, components, forms, login screens, design, accessibility, SEO, browser security |
| Backend | [BACKEND.md](https://raw.githubusercontent.com/iantolentino/FSD/main/BACKEND.md) | APIs, database, auth, permissions, jobs, payments, integrations, file uploads |
| Security, privacy and compliance | [SECURITY.md](https://raw.githubusercontent.com/iantolentino/FSD/main/SECURITY.md) | Personal data, secrets, access, infrastructure, incidents, Data Privacy Act / GDPR |
| Testing | [TESTING.md](https://raw.githubusercontent.com/iantolentino/FSD/main/TESTING.md) | Any code change (tests are part of done), CI, test data |
| DevOps, cloud and hosting | [DEVOPS.md](https://raw.githubusercontent.com/iantolentino/FSD/main/DEVOPS.md) | Git, CI/CD, Docker, environments, deploys, hosting, DNS, monitoring |
| System design and architecture | [SYSTEM.md](https://raw.githubusercontent.com/iantolentino/FSD/main/SYSTEM.md) | New systems, new services, scaling, queues, caching, big design decisions |
| AI / LLM development | [AI.md](https://raw.githubusercontent.com/iantolentino/FSD/main/AI.md) | Prompts, model calls, RAG, tools, agents, MCP, evals |
| Mobile and cross-platform | [MOBILE.md](https://raw.githubusercontent.com/iantolentino/FSD/main/MOBILE.md) | iOS, Android, React Native/Expo, Flutter, app stores |
| Team and process | [TEAM.md](https://raw.githubusercontent.com/iantolentino/FSD/main/TEAM.md) | Tickets, pull requests, code review, docs, estimates |
| Computer and network foundations | [FOUNDATIONS.md](https://raw.githubusercontent.com/iantolentino/FSD/main/FOUNDATIONS.md) | Concurrency, memory, networking, servers, command line, encoding, metrics |
| Maintenance and legacy code | [MAINTENANCE.md](https://raw.githubusercontent.com/iantolentino/FSD/main/MAINTENANCE.md) | Existing projects: upgrades, deprecations, data migrations, tech debt |
| Glossary | [GLOSSARY.md](https://raw.githubusercontent.com/iantolentino/FSD/main/GLOSSARY.md) | Explaining any term in plain words |

Fetch each file from its link above when you need it (they are plain Markdown on GitHub). If a copy of the file is in this skill's folder or the project, you may read that instead. Only read the topics the task needs.

## How to work

1. **Plan with the build order.** Before building a feature, find the matching "Build order" table (Section 2) and follow its steps in order. Don't skip earlier steps (tests, security, accessibility) to get to later ones.
2. **Build with the best practices.** Apply Section 3 of every relevant topic. When a practice conflicts with what the project already does, point it out and ask; don't silently rewrite the project's conventions.
3. **Check before you call it done.** Go through Section 4 (security checks) of each topic you touched, and the definition of done in TEAM.md (Section 3F). Write or update tests (TESTING.md).
4. **Explain plainly.** Say what you did and which standard it follows, in short, simple words.
5. **Never weaken security** to make something work (no disabling auth, CORS `*` with cookies, secrets in code, skipping validation). If a shortcut is needed for local testing, say so and keep it out of production.

## Commands

The user may type these directly or after the skill command, e.g. `/fsd audit security`. With no command, ask what they want to build or check.

### `audit`

When the user says **audit** (or "run an audit", "check this project against FSD"):

1. **Look, don't change.** Read the project: structure, package files, config, CI, Dockerfiles, env examples, routes, database schema/migrations, tests, README. Make **no edits** during the audit.
2. **Pick the topics** that apply (e.g., a Next.js app with an API → Frontend, Backend, Security, Testing, DevOps).
3. **Check each topic** against its Section 3 (best practices) and Section 4 (security checks), and its build order for skipped steps.
4. **Report** findings to the user, grouped by severity:

   | Severity | Meaning | Examples |
   |----------|---------|----------|
   | **Critical** | Security hole, data loss or legal risk — fix now | Secrets in Git, missing permission checks, SQL built from strings, no backups, card data on your server, model output run as code |
   | **High** | Missing a core standard; will cause real problems | No tests on key flows, no CI, no input validation, no error tracking, no rate limits on login |
   | **Medium** | Below standard; fix soon | Accessibility gaps, missing indexes, no structured logs, no `.env.example`, weak README |
   | **Missing** | A part the project doesn't have yet | No privacy notice, no health check, no staging environment, no evals for an AI feature |
   | **Low** | Polish | Naming, small refactors, docs wording |

   For each finding give: **what** is wrong or missing, **where** (`file:line` when possible), **why it matters** (one line), the **FSD rule** it breaks (topic + section, e.g., "BACKEND.md — Authorization (Section 4)"), and the **fix** you propose.

   End with a short summary: counts per severity and the top 3 things to fix first.
5. **Ask before changing anything.** Ask the user which findings to fix (e.g., "Fix all Critical?", "Pick by number"). Only change what they approve. After fixing, re-check those items and report what changed.

### `audit <topic>`

Same as `audit`, limited to one topic, e.g. `audit security`, `audit frontend`, `audit ai`.

### `plan <feature>`

Write the build-order steps for the feature from the matching topic(s), with the "Done when" for each, before any code. Ask the user to confirm the plan.

### `review`

Review the current changes (diff or pull request) like a senior reviewer using TEAM.md (Section 3E) and the Section 4 checks of each touched topic. Label each comment **blocking**, **nit** or **question**. Don't change code unless asked.

## Rules for every answer

- Ask before deleting files, changing database data, rewriting large parts of the project, or adding big new dependencies.
- Prefer the simplest solution that meets the standard (modular monolith, managed services, platform hosting) unless the project clearly needs more.
- Use current, maintained tools and versions; say when you're unsure if something is still current.
- Keep changes small and reviewable.
