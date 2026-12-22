# DevOps, cloud and hosting

**DevOps** = the way code gets from your computer to users safely, quickly and repeatedly: version control, automatic checks, automatic deployment and running the app. **Cloud and hosting** = where the app actually runs, and the services around it (domains, HTTPS, storage, CDN).
Backups, secrets, team access and cloud account security are on the Security page; this page points there instead of repeating them.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What DevOps, cloud and hosting cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Git workflow; B. Continuous integration; C. Containers; D. Environments and config; E. Delivery and releases; F. Hosting choices; G. Cloud basics; H. Domains, DNS, HTTPS and CDN; I. Infrastructure as code; J. Costs; K. Measuring delivery (DORA metrics); L. Monitoring and observability) · 4. Security checks (CI/CD pipeline; Containers; Hosting and cloud; Domains and DNS) · 5. Review questions · Sources and what's new

---

## 1. What DevOps, cloud and hosting cover

| Area | What it includes |
|------|------------------|
| Version control | Git, branches, pull requests, commit messages, protected `main` |
| Continuous integration (CI) | Automatic lint, type check, tests and scans on every push |
| Containers | Docker images, Dockerfiles, docker-compose for local setup |
| Environments | Development, preview, staging, production; configuration per environment |
| Continuous delivery (CD) | Automatic deployment, database migrations, releases, rollbacks, feature flags |
| Hosting | Where the app runs: platforms (Vercel, Render), containers, serverless, virtual machines |
| Cloud basics | AWS, Azure, Google Cloud: compute, databases, storage, networking, regions |
| Web delivery | Domains, DNS, HTTPS certificates, CDN, caching |
| Infrastructure as code | Defining servers, databases and settings in code files |
| Monitoring and observability | Logs, metrics, traces, error tracking, uptime checks, alerts, SLOs, status pages |
| Running and improving | Costs, measuring delivery speed and stability (DORA metrics) |

---

## 2. Build order — first step to last

How to set up DevOps for a new project. Do the early steps on day one — automating early is much cheaper than adding it later.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Repository | Create the Git repo with README, `.gitignore`, protected `main` | Pushes to `main` need a reviewed pull request | Git workflow (Section 3A) |
| 2. Local setup | Docker Compose for the database and services; one command starts everything | A new developer runs the app in under 30 minutes | Containers (Section 3C) |
| 3. CI pipeline | Lint, type check, tests and security scans on every pull request | Pull requests can't merge when checks fail | Continuous integration (Section 3B) |
| 4. Choose hosting | Pick platform, containers, serverless or VMs based on the app's needs | Hosting decision written down with the reason | Hosting choices (Section 3F) |
| 5. Environments | Set up preview, staging and production with separate config and databases | Each environment has its own URL and settings | Environments and config (Section 3D) |
| 6. Infrastructure as code | Define databases, storage, DNS and settings in code | Infrastructure can be recreated from the repo | Infrastructure as code (Section 3I) |
| 7. Continuous delivery | Merge to `main` deploys to staging automatically; production deploy is one click or automatic | No manual copying of files to servers | Delivery and releases (Section 3E) |
| 8. Domain and HTTPS | Connect the domain, HTTPS, CDN and caching | Site loads on HTTPS through the CDN | Domains, DNS, HTTPS and CDN (Section 3H) |
| 9. Pipeline security | Lock down CI permissions, pin actions, use OIDC instead of stored cloud keys | Pipeline passes the security checks | Security: CI/CD pipeline (Section 4) |
| 10. Monitoring and rollback | Logs, metrics, traces, error tracking, uptime checks, alerts; a tested rollback | Alerts reach a person; you can roll back in minutes | Monitoring and observability (Section 3L), Delivery and releases (Section 3E) |
| 11. Costs | Budgets and alerts in the cloud account | Alerts reach a person before overspending | Costs (Section 3J) |
| 12. Measure and improve | Track the DORA metrics and fix the slowest part | Metrics reviewed every month | Measuring delivery (Section 3K) |

**Common tools:** Git, GitHub · GitHub Actions (CI/CD) · Docker, Docker Compose · Vercel, Netlify, Render, Fly.io, Railway (platforms) · AWS, Azure, Google Cloud · Cloudflare (DNS, CDN, WAF) · Terraform / OpenTofu, Pulumi (infrastructure as code) · Neon, Supabase, RDS (managed PostgreSQL) · LaunchDarkly, Unleash (feature flags) · Sentry, Grafana (monitoring)

---

## 3. Best practices (complete list)

### A. Git workflow
- Use **trunk-based development:** short-lived branches (hours or a few days) merged into `main` often. Long-lived branches cause painful merges.
- Protect `main`: changes only through pull requests, with review and passing checks.
- Small pull requests (under ~400 lines) with a clear description: what, why, how to test, screenshots.
- **Conventional Commits:** `feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:` — readable history and automatic changelogs.
- Never commit secrets, build output, `node_modules` or `.env` files (`.gitignore`).
- Tag releases with version numbers (`v1.4.0`) using **semantic versioning**: major (breaking), minor (new feature), patch (fix).

