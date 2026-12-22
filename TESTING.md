# Testing

**Testing** = automatically checking that your app does what it should, so you can change code without breaking things.
Read each section, then test yourself with the review questions.
Sources and what's new are at the bottom.

**Contents:** 1. What testing covers · 2. Build order — first step to last · 3. Best practices (complete list) (A. Strategy; B. Static checks; C. Unit tests; D. Integration tests; E. End-to-end tests; F. Non-functional tests; G. Test data; H. CI and test process) · 4. Security checks (Permission tests; Input and login tests; Automated security scanning; Test environment safety) · 5. Review questions · Sources and what's new

---

## 1. What testing covers

| Area | What it includes |
|------|------------------|
| Static checks | TypeScript type checking, linting, formatting — catch mistakes before code even runs |
| Unit tests | One function or class on its own (e.g., price calculation) |
| Integration tests | Several parts working together: API + database, component + data fetching |
| End-to-end (E2E) tests | A real browser clicking through the whole app like a user (sign up, checkout) |
| Contract tests | Frontend and backend agree on the API shape |
| Non-functional tests | Accessibility, performance, load, visual changes, security |
| AI tests (evals) | Checking the quality of LLM answers with sample inputs |
| Process | CI pipeline, coverage, test data, flaky tests, bug fixing |

---

## 2. Build order — first step to last

How to set up testing in a project. Start testing on day one — adding tests later is much harder.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Decide the strategy | Choose what kinds of tests you need and roughly how many of each | Strategy written in the README | Strategy (Section 3A) |
| 2. Static checks | Turn on TypeScript strict mode, ESLint and Prettier | Checks run before every commit | Static checks (Section 3B) |
| 3. Test runner | Install the test tools and write one example test | `npm test` runs and passes | Unit tests (Section 3C) |
| 4. CI pipeline | Run all checks and tests automatically on every push | Pull requests are blocked if tests fail | CI and test process (Section 3H) |
| 5. Test data | Test database in Docker, factories for sample data, a clean reset between tests | Tests don't depend on each other or on production data | Test data (Section 3G) |
| 6. Unit tests | Test business rules as you write them | Every rule has tests for normal, edge and error cases | Unit tests (Section 3C) |
| 7. Integration tests | Test each API endpoint with a real test database; test components with their data | Main endpoints and components covered | Integration tests (Section 3D) |
| 8. Permission tests | Prove users can't see or change other users' data | Tests for every protected endpoint | Security: Permission tests (Section 4) |
| 9. E2E tests | Cover the most important user journeys in a real browser | Sign up, login and main flows pass | End-to-end tests (Section 3E) |
| 10. Accessibility and visual checks | Automatic accessibility scan; screenshot comparison for key pages | No serious accessibility issues | Non-functional tests (Section 3F) |
| 11. Security tests | Dependency, secret and code scanning in CI; scan staging | No high or critical findings | All security checks (Section 4) |
| 12. Performance and load tests | Measure page speed; load test key endpoints | Targets met under expected traffic | Non-functional tests (Section 3F) |
| 13. Before each release | Run everything on staging, then a short manual test of new features | All green; new features checked by a person | CI and test process (Section 3H) |
| 14. After release | Every bug found gets a test that reproduces it before it's fixed | Bug can't come back unnoticed | CI and test process (Section 3H) |

**Common tools:** Vitest or Jest (JS/TS), pytest (Python) · React Testing Library · Playwright (E2E and browser tests) · MSW (fake APIs) · Testcontainers / Docker (test databases) · axe (accessibility) · Lighthouse (speed) · k6 (load) · Semgrep, CodeQL, gitleaks, npm audit (security) · GitHub Actions (CI)

---

## 3. Best practices (complete list)

### A. Strategy
- **Test pyramid:** many fast unit tests, fewer integration tests, a few E2E tests. Fits apps with lots of business logic.
- **Testing trophy:** most effort on integration tests, plus static checks at the base. Fits typical web apps, where bugs happen where parts connect.
- Both agree on the main idea: **the more a test looks like real use, the more you can trust it** — but slower tests should be fewer.
- Test what matters most first: money, login, permissions, data that can't be lost, main user journeys.
- Don't test the framework or libraries themselves — test your code.

