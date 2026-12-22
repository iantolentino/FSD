# System design and architecture

**System design** = deciding the big parts of a system and how they work together before (and while) you build it: what services exist, where data lives, how parts talk, and how it handles more users and failures. **Architecture** = those decisions written down and kept consistent over time.
Code structure inside one app is on the Backend page; hosting and monitoring are on the DevOps page.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What system design and architecture cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Requirements and estimates; B. Overall shape; C. Data and storage; D. Communication between parts; E. Caching; F. Scaling; G. Reliability; H. Diagrams and decisions) · 4. Security checks (Design-level security; Reliability and abuse) · 5. Review questions · Sources and what's new

---

## 1. What system design and architecture cover

| Area | What it includes |
|------|------------------|
| Requirements | What the system must do, how many users, how fast, how reliable, how much it can cost |
| Overall shape | Monolith, modular monolith, microservices, serverless |
| Data | Choosing databases, splitting data, caching, consistency |
| Communication | REST, GraphQL, gRPC, queues, events, real-time |
| Scaling | Handling more users: load balancers, more servers, read replicas, CDNs |
| Reliability | What happens when parts fail: retries, timeouts, backups, multiple zones |
| Decisions | Writing down decisions (ADRs), diagrams (C4), trade-offs |

---

## 2. Build order — first step to last

How to design a system, from the first idea to a design the team can build.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Requirements | List what users must be able to do, and the numbers: users, requests per second, data size, speed, uptime | Functional and non-functional requirements written | Requirements and estimates (Section 3A) |
| 2. Estimate | Rough math for traffic, storage and bandwidth | Numbers show which parts are hard | Requirements and estimates (Section 3A) |
| 3. Pick the shape | Start with a modular monolith unless there's a strong reason not to | Choice written as an ADR | Overall shape (Section 3B) |
| 4. Draw it | Context and container diagrams (C4) | Team agrees on the diagram | Diagrams and decisions (Section 3H) |
| 5. Data design | Choose databases, main tables, who owns which data | Data model and ownership written | Data and storage (Section 3C) |
| 6. Communication | Decide sync calls vs queues/events between parts | Each connection has a reason | Communication between parts (Section 3D) |
| 7. Caching | Decide what to cache, where, and for how long | Cache plan with invalidation rules | Caching (Section 3E) |
| 8. Scaling plan | How it grows from 100 to 100,000 users | Bottlenecks named, with the fix for each | Scaling (Section 3F) |
| 9. Failure plan | What happens when each part fails | Timeouts, retries and fallbacks defined | Reliability (Section 3G) |
| 10. Security review | Threat model the design | Top risks fixed in the design | Security: Design-level security (Section 4) |
| 11. Write it down | Design doc + ADRs, reviewed by the team | Doc approved | Diagrams and decisions (Section 3H) |
| 12. Revisit | Check the design against real traffic and update it | Reviewed after launch and on big changes | Diagrams and decisions (Section 3H) |

**Common tools:** Excalidraw, draw.io, Structurizr (C4 diagrams) · ADR templates in the repo · PostgreSQL, Redis, S3 · RabbitMQ, Amazon SQS, Kafka (queues/events) · Cloudflare (CDN) · k6 (load tests)

---

## 3. Best practices (complete list)

### A. Requirements and estimates
- **Functional requirements:** what the system does ("users can upload a photo and share a link").
- **Non-functional requirements:** how well it does it — speed (e.g., 95% of requests under 300 ms), uptime (e.g., 99.9%), scale, security, cost, compliance.
- Ask the numbers: daily active users, reads vs writes, peak traffic, data size per year.
- **Back-of-the-envelope math:** 1 million requests/day ≈ 12 per second on average; plan for peaks of 5–10× the average.
- Useful sizes: a day ≈ 86,400 seconds; 1 KB × 1 million = 1 GB.
- Know rough speeds: memory read ≈ nanoseconds, SSD ≈ microseconds, network in the same data center ≈ 0.5 ms, across the world ≈ 150 ms.
- Design for the next 10×, not 1000×. Over-designing early is as bad as under-designing.

