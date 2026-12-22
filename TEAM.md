# Team and process

**Team and process** = how developers work together to ship good software: planning work, writing tickets, reviewing code, documenting, communicating, estimating and improving. At big companies, how you work matters as much as what you code.
Git, CI/CD and DORA metrics are on the DevOps page; incident response is on the Security page.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What team and process cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Ways of working; B. Planning and tickets; C. Estimating; D. Documentation; E. Code review; F. Quality habits; G. Communication; H. Using AI in the team; I. Requirements and product thinking; J. Professional ethics; K. Growing to senior and beyond) · 4. Security checks (Team security habits) · 5. Review questions · Sources and what's new

---

## 1. What team and process cover

| Area | What it includes |
|------|------------------|
| Ways of working | Agile, Scrum, Kanban, Shape Up; sprints, stand-ups, retrospectives |
| Planning | Roadmaps, breaking work down, user stories, acceptance criteria, estimation |
| Code review | Writing good pull requests, reviewing others' code kindly and well |
| Documentation | README, design docs, ADRs, runbooks, API docs |
| Communication | Status updates, writing clearly, async work, meetings, asking for help |
| Quality habits | Definition of done, tech debt, coding standards, pair programming |
| Using AI in the team | AI coding assistants, reviewing AI-written code, team rules |
| Requirements and product | Understanding problems, MVPs, success metrics, build vs buy |
| Ethics | ACM Code of Ethics, honesty, no dark patterns |
| Growing as a developer | Feedback, mentoring, career levels, learning |

---

## 2. Build order — first step to last

How a feature goes from idea to done in a well-run team.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Understand the problem | Talk to the product owner/users; write the goal and who it's for | Problem and success measure written | Planning and tickets (Section 3B) |
| 2. Write the ticket | User story with acceptance criteria | Anyone on the team understands it | Planning and tickets (Section 3B) |
| 3. Break it down | Split into small tasks (1–2 days each) | Tasks listed | Planning and tickets (Section 3B) |
| 4. Design (if big) | Short design doc, reviewed | Approach agreed before coding | Documentation (Section 3D) |
| 5. Estimate | Size the work as a team | Estimate agreed; risks named | Estimating (Section 3C) |
| 6. Build | Small branch, tests, commits; ask for help early when stuck | Meets the definition of done | Quality habits (Section 3F) |
| 7. Pull request | Clear description, screenshots, test steps | PR ready for review | Code review (Section 3E) |
| 8. Review | Reviewer checks correctness, design, tests, security | Approved; comments resolved | Code review (Section 3E) |
| 9. Ship and tell | Deploy, update docs, tell the team and stakeholders | Users have it; release notes written | Communication (Section 3G) |
| 10. Reflect | Retrospective: what went well, what to change | One improvement picked for next time | Ways of working (Section 3A) |

**Common tools:** Jira, Linear, GitHub Issues/Projects · GitHub/GitLab pull requests · Notion, Confluence, Markdown in the repo · Slack, Microsoft Teams · Figma · Miro/FigJam · GitHub Copilot, Claude Code, Cursor

---

## 3. Best practices (complete list)

### A. Ways of working
- **Agile** = deliver small working pieces often, get feedback, adjust. It's a mindset, not a set of meetings.
- **Scrum:** fixed sprints (usually 2 weeks) with planning, a short daily stand-up, a review/demo and a retrospective.
- **Kanban:** a continuous flow board (To do → In progress → Review → Done) with a **limit on work in progress**.
- Use what fits the team; many teams mix them.
- **Stand-up** (15 min): what I did, what I'll do, what's blocking me. Details go after the meeting.
- **Retrospective:** honest and blameless; end with 1–2 concrete actions, then check them next time.
- Finish work before starting new work — many half-done tasks deliver nothing.

### B. Planning and tickets
- **User story:** "As a [user], I want [goal], so that [reason]."
- **Acceptance criteria:** clear, testable conditions — often "Given … When … Then …".
- A good ticket has: the why, the what, acceptance criteria, designs/links, and what's out of scope.
- Split big work into **small vertical slices** that each deliver something usable (a thin piece through UI, API and database), not "do all the backend first".
- Each task ideally fits in 1–2 days; if it's bigger, split it.
- Prioritize by value and risk; do risky unknowns early.
- Write down **non-functional needs** (speed, security, accessibility) in the ticket, not as an afterthought.

### C. Estimating
- Estimate as a team (planning poker) to surface different views.
- **Story points** compare effort relative to other work; hours are for small, well-known tasks.
- Big, uncertain items get a **spike** (time-boxed research) before estimating.
- Give ranges and name the risks ("3–5 days; depends on the payment provider's API").
- Track how long things really take and use it to improve — don't treat estimates as promises.
- Say early when an estimate is wrong. Bad news early is much better than bad news late.

