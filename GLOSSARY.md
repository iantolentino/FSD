# Glossary

Every important term in FSD, with a one-line plain meaning and the page that explains it. Use your browser's search (Ctrl+F) to find a term fast.

**Contents:** A – B · C – D · E – H · I – M · N – R · S – Z

---

## A – B

- **A/B test** — show two versions to different users and measure which works better. *Frontend*
- **Acceptance criteria** — testable conditions a ticket must meet to be done. *Team*
- **Accessibility (a11y)** — making products usable by people with disabilities. *Frontend*
- **ADR (Architecture Decision Record)** — a short note of a decision, the options and the trade-offs. *System design*
- **Agent** — an AI loop that decides, calls tools, reads results and repeats. *AI*
- **API** — the defined way programs talk to each other (e.g., `GET /orders`). *Backend*
- **ASVS** — OWASP's list of security requirements, in three levels. *Security*
- **Audit log** — a record of who changed what and when, that can't be edited. *Backend*
- **Authentication** — checking who you are (login). *Backend*
- **Authorization** — checking what you're allowed to do. *Backend*
- **Availability zone** — a separate data center within a cloud region. *DevOps*
- **Backfill** — filling a new column or table with data for old rows. *Maintenance*
- **Big O** — how time or memory grows as input grows (O(1), O(n), O(n²)). *Fundamentals*
- **Blue-green deploy** — switch traffic between two full copies of the app. *DevOps*
- **Build vs buy** — deciding to build something yourself or use a service. *Team*

## C – D

- **Cache** — a fast copy of data that's slow to get. *System design*
- **Canary release** — send a small % of users to a new version first. *DevOps*
- **CAP theorem** — when the network splits, a system must choose availability or consistency. *System design*
- **CDN** — servers around the world that serve your files close to users. *DevOps*
- **Characterization test** — a test that records what old code does now. *Maintenance*
- **CI/CD** — automatic checks on every change (CI) and automatic deploys (CD). *DevOps*
- **Circuit breaker** — stop calling a failing service for a while. *System design*
- **CLS** — Core Web Vital for how much the page jumps while loading (good ≤ 0.1). *Frontend*
- **Concurrency** — several tasks in progress at once. *Foundations*
- **Container** — an app packaged with everything it needs to run the same anywhere (Docker). *DevOps*
- **Core Web Vitals** — Google's page experience metrics: LCP, INP, CLS. *Frontend*
- **CORS** — how a server allows other websites to read its responses. *Frontend*
- **CSR / SSR / SSG** — page built in the browser / on the server per request / ahead of time. *Frontend*
- **CSRF** — tricking a logged-in user's browser into sending a request they didn't mean. *Frontend*
- **Dark pattern** — a design that tricks users. *Team*
- **Data inventory** — a list of the personal data you hold, why and where. *Security*
- **Data residency** — keeping data in an agreed country or region. *Enterprise*
- **Deadlock** — two tasks waiting for each other forever. *Foundations*
- **Definition of done** — the team's checklist for "finished". *Team*
- **Dependency injection** — passing dependencies into code instead of creating them inside. *Fundamentals*
- **Deprecation** — marking something as going away, with a timeline. *Maintenance*
- **Disaster recovery** — getting a system back after a major failure, within agreed targets. *Enterprise*
- **DNS** — turns a domain name into an IP address. *DevOps*
- **DORA metrics** — five measures of delivery speed and stability. *DevOps*
- **DPO** — Data Protection Officer, required under the Philippine Data Privacy Act. *Security*

## E – H