### B. Overall shape
- **Monolith:** one app, one deploy. Simplest to build, test and run. Best start for most teams.
- **Modular monolith:** one deploy, but code split into clear modules (billing, users, orders) that talk through defined interfaces. Easy to split later.
- **Microservices:** separate services deployed independently, each with its own data. Good for big teams and parts with very different scaling needs; costs a lot in complexity (network failures, tracing, data consistency, deployment).
- **Serverless:** functions run on demand. Good for uneven traffic and small tasks; watch time limits and cold starts.
- Rule of thumb: **split by business area**, not by technical layer. Split only when a team or a scaling need forces it.
- Each part has **one owner** and a clear contract (API) with the rest.

### C. Data and storage
- Default to **PostgreSQL** for business data; add other stores only for a real need (Redis for cache/queues, S3 for files, a search engine for full-text search, a vector index for AI search).
- **Each service owns its data**; others ask through its API, never by reading its tables.
- **Read replicas** handle more reads; writes still go to the main database.
- **Partitioning/sharding** splits huge tables or databases by a key (e.g., customer ID). Only when one database truly can't keep up.
- **Consistency:** strong (everyone sees the latest data right away) vs eventual (copies catch up after a moment). Money and inventory need strong; feeds and counts can be eventual.
- **CAP:** when the network between copies breaks, a system must choose between staying available or staying consistent.
- Keep files, logs and analytics out of the main database.

### D. Communication between parts
- **Synchronous** (REST, GraphQL, gRPC): the caller waits for the answer. Simple, but a slow or down service slows or breaks the caller.
- **Asynchronous** (queues, events): the caller sends a message and moves on. Better for slow work, spikes and loose coupling.
- **Queues** (one job, one worker): emails, image processing, reports.
- **Events / pub-sub** (one event, many listeners): "order placed" → billing, email and analytics react separately.
- **Outbox pattern:** save the database change and the event in the same transaction, then publish — so you never save without publishing or publish without saving.
- Messages can arrive twice or out of order: consumers must be idempotent.
- **Real-time** to browsers: Server-Sent Events or WebSockets.
- Version every API and event format; never break existing consumers.

### E. Caching
- Cache what's read often and changes rarely.
- Layers: browser → CDN → app memory → Redis → database.
- **Cache-aside:** check the cache, on a miss read the database and store the result.
- Every cached item needs a **TTL** (expiry) and a rule for when to clear it after changes.
- Beware a **cache stampede** (many requests rebuilding the same item at once): use locks or serve slightly old data while one request refreshes.
- Never cache personal data where other users could get it (shared CDN caches).

### F. Scaling
- **Vertical scaling:** a bigger server. Easy, but has a limit.
- **Horizontal scaling:** more servers behind a **load balancer**. Needs **stateless** app servers — sessions and files live in Redis, the database or object storage, not on the server.
- Find the **bottleneck** first (usually the database), then fix that: indexes, caching, read replicas, queues.
- Use a **CDN** for static files and cached pages.
- **Rate limit** to protect the system from spikes and abuse.
- **Autoscaling** adds servers on load — set a maximum to control cost.
- Load test before big launches (see the Testing page) to find the bottleneck.