### B. Continuous integration
- Every push and pull request runs: install → lint → type check → unit and integration tests → build → security scans → E2E tests.
- **Fast feedback:** aim for CI under 10 minutes. Cache dependencies, run jobs in parallel, run fast checks first.
- The build is **reproducible:** lockfile committed, exact tool versions, `npm ci` not `npm install`.
- **Build once, deploy the same artifact** (image or bundle) to staging and production — never rebuild for production.
- A red pipeline is fixed immediately; it's the team's top priority.

### C. Containers
- Use Docker so the app runs the same everywhere: your laptop, CI and production.
- Start from small, official base images (e.g., `node:22-slim`, distroless) and pin the version.
- **Multi-stage builds:** build in one stage, copy only what's needed to a small final image.
- Run as a **non-root user**; don't put secrets in the image.
- One process per container; logs go to standard output.
- Add a health check; handle shutdown signals so requests finish cleanly.
- Docker Compose for local development: app + database + Redis start with one command.
- Use Kubernetes only when you truly need it (many services, large scale, a team to run it). Most apps don't.

### D. Environments and config
- At least: **development** (local), **preview** (one per pull request), **staging** (copy of production), **production**.
- Staging matches production as closely as possible: same hosting, same services, same database version.
- **Config comes from environment variables**, not code (the Twelve-Factor App rule). The same image runs everywhere with different settings.
- Every environment has its own database and its own secrets. Never point staging at the production database.
- Validate config when the app starts: it refuses to start if something is missing.
- Keep a `.env.example` listing every variable (no real values).

### E. Delivery and releases
- **Continuous delivery:** every merge to `main` is deployable; deployment is automated, never manual file copying.
- Deploy to staging automatically; deploy to production automatically or with one click after checks.
- Database migrations run automatically as part of the deploy, and are written so old and new code both work during the switch.
- **Zero-downtime releases:** rolling, blue-green (switch between two copies) or canary (send a small % of users to the new version first).
- **Feature flags** let you deploy code switched off, then turn it on for some users — and turn it off instantly if it breaks.
- **Rollback** is tested and takes minutes. Know how to roll back before you need to.
- After every deploy: automatic smoke test and health check; watch errors for the next 15–30 minutes.
- Deploy small and often. Small changes are easier to test, review and undo.

### F. Hosting choices
| Option | Good for | Watch out for |
|--------|----------|---------------|
| **Platform (PaaS)** — Vercel, Netlify, Render, Railway, Fly.io | Most web apps and startups: push to deploy, HTTPS and previews built in | Cost at high traffic; less control |
| **Serverless functions** — Vercel/Netlify functions, AWS Lambda, Cloudflare Workers | APIs with uneven traffic, small background tasks | Cold starts, time limits, database connection limits (use a pooler) |
| **Containers** — Cloud Run, AWS ECS/Fargate, Azure Container Apps | Apps that need full control of the runtime or long-running processes | More setup than a platform |
| **Virtual machines** — EC2, DigitalOcean Droplets | Special software, full control, steady workloads | You patch, secure and scale the server yourself |
| **Kubernetes** — EKS, GKE, AKS | Many services, large teams, big scale | High complexity; needs dedicated people |

- Start with the simplest option that works (usually a platform + managed database). Move only when you hit a real limit.
- Prefer **managed services** (managed PostgreSQL, Redis, storage) over running them yourself.
- Choose a region close to your users (e.g., Singapore for the Philippines) and keep the app and database in the same region.

### G. Cloud basics
- Know the building blocks every cloud has: **compute** (VMs, containers, functions), **databases**, **object storage** (S3-style), **networking** (private networks, load balancers), **identity** (IAM roles), **monitoring**.
- **Regions** are locations; **availability zones** are separate data centers in a region. Spread important services across zones.
- Use cloud **roles** for services instead of long-lived access keys.
- **Shared responsibility:** the cloud secures the hardware; you secure your accounts, settings, code and data.
- Tag every resource (project, environment, owner) so you can find costs and clean up.
- Delete resources you no longer use — forgotten servers cost money and are security risks.