### B. Static checks
- TypeScript `strict` mode: catches wrong types before running anything.
- ESLint: catches common bugs and bad patterns.
- Prettier: consistent formatting, so reviews focus on logic.
- Run them before each commit (Husky + lint-staged) and again in CI.

### C. Unit tests
- Test **one behavior per test**, with a clear name: "gives 10% discount when order is over ₱5,000".
- Use the **AAA pattern:** Arrange (set up), Act (run the code), Assert (check the result).
- Test behavior (what goes in and comes out), not internal details — so refactoring doesn't break tests.
- Cover normal cases, **edge cases** (empty, zero, negative, very large, missing) and **error cases**.
- Tests must be **fast** (milliseconds) and **repeatable**: no real network, no real time or random values — fix the clock and the random seed.
- Mock only what you don't control (outside APIs, email, time). Too many mocks means you're testing the mocks.
- Write tests while you code. With **TDD**: write a failing test → make it pass → clean up the code.

### D. Integration tests
- Backend: call the real API endpoint with a **real test database** (Docker/Testcontainers), not a mocked one.
- Frontend: render the component with its real logic and fake only the network (MSW).
- Check what the user or caller sees: status codes, response body, what's saved in the database, what's on screen.
- Test error paths: invalid input (400/422), not logged in (401), not allowed (403), not found (404), outside service down.
- Query the screen the way users and screen readers do: by role and label (`getByRole('button', { name: 'Save' })`), not by CSS class.

### E. End-to-end tests
- Cover only the **critical journeys**: sign up, login, password reset, checkout/payment (test mode), the main feature.
- Use stable selectors (roles, labels, `data-testid`), never fragile ones like long CSS paths.
- Each test creates its own data and doesn't depend on other tests running first.
- Wait for things to appear (Playwright auto-waits) — never use fixed `sleep` delays.
- Run them in Chrome, Firefox and Safari (WebKit), and at a phone screen size.
- Save traces, screenshots and videos on failure so you can see what went wrong.

### F. Non-functional tests
- **Accessibility:** automatic axe scan in E2E or component tests, plus a manual keyboard and screen reader check.
- **Visual regression:** compare screenshots of key pages to catch unexpected layout changes.
- **Performance:** Lighthouse in CI with a budget (fail if the score drops).
- **Load testing:** k6 against staging — how many users can the key endpoints handle, and where do they slow down?
- **Contract tests:** check that API responses still match the OpenAPI spec the frontend relies on.
- **AI features:** an eval set of sample inputs with expected behavior, run on every prompt or model change.

### G. Test data
- Tests use a separate test database — **never production data**.
- Create data with factories/builders (`createUser({ role: 'admin' })`), not shared fixtures that many tests change.
- Reset the database between tests (transactions rolled back, or a fresh schema).
- Use fake but realistic data (Faker), including tricky values: long names, accents (ñ), emoji, empty strings.

### H. CI and test process
- All tests run automatically on every pull request; **no merge if anything fails**.
- Keep the suite fast: run tests in parallel; fast checks first, E2E last.
- **Coverage** shows untested code, but a high number isn't the goal — aim around 80% on business logic and test the risky parts well.
- **Flaky tests** (pass sometimes, fail sometimes) are bugs: fix them or quarantine them immediately. Never just re-run until green.
- Every bug fix starts with a test that reproduces the bug.
- Tests are code: same naming, review and clean-up standards as the app.
- Staging gets a short manual check of new features before release; automated tests don't replace a person looking at it.

---

## 4. Security checks

### Permission tests
- User A cannot read, change or delete user B's data — change the ID in the request and expect 403 or 404.
- Normal users cannot call admin endpoints.
- Users cannot set fields they shouldn't (e.g., sending `"role": "admin"` or `"price": 0`).
- Logged-out requests to protected endpoints return 401.