### G. Reliability
- Assume every part will fail. Ask "what happens when X is down?" for each part.
- **Timeouts** on every network call; **retries** with increasing delay and a limit.
- **Circuit breaker:** stop calling a failing service for a while instead of piling up requests.
- **Graceful degradation:** if recommendations are down, show the page without them.
- **No single point of failure** for critical parts: run at least 2 copies across availability zones.
- Know your **RPO** (how much data you can lose) and **RTO** (how long you can be down); they decide how often you back up and how fast you must restore (backup rules: Security page; recovery plans and drills: Enterprise page).
- **Idempotency keys** so retried requests don't double-charge or double-create.
- Run critical workloads in more than one zone; multi-region only when the business truly needs it (it's expensive).

### H. Diagrams and decisions
- Use the **C4 model** for diagrams: Context (system and its users), Containers (apps, databases, queues), Components (inside one app), Code (rarely needed).
- Write an **ADR (Architecture Decision Record)** for every important decision: context, decision, options considered, consequences. Store them in the repo.
- Write a short **design doc** before big features: goal, requirements, design, alternatives, risks. Get it reviewed.
- Every design is a **trade-off**: write what you gave up, not just what you gained.
- Keep diagrams and ADRs up to date; old ones are marked "superseded", not deleted.

---

## 4. Security checks

### Design-level security
- Threat model done on the design (see the Security page).
- Trust boundaries marked; every boundary checks authentication and input.
- Services talk to each other with authentication (not "it's internal so it's safe").
- Least privilege: each service can reach only the data and services it needs.
- Sensitive data stored in as few places as possible, encrypted, and not copied into caches, logs or events without need.

### Reliability and abuse
- Rate limits and size limits on public entry points.
- Queues and retries have limits so one bad message can't loop forever (dead-letter queue).
- Backups are separate from production access, so one hacked account can't delete both.

---

## 5. Review questions

<details><summary>1. Functional vs non-functional requirements?</summary>Functional: what the system does. Non-functional: how well — speed, uptime, scale, security, cost.</details>
<details><summary>2. Roughly how many requests per second is 1 million requests per day?</summary>About 12 per second on average (1,000,000 ÷ 86,400). Plan for peaks of 5–10×.</details>
<details><summary>3. Why start with a modular monolith?</summary>It's simplest to build, test and deploy, while clear modules let you split out services later if you truly need to.</details>
<details><summary>4. When are microservices worth it?</summary>Big teams that need to deploy independently, or parts with very different scaling needs. They add network failures, tracing and data consistency problems.</details>
<details><summary>5. Synchronous vs asynchronous communication?</summary>Sync: the caller waits (REST, gRPC). Async: the caller sends a message and moves on (queues, events) — better for slow work and spikes.</details>
<details><summary>6. What does the outbox pattern solve?</summary>Saving data and publishing an event reliably together: both are written in one database transaction, then the event is published.</details>
<details><summary>7. Why must app servers be stateless to scale horizontally?</summary>So any server can handle any request; sessions and files live in shared stores (Redis, database, object storage).</details>
<details><summary>8. Strong vs eventual consistency?</summary>Strong: everyone sees the latest data immediately (money, inventory). Eventual: copies catch up after a moment (feeds, counts).</details>
<details><summary>9. What is a circuit breaker?</summary>It stops calling a failing service for a while, so requests fail fast instead of piling up.</details>
<details><summary>10. RPO vs RTO?</summary>RPO: how much data you can afford to lose. RTO: how long you can afford to be down.</details>
<details><summary>11. What are the four C4 diagram levels?</summary>Context, Containers, Components, Code.</details>
<details><summary>12. What goes in an ADR?</summary>Context, the decision, options considered, and consequences (trade-offs).</details>
<details><summary>13. What is a cache stampede and how do you prevent it?</summary>Many requests rebuilding the same expired item at once. Prevent with locks, or serve slightly old data while one request refreshes it.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [C4 model](https://c4model.com/) | Current | Simple diagram levels for software architecture |
| [ADR (Architecture Decision Records)](https://adr.github.io/) | Current | Templates for writing down decisions |
| [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/) | Current | Six pillars: operations, security, reliability, performance, cost, sustainability |
| [Google SRE book](https://sre.google/sre-book/table-of-contents/) | Classic | Reliability, SLOs, handling overload |
| [Microsoft — Cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/) | Current | Circuit breaker, cache-aside, outbox and other patterns explained |

More reading:
- *Designing Data-Intensive Applications* by Martin Kleppmann (2nd edition in progress)
- [Martin Fowler — Monolith First](https://martinfowler.com/bliki/MonolithFirst.html)