### H. Domains, DNS, HTTPS and CDN
- Buy domains from a reputable registrar; turn on auto-renew and registrar lock.
- Understand the main DNS records: **A/AAAA** (points to an IP), **CNAME** (points to another name), **MX** (email), **TXT** (verification, SPF/DKIM/DMARC for email).
- Lower DNS TTL before a planned change, then raise it again.
- **HTTPS everywhere** with automatically renewing certificates (Let's Encrypt or your platform); redirect HTTP to HTTPS.
- Put a **CDN** in front of the site: static files (images, JS, CSS) cached close to users.
- Cache rules: long cache for files with a hash in the name (`app.3f9a.js`); short or no cache for HTML and API responses with personal data.
- Set up email authentication (SPF, DKIM, DMARC) so your emails don't go to spam and others can't fake your domain.

### I. Infrastructure as code
- Define infrastructure (databases, storage, DNS, networks, permissions) in code with **Terraform/OpenTofu** or **Pulumi**, stored in Git.
- Changes go through pull requests: review the plan (what will change) before applying.
- No manual changes in the cloud console for production ("click-ops") — they get lost and can't be repeated.
- Same code for staging and production, with different variables.
- Store infrastructure state remotely and locked, not on a laptop.

### J. Costs
- Set a **budget and billing alerts** on every cloud account from day one.
- Know what costs money: compute time, database size, data transfer out, logs, AI API calls.
- Turn off or scale down preview and staging environments when not used.
- Right-size: start small and scale up when metrics show the need.
- Review the bill monthly; check the biggest items first.

### K. Measuring delivery (DORA metrics)
- **DORA** (Google's DevOps research) measures delivery with five metrics:
  - **Throughput:** deployment frequency (how often you release), lead time for changes (commit to production), failed deployment recovery time (how fast you fix a bad deploy).
  - **Instability:** change fail rate (% of deploys that cause problems), rework rate (% of deploys that are unplanned bug fixes — added in 2024).
- Speed and stability go together: teams that deploy small changes often are also the most stable.
- Track the metrics, find the slowest step, improve it, repeat.
- The 2025 DORA report found AI coding tools speed up work but are linked to **more instability** unless teams keep strong testing, small changes and good review.

### L. Monitoring and observability
**Monitoring** = watching known numbers (is it up? how many errors?). **Observability** = being able to answer new questions about what the system is doing, from the data it sends out.
- Collect the three main signals with **OpenTelemetry** (the open standard every major tool supports):
  - **Logs** — what happened (one line per event).
  - **Metrics** — numbers over time (requests per second, error %, response time, CPU).
  - **Traces** — the path of one request through every service and database call, with timings.
- **Structured logs** in JSON with a request ID, so you can follow one request across services. Never log passwords, tokens or full personal data.
- Watch the four **golden signals** for every service: **latency** (how slow), **traffic** (how busy), **errors** (how many fail), **saturation** (how full: CPU, memory, connections).
- **Error tracking** (Sentry or similar) catches every crash with the stack trace, user action and release version.
- **Real user monitoring** for the frontend: Core Web Vitals and JavaScript errors from real visitors.
- **Uptime checks** from outside (every 1–5 minutes) on the home page, login and the health endpoint.
- **SLOs (service level objectives):** pick a target users care about, e.g. "99.9% of requests succeed in under 500 ms over 30 days". The gap to 100% is the **error budget** — when it runs out, fix reliability before new features.
- **Alerts:** alert on what users feel (high errors, slow responses, site down), not on every CPU spike. Every alert must be actionable and reach a person on call.
- Each alert links to a **runbook**: what it means and the first steps to fix it.
- **Dashboards:** one overview per service (golden signals + latest deploys) so you can see if a deploy broke something.
- **Status page** to tell users about outages.
- After every incident: a **blameless post-mortem** (what happened, why, what we'll change).
- Keep costs in check: sample traces, drop noisy logs, set retention periods.

---

## 4. Security checks

### CI/CD pipeline
- Workflow permissions start at none (`permissions: {}`); each job gets only what it needs.
- Third-party actions are **pinned to a full commit SHA**, not a tag like `@v4` (tags can be moved to malicious code). Dependabot keeps the pins updated.
- Deploy to the cloud with **OIDC** (short-lived tokens) instead of storing cloud keys as secrets.
- Secrets are only available to the jobs and branches that need them; pull requests from forks get no secrets.
- Production deploys require the protected `main` branch and, for important apps, an approval.
- Never print secrets in logs; never pass untrusted input (pull request titles, branch names) straight into shell commands.

### Containers
- Images scanned for vulnerabilities in CI; base images updated regularly.
- No secrets inside images or Dockerfiles.
- Containers run as non-root with only the ports they need.

### Hosting and cloud
- Account security (MFA, least privilege, separate accounts per environment): see the Security page.
- Databases and internal services not reachable from the internet.
- Preview environments don't use production data and are protected (password or team-only access) if they show unreleased work.
- Debug mode off and default credentials changed in every deployed environment.
- Billing alerts on (sudden cost spikes often mean a hacked account).

### Domains and DNS
- Registrar account has MFA and registrar lock on; domain auto-renews.
- No "dangling" DNS records pointing to deleted services (attackers can take them over).
- HTTPS enforced with HSTS; certificates renew automatically.
- SPF, DKIM and DMARC set so others can't send email as your domain.

---

## 5. Review questions

<details><summary>1. What is the difference between continuous integration and continuous delivery?</summary>CI: every change is automatically checked (lint, tests, build). CD: every change that passes is automatically deployable, and deploying is automated.</details>
<details><summary>2. Why "build once, deploy the same artifact"?</summary>So production runs exactly what was tested in staging. Rebuilding can produce something different.</details>
<details><summary>3. What is trunk-based development?</summary>Short-lived branches merged into main often (daily), instead of long-lived branches that cause big, risky merges.</details>
<details><summary>4. Where should configuration live, and why?</summary>In environment variables, not code — so the same build runs in every environment with different settings (Twelve-Factor App).</details>
<details><summary>5. What are blue-green and canary releases?</summary>Blue-green: switch traffic between two full copies of the app. Canary: send a small % of users to the new version first, then increase.</details>
<details><summary>6. What does a feature flag let you do?</summary>Deploy code switched off, turn it on for some users, and switch it off instantly if it breaks — without redeploying.</details>
<details><summary>7. What's a sensible default hosting setup for a new web app?</summary>A platform (Vercel, Render, Railway) plus a managed PostgreSQL database in a region close to users. Move to containers or Kubernetes only when you hit real limits.</details>
<details><summary>8. What are the five DORA metrics?</summary>Deployment frequency, lead time for changes, failed deployment recovery time, change fail rate, rework rate.</details>
<details><summary>9. Why pin GitHub Actions to a commit SHA instead of a tag?</summary>Tags can be moved to different (possibly malicious) code; a full commit SHA can't change.</details>
<details><summary>10. What does OIDC give you in CI/CD?</summary>Short-lived cloud credentials issued per run, so no long-lived cloud keys are stored as secrets.</details>
<details><summary>11. What is a dangling DNS record and why is it dangerous?</summary>A record pointing to a service you deleted. An attacker can claim that service and serve content on your domain.</details>
<details><summary>12. What is infrastructure as code?</summary>Defining servers, databases, DNS and permissions in code files (Terraform, Pulumi) stored in Git and reviewed like app code, instead of clicking in the console.</details>
<details><summary>13. What do A, CNAME, MX and TXT records do?</summary>A: points a name to an IP. CNAME: points a name to another name. MX: where email goes. TXT: text for verification and email security (SPF, DKIM, DMARC).</details>
<details><summary>14. Why run containers as non-root?</summary>If an attacker breaks into the app, they get fewer permissions on the server.</details>
<details><summary>15. What are the three main observability signals?</summary>Logs (what happened), metrics (numbers over time), traces (one request's path through the system). OpenTelemetry collects all three.</details>
<details><summary>16. What are the four golden signals?</summary>Latency, traffic, errors, saturation.</details>
<details><summary>17. What is an SLO and an error budget?</summary>SLO: a reliability target users care about (e.g., 99.9% of requests succeed under 500 ms). Error budget: the allowed failures (the 0.1%); when it's used up, fix reliability before new features.</details>
<details><summary>18. What makes a good alert?</summary>It's about something users feel, it needs action now, it reaches a person, and it links to a runbook.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [DORA metrics](https://dora.dev/guides/dora-metrics/history/) | 5 metrics since 2024 | Rework rate added; recovery time moved under throughput |
| [DORA 2025 report — RedMonk summary](https://redmonk.com/rstephens/2025/12/18/dora2025/) | 2025 | Now "State of AI-assisted Software Development"; performance clusters replaced by team archetypes; AI linked to more instability |
| [GitHub Actions — secure use](https://docs.github.com/en/actions/reference/security/secure-use) | Current | Pin actions to full commit SHAs; least-privilege `GITHUB_TOKEN`; OIDC for cloud |
| [GitHub Well-Architected — Actions security](https://wellarchitected.github.com/library/application-security/recommendations/actions-security/) | Current | Organization policies can require SHA pinning |
| [The Twelve-Factor App](https://12factor.net/) | Classic | Config in environment variables; build, release, run separated |
| [OpenTelemetry](https://opentelemetry.io/docs/specs/status/) | Traces, metrics, logs stable; profiles in alpha (2026) | Open standard for collecting observability data |
| [Google SRE book](https://sre.google/sre-book/monitoring-distributed-systems/) | Classic | Four golden signals, SLOs and error budgets |

More reading:
- [CD Foundation — DORA's 5 metrics](https://cd.foundation/blog/2025/10/16/dora-5-metrics/)
- [Wiz — How to harden GitHub Actions](https://www.wiz.io/blog/github-actions-security-guide)
- [GitGuardian — GitHub Actions security cheat sheet](https://blog.gitguardian.com/github-actions-security-cheat-sheet/)
