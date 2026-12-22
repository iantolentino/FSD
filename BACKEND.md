# Backend

**Backend** = everything that runs on the server: it receives requests, applies the rules, stores data, and sends answers back to the frontend.
Read each section, then test yourself with the review questions.
Sources and what's new are at the bottom.

**Contents:** 1. What backend covers · 2. Build order — first step to last · 3. Best practices (complete list) (A. API design; B. Code structure; C. Database; D. Business logic and background work; E. Errors and logging; F. Code quality and config; G. Performance; H. Testing; I. Payments and integrations; J. Data and analytics) · 4. Security checks (Authorization — who can do what (OWASP #1 web risk, API #1 risk); Authentication; Input and injection; Abuse and resource limits (API #4 risk); Secrets and configuration (OWASP #2 risk: bad configuration); Errors (OWASP #10 risk: poor error handling); Outside code and services (OWASP #3 risk: supply chain); Data protection; Security testing) · 5. Review questions · Sources and what's new

---

## 1. What backend covers

| Area | What it includes |
|------|------------------|
| API | The addresses (endpoints) the frontend calls, e.g., `GET /orders`, `POST /login` |
| Business logic | The rules: prices, discounts, who can do what, workflows |
| Database | Choosing a database, designing tables, migrations, indexes, transactions, vector search, backups |
| Authentication | Who you are: login, sessions, tokens, passwords, passkeys, MFA |
| Authorization | What you're allowed to do: roles, ownership, permissions |
| Background work | Emails, reports, scheduled jobs, queues |
| Payments and integrations | Payment providers, checkout, refunds, webhooks, email/SMS, OAuth with other services, file storage, AI APIs |
| Data and analytics | Reporting SQL, window functions, ETL, data warehouses, dashboards |
| Operations | Logging, monitoring, configuration, deployment, scaling |

---

## 2. Build order — first step to last

Do the steps in this order. Steps 14–17 are the **final full check** before launch, but apply the same rules while you build each feature.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|-------|
| 1. Requirements | List features, users, roles, and what data each feature needs | Features and roles written down | — |
| 2. Data model | Draw the tables and how they connect (e.g., User → Orders → Items) | Diagram reviewed | Database (Section 3C) |
| 3. API design | Write the list of endpoints, inputs and outputs before coding (OpenAPI spec) | Spec agreed with frontend | API design (Section 3A) |
| 4. Project setup | Create the project with TypeScript/Python, linting, formatting, Git, folders by feature | Project runs; checks run before each commit | Code quality and config (Section 3F) |
| 5. CI pipeline | Make tests and checks run automatically on every push | Pipeline runs green | Testing (Section 3H) |
| 6. Config and secrets | Environment variables, `.env.example`, secret storage | App reads config; no secrets in Git | Security: Secrets and configuration (Section 4) |
| 7. Database setup | Create the database, first migration, seed data for development | Migrations run up and down cleanly | Database (Section 3C) |
| 8. Authentication | Login, sign up, sessions, password reset, MFA (use a proven library) | Login works end to end | Security: Authentication (Section 4) |
| 9. Authorization | Roles and ownership checks in one shared place | Every endpoint checks permission | Security: Authorization — who can do what (Section 4) |
| 10. Features | Build each feature: route → service → repository | Feature works with real data | Code structure (Section 3B), Business logic and background work (Section 3D) |
| 11. Errors and logging | One standard error format; structured logs | Every error returns the standard format | Errors and logging (Section 3E) |
| 12. Background jobs | Move slow work (emails, reports) to a queue | Jobs retry safely on failure | Business logic and background work (Section 3D) |
| 13. Payments and integrations | Payments, email, file storage, AI, webhooks | Each integration tested end to end in its test mode | Payments and integrations (Section 3I), Security: Outside code and services (Section 4) |
| 14. Tests | Unit, integration, and permission tests | Tests pass in CI | Testing (Section 3H) |
| 15. Performance check | Fix slow queries and add indexes; load test (see Testing page) | Key endpoints answer fast under load | Performance (Section 3G) |
| 16. API docs | Publish the OpenAPI docs | Docs match the real API | API design (Section 3A) |
| 17. Security check | Go through all of Section 4 | All checks pass | All security checks (Section 4) |
| 18. Staging | Deploy to a test environment with a copy of production setup | Frontend works against staging | — |
| 19. Launch | Deploy to production with backups on | Live; backups tested | Database (Section 3C) |
| 20. Monitor and improve | Watch errors, slow endpoints, costs (see DevOps page) | Alerts active | Errors and logging (Section 3E) |

**Common tools by step:** dbdiagram.io (2) · OpenAPI / Swagger (3, 16) · Node (Hono, NestJS) or Python (FastAPI), ESLint/Ruff (4) · GitHub Actions (5) · PostgreSQL, Prisma/Drizzle/SQLAlchemy (7) · Auth.js, Clerk, Supabase Auth (8) · Zod/Pydantic (10) · pino/structlog, Sentry (11) · BullMQ, Celery, Redis (12) · Vitest/pytest, Testcontainers (14) · k6 (15) · Semgrep, CodeQL, gitleaks, npm audit (17) · Docker, Vercel/Render/AWS (18–19) · OpenTelemetry, Grafana (20)

---

## 3. Best practices (complete list)

### A. API design
- Use nouns for addresses and HTTP verbs for actions: `GET /orders`, `POST /orders`, `PATCH /orders/42`, `DELETE /orders/42`.
- Return the right status code: 200 OK, 201 Created, 204 No Content, 400 Bad input, 401 Not logged in, 403 Not allowed, 404 Not found, 409 Conflict, 422 Invalid data, 429 Too many requests, 500 Server error.
- Lists are paged (`?limit=20&cursor=...`) with a maximum page size.
- Version the API when you make breaking changes (`/v1/...`).
- Write the API spec first (OpenAPI) and keep docs in sync.
- Use consistent naming (all `camelCase` or all `snake_case` in JSON) and ISO dates (`2026-12-20T10:00:00Z`, always UTC).
- Actions that may be retried (payments, orders) accept an **idempotency key**, so a repeated request doesn't charge or create twice.

### B. Code structure
- Three layers: **route** (reads the request, returns the response) → **service** (business rules) → **repository** (database only).
- No database code in routes; no HTTP code in services.
- Group files by feature (`features/orders`, `features/billing`).
- Pass dependencies in (dependency injection) so code is easy to test.
- Keep functions small with clear names.

### C. Database
**Choosing a database**
- Default to **PostgreSQL** (current major version: 18). It handles relational data, JSON (`jsonb`), full-text search and AI vector search (pgvector) in one place.
- Use a NoSQL database (MongoDB, DynamoDB) only for a clear reason, such as huge scale with simple key lookups. Most apps are relational.
- Use **Redis** for caching, sessions, rate limits and queues — not as the main database.
- Access the database through an ORM or query builder (Prisma, Drizzle, SQLAlchemy); know how to read the SQL it generates.

**Designing tables (data modeling)**
- Start from the real things in the business (users, orders, products) and how they connect: one-to-one, one-to-many, many-to-many (with a join table).
- **Normalize:** store each fact in one place (no copying a customer's address into every order). Denormalize only on purpose, for measured speed needs.
- Every table has a **primary key**. Use `bigint` identity or **UUIDv7** (time-ordered, built into PostgreSQL 18 — faster to index than random UUIDs).
- **Foreign keys** keep relations valid; decide what happens on delete (block, cascade, or set null).
- Use **constraints** so bad data can't get in: `NOT NULL`, `UNIQUE`, `CHECK (price >= 0)`.
- Pick the right types: `timestamptz` for time (stored in UTC), integer cents or `numeric` for money (never float), `boolean`, `text`, `jsonb` only for truly flexible data.
- Add `created_at` and `updated_at` to every table.
- Soft delete (`deleted_at`) when records may need to be restored or audited.
- Name consistently: `snake_case`, plural table names (`orders`), foreign keys like `user_id`.

**Migrations**
- Every schema change is a **migration** file in Git — never edit production tables by hand.
- Migrations run automatically in CI/deploy, in order, and can be rolled back.
- Make changes safely on live tables: add a column as nullable first, fill it, then make it required; don't rename or drop columns the running app still uses.
- Seed data for development and tests is scripted, never copied from production.

**Indexes and query speed**
- Index columns you filter, sort or join on, and every foreign key.
- Composite indexes follow the order of the query (`WHERE user_id = ? ORDER BY created_at`) → index on `(user_id, created_at)`.
- Don't index everything — every index slows down writes.
- Use `EXPLAIN ANALYZE` to see how a slow query runs; look for full table scans on big tables.
- Avoid **N+1 queries** (one query per item in a loop) — load related data in one query.
- Select only the columns you need; always page through large lists.
- Turn on slow-query logging (`pg_stat_statements`) and review it regularly.

**Transactions and concurrency**
- Use **transactions** when several changes must all succeed or all fail (create order + reduce stock).
- Prevent two users changing the same row at once: lock the row (`SELECT ... FOR UPDATE`) or use a version number (optimistic locking).
- Keep transactions short; never call outside APIs inside a transaction.
- Use a **connection pool** (PgBouncer or your host's pooler), especially with serverless hosting.

**Vector search for AI (pgvector)**
- Store embeddings in PostgreSQL with the pgvector extension instead of adding a separate vector database at first.
- Use an **HNSW** index by default (fast and accurate); IVFFlat only for very large, rarely changing data where build time or memory matters.
- Filter by user or permissions in the same query, so AI search never returns other users' data.

**Backups and safety**
- Automatic daily backups plus point-in-time recovery; **test restoring** them regularly. (Backup rules for the whole system: Security page; how much data loss and downtime is OK: System design page.)
- Separate databases for development, staging and production; never test on production data.
- Encrypt the database at rest and connect over TLS.
- Plan for growth: read replicas for heavy reading, archiving old data, partitioning very large tables.

### D. Business logic and background work
- All rules that matter (prices, totals, permissions, limits) are calculated on the server — never trust numbers from the frontend.
- Slow work (emails, file processing, reports, AI calls) goes to a background queue.
- Background jobs can safely run twice (idempotent) and retry with increasing delay.

### E. Errors and logging
- All errors use **one standard format** — RFC 9457 "Problem Details" (`type`, `title`, `status`, `detail`).
- Users get a clear message; technical details go only to the logs.
- Logs are structured (JSON) with a **request ID** so you can follow one request across services.
- Log important events: logins, failed logins, permission denials, payments, errors.
- Never log passwords, tokens, card numbers, or full personal data.
- A health check endpoint (`/health`) for monitoring.
- Error tracking, metrics, traces and alerts: see Monitoring and observability on the DevOps page.

### F. Code quality and config
- TypeScript `strict` (or Python type hints + mypy); avoid `any`.
- Validate every input at the edge of the API (Zod/Pydantic): body, query, URL params, headers.
- Settings come from environment variables and are validated at startup (app refuses to start if one is missing).
- Automatic formatting and linting (Prettier/ESLint or Ruff) before every commit.
- Same setup in every environment (Docker), only config differs.

### G. Performance
- Measure first — find slow endpoints and queries before optimizing.
- Fix the database first: indexes, no N+1 queries, only the columns you need (Section 3C).
- Compress responses (gzip/brotli); return only the fields needed; paginate lists.
- Store dates and times in **UTC** (`timestamptz`) and convert to the user's time zone only when showing them.
- Caching, stateless servers and scaling out: see the System design page. Load testing: see the Testing page.

### H. Testing
The full testing guide is on the Testing page. Backend-specific must-haves:
- Integration tests against a real test database (Docker/Testcontainers), not mocks.
- **Permission tests:** user A cannot read or change user B's data; normal users can't call admin endpoints.
- Contract tests or schema checks so the API matches the OpenAPI spec.

### I. Payments and integrations
**Working with any outside service**
- Wrap each service in one module (`payments.service.ts`, `email.service.ts`) so the rest of the code doesn't depend on the vendor directly — easier to test and to switch.
- Every call has a **timeout** and retries with increasing delay; the app still works, or fails clearly, when the service is down.
- Use the vendor's **test mode / sandbox** in development and staging; live keys only in production.
- Store the outside service's IDs (customer ID, payment ID) in your database so you can match records later.
- Watch rate limits and quotas; queue bulk work instead of sending it all at once.
- Read the vendor's changelog — APIs change and old versions get switched off.

**Webhooks (events sent to you by other services)**
- **Verify the signature** of every webhook before trusting it.
- Respond fast (200 OK), then do the work in a background job.
- Webhooks can arrive **twice or out of order** — store the event ID and skip ones already processed.
- Don't trust the webhook body alone for important things: fetch the latest state from the vendor's API (e.g., confirm a payment really succeeded).

**Payments**
- Use a payment provider — **Stripe** internationally, **PayMongo** or **Xendit** in the Philippines (cards, GCash, Maya, bank transfers).
- Use **hosted checkout or the provider's payment form** so card numbers never touch your servers (keeps you out of most PCI DSS work — see the Security page).
- The **server decides the price**: create the payment from your own product data, never from an amount sent by the browser.
- Send an **idempotency key** with every payment request so a retry never charges twice.
- Mark an order paid only after the **webhook confirms** payment — not when the user returns to your success page.
- Handle every state: pending, succeeded, failed, refunded, partially refunded, disputed (chargeback).
- Store money as integers in the smallest unit (centavos/cents) with the currency code.
- Subscriptions: let the provider handle billing cycles, retries for failed cards and customer billing portals.
- Send receipts and keep an audit trail of every payment event.
- Reconcile regularly: your records must match the provider's payouts.

**Email and SMS**
- Use a sending service (Resend, Postmark, SendGrid, Amazon SES; Semaphore or Twilio for SMS in the Philippines) — never send directly from your server.
- Send in a background job; retry on failure.
- Separate transactional email (receipts, password resets) from marketing email; marketing needs consent and an unsubscribe link.
- Set up SPF, DKIM and DMARC for your domain (see the DevOps page).

**Sign in with other services (OAuth)**
- Use a proven library or auth provider; never handle the OAuth steps by hand.
- Ask only for the permissions (scopes) you need.
- Check the `state` parameter (and use PKCE) to block fake login callbacks.
- Store other services' access tokens encrypted; refresh them before they expire.

**File uploads and storage**
- Store files in object storage (S3, Cloudflare R2, Supabase Storage), not on the app server or in the database.
- Upload directly from the browser using **short-lived signed URLs**; your server only approves the upload.
- Files are private by default; share with expiring signed links.
- Check type and size; resize images in the background.


### J. Data and analytics
- Keep **reporting separate from the app**: heavy reports on a read replica or a data warehouse, not the main database.
- Learn **analytics SQL**: `GROUP BY`, `HAVING`, joins on large tables, **window functions** (`ROW_NUMBER`, `LAG`, running totals), CTEs (`WITH`).
- **ETL / ELT:** copy data from the app, payment provider and analytics into one place (BigQuery, Snowflake, ClickHouse, or PostgreSQL for small setups), then transform it with versioned SQL (dbt).
- Keep **events** (what happened) separate from **state** (what is now); events let you answer new questions later.
- Define each metric once (what counts as an "active user"?) and document it.
- Remove or mask personal data before it goes into analytics; follow retention rules.
- Dashboards (Metabase, Looker Studio, Grafana) for business numbers; check numbers against the source regularly.
---

## 4. Security checks

### Authorization — who can do what (OWASP #1 web risk, API #1 risk)
- Every endpoint checks permission on the server — deny by default.
- **Object-level check (BOLA):** when someone asks for `/orders/42`, confirm order 42 belongs to them.
- **Field-level check:** users can't read or change fields they shouldn't (e.g., can't send `"role": "admin"` or `"price": 0` in an update). Only accept fields you allow.
- **Function-level check:** normal users can't call admin endpoints.
- Permission logic lives in one shared place, not copied into every route.

### Authentication
- Use a proven library or service — don't write your own login security.
- Hash passwords with **Argon2id** (OWASP minimum: 19 MiB memory, 2 iterations, 1 thread) or bcrypt. Never store plain or reversibly encrypted passwords.
- Password rules (NIST 2025): at least 15 characters if password-only, 8 with MFA; allow 64+; no forced complexity; block leaked passwords.
- Session cookies: `HttpOnly`, `Secure`, `SameSite`. Short-lived access tokens; refresh tokens rotated and revocable.
- If you use JWTs: check signature, expiry, issuer and audience; never accept `alg: none`.
- Password reset tokens: random, single use, expire in 30–60 minutes; same response whether the email exists or not.
- Log out ends the session on the server; changing the password ends other sessions.
- Rate-limit login, sign-up, password reset and code checks.

### Input and injection
- Validate all input (type, length, format, allowed values) — reject anything else.
- Use parameterized queries or the ORM — never build SQL by joining strings.
- Never pass user input to shell commands, file paths, or `eval`.
- File uploads: check type and size, rename files, store outside the web folder (object storage), scan if possible.
- **SSRF:** if the server fetches a URL the user gives (images, webhooks), allow only approved domains and block internal addresses (`localhost`, `169.254.169.254`, `10.x.x.x`).

### Abuse and resource limits (API #4 risk)
- Rate limits per user and per IP; return 429 when exceeded.
- Limits on request body size, page size, upload size and query complexity.
- Timeouts on every request, database query and outside call.
- Protect business flows from automation (e.g., bots buying all tickets, mass sign-ups).

### Secrets and configuration (OWASP #2 risk: bad configuration)
- Secrets in environment variables or a secret manager — never in code or Git. Commit `.env.example`, never `.env`.
- Scan the repo for leaked secrets (gitleaks / GitHub secret scanning).
- Debug mode off in production; no default passwords; unused endpoints and services removed.
- CORS allows only your own frontend domains — never `*` with cookies.
- HTTPS everywhere; security headers set.
- Database user has only the permissions the app needs (no superuser).

### Errors (OWASP #10 risk: poor error handling)
- Error responses never show stack traces, SQL, file paths or library versions.
- When something fails halfway, data stays consistent (transactions) and the system fails safely (denies access, doesn't grant it).

### Outside code and services (OWASP #3 risk: supply chain)
- Lockfile committed; dependencies updated automatically (Dependabot/Renovate); `npm audit` / `pip-audit` clean of high/critical issues.
- Check new packages before adding them (popular, maintained, correct spelling).
- Docker images from official sources, pinned versions, scanned.
- Treat data from outside APIs as untrusted — validate it like user input.
- Keep a list of all your APIs and versions; remove old ones (API #9 risk: forgotten endpoints).

### Data protection
- Sensitive data encrypted in transit (HTTPS) and at rest (database/disk encryption).
- Collect only the personal data you need; delete it when no longer needed.
- Return only the fields the user should see (don't send whole database rows).
- Follow privacy laws for your users (e.g., GDPR in the EU, Data Privacy Act in the Philippines).
- **Audit log** for important changes (who changed what, when, from where): permission changes, admin actions, payments, data exports and deletes. Append-only, so it can't be edited, and kept for an agreed time.

### Security testing
- Static code scanning in CI (Semgrep or CodeQL).
- Dependency and secret scanning in CI.
- Dynamic scan of staging (OWASP ZAP) before big releases.

---

## 5. Review questions

<details><summary>1. What are the three layers of a backend and what does each do?</summary>Route: reads the request and returns the response. Service: business rules. Repository: database access only.</details>
<details><summary>2. What's the difference between 401 and 403?</summary>401: you're not logged in (or your login is invalid). 403: you're logged in but not allowed.</details>
<details><summary>3. What is BOLA and how do you stop it?</summary>Broken Object Level Authorization: changing an ID to get someone else's data. Check the object belongs to the user on every request.</details>
<details><summary>4. Why use parameterized queries?</summary>User input is sent as data, not as part of the SQL command, so it can't change the query (prevents SQL injection).</details>
<details><summary>5. What's the OWASP minimum for Argon2id?</summary>19 MiB memory, 2 iterations, 1 degree of parallelism.</details>
<details><summary>6. Why store money as integers in cents?</summary>Floating-point numbers cause rounding errors (0.1 + 0.2 ≠ 0.3).</details>
<details><summary>7. What is an idempotency key?</summary>A unique ID sent with a request so that if it's repeated (e.g., network retry), the server does the action only once.</details>
<details><summary>8. What is a transaction used for?</summary>Making several database changes all succeed or all fail together.</details>
<details><summary>9. What is SSRF?</summary>Tricking the server into fetching an internal or unintended URL. Stop it with an allowlist and by blocking internal addresses.</details>
<details><summary>10. What standard error format should APIs use?</summary>RFC 9457 Problem Details (`type`, `title`, `status`, `detail`, content type `application/problem+json`).</details>
<details><summary>11. What is an N+1 query problem?</summary>Running one extra query for every item in a list instead of loading the related data in one query.</details>
<details><summary>12. Why must the server be stateless to scale?</summary>So any copy of the server can handle any request; sessions and files live in shared storage.</details>
<details><summary>13. What does normalization mean?</summary>Each fact is stored in one place only, so updating it never leaves copies out of sync.</details>
<details><summary>14. Why prefer UUIDv7 over random UUIDs for primary keys?</summary>UUIDv7 is time-ordered, so new rows go at the end of the index — faster inserts and lookups. PostgreSQL 18 has <code>uuidv7()</code> built in.</details>
<details><summary>15. How do you find out why a query is slow?</summary>Run <code>EXPLAIN ANALYZE</code> and look for full table scans or missing indexes; check <code>pg_stat_statements</code> for the slowest queries.</details>
<details><summary>16. Two ways to stop two users changing the same row at once?</summary>Lock the row (<code>SELECT ... FOR UPDATE</code>) or use a version number (optimistic locking).</details>
<details><summary>17. Which pgvector index should you use by default?</summary>HNSW. Use IVFFlat only for very large, mostly static data when build time or memory matters.</details>
<details><summary>18. When should an order be marked as paid?</summary>Only after the payment provider's webhook confirms it — not when the user lands on the success page.</details>
<details><summary>19. Why must you handle the same webhook arriving twice?</summary>Providers retry deliveries, so events can repeat or arrive out of order. Store the event ID and skip duplicates.</details>
<details><summary>20. How do you keep card numbers off your servers?</summary>Use the provider's hosted checkout or payment form (Stripe, PayMongo), so card data goes straight to them.</details>
<details><summary>21. How should large file uploads work?</summary>The server creates a short-lived signed URL; the browser uploads straight to object storage.</details>
<details><summary>22. Why shouldn't heavy reports run on the main database?</summary>They slow down the app for users. Run them on a read replica or a data warehouse.</details>
<details><summary>23. What does a window function let you do?</summary>Calculate across related rows without grouping them away — rankings, previous values (LAG), running totals.</details>

---

## Sources and what's new

| Standard | Latest version | What matters here |
|----------|----------------|-------------------|
| [OWASP Top 10](https://owasp.org/Top10/2025/0x00_2025-Introduction/) — top web risks | 2025 | Access control #1; bad configuration #2; supply chain new at #3; poor error handling new at #10 |
| [OWASP API Security Top 10](https://akamai.com/blog/security/owasp-top-10-api-security-risks-2023-edition) — top API risks | 2023 (still current) | BOLA #1; field-level authorization; unrestricted resource use; SSRF; forgotten endpoints |
| [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Current | Argon2id first choice; minimum 19 MiB, 2 iterations, 1 thread |
| [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b/authenticators) — password rules | Rev. 4 (July 2025) | 15 chars password-only, 8 with MFA; no forced complexity |
| [PostgreSQL 18](https://www.postgresql.org/about/news/postgresql-18-released-3142/) | Sept 2025 | Faster reads (async I/O), built-in `uuidv7()`, virtual generated columns |
| [pgvector indexes](https://docs.digitalocean.com/products/vector-databases/postgresql/concepts/vector-search/) | Current | HNSW is the default choice for vector search |
| [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) — API error format | July 2023 | Replaced RFC 7807; standard JSON error format |
| [OWASP ASVS](https://github.com/OWASP/ASVS) — full security checklist | 5.0 (May 2025) | Use for detailed security reviews of big projects |

More reading:
- [Security Boulevard — OWASP API Security Top 10 (2026)](https://securityboulevard.com/2026/12/owasp-api-security-top-10-risks-every-developer-should-know/)
- [Wiz — OWASP API Security risks and fixes](https://wiz.io/academy/owasp-api-security)
- [RFC 9106 — Argon2](https://www.rfc-editor.org/rfc/rfc9106)
- [Wikipedia — Argon2](https://en.wikipedia.org/wiki/Argon2)