- **Embedding** — numbers that represent the meaning of text, used for search. *AI*
- **Enterprise-ready** — big companies can buy it, connect it, check its security and depend on it. *Enterprise*
- **Error budget** — the failures an SLO allows; when used up, fix reliability first. *DevOps*
- **ETL / ELT** — copying data into one place for analysis and transforming it. *Backend*
- **Evals** — tests for AI features. *AI*
- **Event loop** — how JavaScript runs one task at a time and waits for I/O without blocking. *Frontend, Foundations*
- **Eventual consistency** — copies of data catch up after a moment. *System design*
- **Expand and contract** — zero-downtime database change: add new, move, then remove old. *Maintenance*
- **Feature flag** — switch a feature on or off without redeploying. *DevOps*
- **Fine-tuning** — further training a model on your examples. *AI*
- **Garbage collection** — automatic freeing of memory nobody uses. *Foundations*
- **GDPR** — the EU's data protection law. *Security*
- **Golden signals** — latency, traffic, errors, saturation. *DevOps*
- **Hallucination** — an AI model giving a confident but wrong answer. *AI*
- **Hashing** — one-way transformation (passwords, checksums). *Foundations, Backend*
- **Heuristic evaluation** — checking a design against usability rules (Nielsen's 10). *Frontend*
- **HSTS** — header that forces browsers to always use HTTPS. *Frontend, DevOps*

## I – M

- **Idempotent** — doing it twice has the same effect as once (safe to retry). *Backend*
- **Incident response** — the plan for handling a security or outage event. *Security*
- **Index (database)** — a structure that makes finding rows fast. *Backend*
- **Infrastructure as code** — servers and settings defined in code files. *DevOps*
- **INP** — Core Web Vital for how fast the page responds to clicks (good ≤ 200 ms). *Frontend*
- **Integration test** — tests several parts together (e.g., API + real database). *Testing*
- **JWT** — a signed token carrying user info; must be short-lived and checked. *Backend*
- **Latency** — how long one trip takes. *Foundations*
- **LCP** — Core Web Vital for when the main content appears (good ≤ 2.5 s). *Frontend*
- **Least privilege** — give only the access needed, nothing more. *Security*
- **Legacy code** — working code that's hard to change. *Maintenance*
- **Legal hold** — pausing deletion of specific data because lawyers require it. *Enterprise*
- **Load balancer** — spreads traffic across servers. *System design*
- **MCP** — Model Context Protocol, the open standard for connecting AI to tools and data. *AI*
- **MFA** — logging in with a second factor (app code, passkey, security key). *Security*
- **Microservices** — many small services deployed separately. *System design*
- **Migration** — a versioned change to the database structure. *Backend*
- **Modular monolith** — one app split into clear modules. *System design*
- **Multi-tenancy** — many customer organizations use one system without seeing each other's data. *Enterprise*
- **MVP** — the smallest product that tests whether an idea works. *Team*

## N – R

- **N+1 query** — loading a list, then one extra query per item. *Backend*
- **Noisy neighbor** — one customer using so much that others slow down. *Enterprise*
- **NPC** — National Privacy Commission (Philippines). *Security*
- **OAuth / OIDC** — standards for "sign in with…" and delegated access. *Backend, Mobile*
- **Observability** — being able to understand a system from its logs, metrics and traces. *DevOps*
- **OpenTelemetry** — the open standard for collecting logs, metrics and traces. *DevOps*
- **OTA update** — updating a mobile app's JavaScript without store review. *Mobile*
- **Outbox pattern** — save data and the event to publish in one transaction. *System design*
- **OWASP Top 10** — the most critical web app security risks. *Security, Frontend, Backend*
- **p95 / p99** — the value 95% / 99% of requests are faster than. *Foundations*
- **Passkey** — passwordless login using your device. *Frontend, Backend*
- **PCI DSS** — card payment security rules. *Security*
- **Penetration test** — an expert tries to hack your app, with permission. *Security*
- **pgvector** — PostgreSQL extension for vector (AI) search. *Backend*
- **Process / thread** — a running program / a path of execution inside it. *Foundations*
- **Prompt injection** — hidden instructions that try to hijack an AI model. *AI*
- **PWA** — a website that can be installed and work offline. *Mobile*
- **Race condition** — two operations change the same data at once; one is lost. *Foundations*
- **RAG** — giving an AI model relevant pieces of your documents to answer from. *AI*
- **Rate limit** — maximum requests allowed per time. *Backend*
- **Read replica** — a read-only copy of the database. *System design*
- **Refactoring** — improving code without changing what it does. *Fundamentals*
- **Row-level security** — database rules that decide which rows each user or customer can reach. *Enterprise*
- **RPO / RTO** — how much data you can lose / how long you can be down. *System design*

## S – Z

- **SAML** — an older, widely used standard for company single sign-on. *Enterprise*
- **SAST / DAST** — scanning code / scanning a running app for security bugs. *Testing, Security*
- **SBOM** — a list of everything inside your software. *Security*
- **SCIM** — a standard for adding, changing and removing users automatically from a company directory. *Enterprise*
- **Secret manager** — a safe store for keys and passwords. *Security*
- **Semantic versioning** — MAJOR.MINOR.PATCH version numbers. *DevOps*
- **SLA** — the uptime or service level promised in a contract. *Enterprise*
- **SLO** — a reliability target users care about. *DevOps*
- **SLSA** — a standard for proving where a build came from. *Enterprise*
- **SOLID** — five design principles for maintainable code. *Fundamentals*
- **SQL injection** — attacker input changes your database query. *Backend*
- **SSO (single sign-on)** — logging in to many apps with one company account. *Enterprise*
- **Staging** — an environment that copies production for final checks. *DevOps*
- **Stateless** — a server that keeps no user data in memory between requests. *System design*
- **Strangler fig** — replace a system gradually beside the old one. *Maintenance*
- **STRIDE** — six kinds of security threats for threat modeling. *Security*
- **Structured output** — AI response forced into a JSON schema. *AI*
- **Subprocessor** — an outside company that handles your customers' data for you. *Enterprise*
- **Technical debt** — shortcuts that make future changes slower or riskier. *Maintenance*
- **Tenant** — one customer organization in a shared system. *Enterprise*
- **Threat modeling** — thinking like an attacker before building. *Security*
- **TLS** — the encryption behind HTTPS. *Foundations*
- **Token (AI)** — a piece of a word; prices and limits count tokens. *AI*
- **Trunk-based development** — short branches merged into main often. *DevOps*
- **Trust boundary** — where data moves from less trusted to more trusted. *Security*
- **Unit test** — tests one small piece of logic alone. *Testing*
- **UTF-8** — the standard text encoding; use it everywhere. *Foundations*
- **Vertical slice** — a small feature piece through every layer. *Team*
- **Warm standby** — a small running copy of the system, ready to take over. *Enterprise*
- **WCAG** — the accessibility standard (FSD targets 2.2 AA). *Frontend*
- **Webhook** — an HTTP request another service sends you when something happens. *Backend*
- **Window function** — SQL that calculates across related rows (rank, running total). *Backend*
- **XSS** — attacker script runs in your users' browsers. *Frontend*
- **Zero downtime deploy** — releasing without users noticing an outage. *DevOps*
- **Zero trust** — being on the internal network gives no access by itself; every request is checked. *Enterprise*