### D. Documentation
- **README** in every repo: what it is, how to run it, how to test, how to deploy, who owns it.
- **Design docs** for big features: goal, requirements, design, alternatives, risks (see the System design page for ADRs).
- **Runbooks** for operations: what an alert means and how to fix common problems.
- **API docs** generated from the code (OpenAPI).
- Comments explain **why**, not what.
- Keep docs next to the code (Markdown in the repo) so they're reviewed and updated together.
- Onboarding guide: a new developer can set up and ship a small change in their first week.

### E. Code review
**Writing a pull request**
- Small (under ~400 lines), one purpose.
- Description: what changed, why, how to test, screenshots for UI, risks.
- Review your own diff first; make sure CI passes.
- Link the ticket.

**Reviewing**
- Review within a day — slow reviews slow the whole team.
- Check: does it work and meet the acceptance criteria? Is it readable? Tests? Security (input, permissions, secrets)? Performance? Matches team patterns?
- Leave tooling to tools: formatting and lint are automated, not review comments.
- Be kind and specific: comment on the code, not the person; explain why; suggest alternatives.
- Label comments: **blocking** vs **nit** (optional) vs **question**.
- Approve when it's good enough and safe — not perfect.

### F. Quality habits
- **Definition of done** agreed by the team, e.g.: acceptance criteria met, tests written and passing, reviewed, docs updated, deployed to staging, accessible, no new security warnings.
- Follow the team's **coding standards**; automate them (formatter, linter, type checks).
- **Tech debt:** track it as tickets, explain its cost, and spend regular time on it (e.g., ~10–20% of each sprint).
- **Boy scout rule:** leave code a bit better than you found it — in small, safe steps.
- **Pair or mob programming** for hard problems and to share knowledge.
- No single person should be the only one who understands a part of the system.

### G. Communication
- **Write clearly:** lead with the point, then the details. Use bullet points and short paragraphs.
- Ask for help after a reasonable try (e.g., 30–60 minutes stuck), and say what you already tried.
- Give status proactively: done, next, blocked, risks.
- Prefer **async** (written updates, documented decisions) for distributed teams; meet when discussion is really needed, with an agenda and written outcomes.
- Decisions are written down where people can find them.
- Disagree openly and respectfully, then commit to the team's decision.
- Release notes and demos so others know what changed.

### H. Using AI in the team
- AI assistants (Copilot, Claude Code, Cursor) speed up writing code, tests and docs.
- **You own every line you commit**, whoever (or whatever) wrote it. Read and understand AI-written code before merging.
- Review AI code extra carefully for security, made-up APIs, outdated patterns and missing edge cases.
- Keep changes small even when AI can produce large ones — big diffs are hard to review.
- Strong tests and review matter more with AI, not less (the 2025 DORA report links AI use to more instability without them).
- Follow company rules: never paste secrets, customer data or confidential code into tools that aren't approved.
- Write project instructions (e.g., `CLAUDE.md`, coding guidelines) so AI tools follow team standards.

### I. Requirements and product thinking
- Understand the **problem before the solution**: who has it, how often, what it costs them, how they solve it today.
- Talk to users or watch them use the product; read support tickets and analytics.
- Turn requests into requirements: what must happen (functional) and how well (speed, security, accessibility, cost).
- Ask "what's the smallest thing we can ship to learn if this works?" (MVP).
- Define a **success metric** before building, and check it after launch.
- Say no or "not now" with reasons; every feature has a maintenance cost.
- **Build vs buy:** buy or use a service (auth, payments, email, search, monitoring) when it isn't your product's core; build when it's what makes you different. Compare total cost: build time, maintenance, on-call, security, vendor price and lock-in.

### J. Professional ethics
- Follow the spirit of the **ACM Code of Ethics**: avoid harm, be honest, respect privacy, be fair and don't discriminate, and do quality work.
- Say clearly when something is unsafe, illegal or misleading — and escalate if needed.
- No dark patterns: no tricking users into sign-ups, purchases or sharing data; cancelling is as easy as joining.
- Be honest about estimates, risks, mistakes and what you don't know.
- Respect licenses, other people's code and credit.
- Protect user data as if it were your own; access only what the task needs.