### Input and login tests
- Send bad input to every endpoint: wrong types, too long, missing fields, SQL and HTML snippets — expect a clean 400/422, never a crash or stack trace.
- Login: wrong password shows the generic message; too many attempts get blocked (429).
- Password reset tokens can't be reused and expire.
- Sessions end on logout.

### Automated security scanning
- **Dependencies:** `npm audit` / `pip-audit` and Dependabot — fail CI on high/critical.
- **Secrets:** gitleaks or GitHub secret scanning — fail CI if a key is committed.
- **Code (SAST):** Semgrep or CodeQL in CI.
- **Running app (DAST):** OWASP ZAP scan against staging before big releases.
- **Headers:** check security headers on staging (securityheaders.com).

### Test environment safety
- Test and staging environments use **test keys** only (payment test mode, sandbox email).
- No real customer data in tests, test logs or screenshots.
- Test accounts are not left active in production.

---

## 5. Review questions

<details><summary>1. What's the difference between the test pyramid and the testing trophy?</summary>Pyramid: mostly unit tests. Trophy: mostly integration tests, with static checks at the base. Both: fewer slow E2E tests, and tests should resemble real use.</details>
<details><summary>2. What does AAA stand for?</summary>Arrange (set up), Act (run the code), Assert (check the result).</details>
<details><summary>3. Why test behavior instead of internal details?</summary>So you can refactor the code without breaking the tests, as long as the result stays the same.</details>
<details><summary>4. Why use a real test database instead of a mock in backend integration tests?</summary>Mocks hide real problems: wrong SQL, missing constraints, transaction bugs. A real database in Docker catches them.</details>
<details><summary>5. Which user journeys deserve E2E tests?</summary>Only the critical ones: sign up, login, password reset, payment/checkout, the main feature.</details>
<details><summary>6. Why never use fixed sleep delays in E2E tests?</summary>They make tests slow and flaky. Wait for the element or state instead (Playwright waits automatically).</details>
<details><summary>7. What is a flaky test and what do you do with it?</summary>A test that sometimes passes and sometimes fails without code changes. Fix it or quarantine it right away; never re-run until green.</details>
<details><summary>8. Is 100% coverage the goal?</summary>No. Coverage only shows what code ran, not whether it was checked well. Aim around 80% on business logic and test risky parts deeply.</details>
<details><summary>9. What's the first thing you do when fixing a bug?</summary>Write a test that reproduces it, so it can never come back unnoticed.</details>
<details><summary>10. What permission tests should every app have?</summary>User A can't access user B's data; normal users can't use admin endpoints; users can't set forbidden fields; logged-out requests get 401.</details>
<details><summary>11. What's the difference between SAST and DAST?</summary>SAST scans your source code. DAST attacks the running app (e.g., OWASP ZAP on staging).</details>
<details><summary>12. How should you query elements in component tests?</summary>By role and accessible name (<code>getByRole</code>), the way users and screen readers find them — not by CSS class.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [The Testing Trophy — Kent C. Dodds](https://kentcdodds.com/blog/the-testing-trophy-and-testing-classifications) | Current | Integration tests give the best return for web apps; tests should resemble real use |
| [Test shapes — Martin Fowler](https://martinfowler.com/articles/2021-test-shapes.html) | 2021 | Pyramid, trophy and honeycomb compared; the right shape depends on where your bugs are |
| [Pyramid or crab? — web.dev](https://web.dev/articles/ta-strategies) | Current | Google's guide to choosing a testing strategy |
| [Vitest 4](https://voidzero.dev/posts/announcing-vitest-4) | Oct 2025 (4.1 in Mar 2026) | Browser Mode is stable: run component tests in a real browser; visual regression with `toMatchScreenshot`; Playwright traces |
| [OWASP ZAP](https://www.zaproxy.org/) | Current | Free DAST scanner for staging |

More reading:
- [Kent C. Dodds — Write tests. Not too many. Mostly integration.](https://kentcdodds.com/blog/write-tests)
- [Smashing Magazine — Long live the test pyramid](https://www.smashingmagazine.com/2023/09/long-live-test-pyramid/)
- [InfoQ — Vitest 4 Browser Mode](https://www.infoq.com/news/2025/12/vitest-4-browser-mode)