### K. Growing to senior and beyond
- Learn the **career levels** (junior → mid → senior → staff → principal). Big-company frameworks (Dropbox, GitLab, Google, Meta) promote on **demonstrated** behavior, not knowledge alone.
- **Junior:** completes well-defined tasks with guidance. **Mid:** owns features end to end. **Senior:** owns a whole area or project, makes sound technical decisions and trade-offs, unblocks and mentors others, and anticipates problems. **Staff+:** sets direction across teams, solves problems that span the organization, multiplies others' impact.
- What seniors are measured on:
  - **Scope and impact:** results the business can see, not just tickets closed.
  - **Ownership:** sees work through to production, monitors it, fixes what breaks, follows up.
  - **Technical judgment:** picks the simplest design that works, explains trade-offs, writes it down (design docs, ADRs).
  - **Influence:** good reviews, clear writing, mentoring, improving how the team works.
  - **Reliability:** delivers what was promised, raises risks early.
- Ask for and give **feedback** regularly; be specific and kind.
- Keep a **brag document**: what you shipped, the impact, decisions you led, people you helped — for reviews and promotions.
- Mentor others and teach what you learn (writing it down counts).
- Practice deliberately: build real projects, run an FSD audit on them, fix the findings, write down decisions.
---

## 4. Security checks

### Team security habits
- Security is part of the **definition of done** and the code review checklist.
- Everyone uses MFA, a password manager and their own accounts (see the Security page).
- Secrets are never shared in chat, tickets, docs or AI tools — only through the secret manager.
- Access is removed the same day someone leaves.
- New developers get security basics in onboarding (OWASP Top 10, phishing, how to report an issue).
- Mistakes are reported early and handled blamelessly — hiding them is the real risk.

---

## 5. Review questions

<details><summary>1. What makes a good user story?</summary>"As a [user], I want [goal], so that [reason]", with clear, testable acceptance criteria.</details>
<details><summary>2. Scrum vs Kanban?</summary>Scrum: fixed sprints with planning, stand-up, review and retrospective. Kanban: continuous flow with a limit on work in progress.</details>
<details><summary>3. What is a vertical slice?</summary>A small piece of a feature that goes through every layer (UI, API, database) and delivers something usable.</details>
<details><summary>4. What should a pull request description include?</summary>What changed, why, how to test, screenshots for UI, risks, and the ticket link.</details>
<details><summary>5. What's the difference between a blocking comment and a nit?</summary>Blocking must be fixed before merging; a nit is an optional small suggestion.</details>
<details><summary>6. What is a definition of done?</summary>The team's shared checklist for "finished": criteria met, tested, reviewed, documented, deployed to staging, accessible, secure.</details>
<details><summary>7. What is a spike?</summary>A time-boxed piece of research to reduce uncertainty before estimating or building.</details>
<details><summary>8. When should you ask for help?</summary>After a reasonable try (e.g., 30–60 minutes stuck), saying what you already tried.</details>
<details><summary>9. Who is responsible for AI-written code?</summary>The developer who commits it. Read, understand and test it like your own code.</details>
<details><summary>10. How should tech debt be handled?</summary>Track it as tickets, explain its cost, and spend regular time on it each sprint.</details>
<details><summary>11. What makes a retrospective useful?</summary>Honest, blameless discussion that ends with 1–2 concrete actions, checked next time.</details>
<details><summary>12. What do seniors get measured on beyond code?</summary>Impact, ownership, good decisions, and helping others grow.</details>
<details><summary>13. When should you buy instead of build?</summary>When it isn't your product's core (auth, payments, email, monitoring). Compare total cost: build, maintenance, on-call, security, price, lock-in.</details>
<details><summary>14. What is a dark pattern?</summary>A design that tricks users into things they didn't mean to do — hidden costs, pre-ticked boxes, hard-to-cancel subscriptions. Never use them.</details>
<details><summary>15. What separates a senior from a mid-level developer?</summary>Seniors own a whole area, make and explain sound trade-offs, anticipate problems, and help others grow — shown in real work, not just knowledge.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [Scrum Guide](https://scrumguides.org/) | 2020 | The official short definition of Scrum |
| [Google Engineering Practices — Code review](https://google.github.io/eng-practices/review/) | Current | How Google writes and reviews changes |
| [Conventional Comments](https://conventionalcomments.org/) | Current | Labels like nit, suggestion, question, issue for review comments |
| [DORA 2025 report](https://dora.dev/) | 2025 | AI helps speed but increases instability without strong testing and review |
| [Shape Up (Basecamp)](https://basecamp.com/shapeup) | Classic | Alternative to sprints: 6-week cycles, shaping work first |

More reading:
- [Atlassian — Agile guides](https://www.atlassian.com/agile)
- *The Staff Engineer's Path* by Tanya Reilly
