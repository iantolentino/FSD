# Frontend + UI/UX

**Frontend** = everything the user sees and touches in the browser. **UI/UX** = deciding what it looks like (UI) and making it easy and pleasant to use (UX).
Read each section, then test yourself with the review questions.
Sources and what's new are at the bottom.

**Contents:** 1. What frontend covers · 2. Build order — first step to last · 3. Best practices (complete list) (A. Page structure (HTML); B. Accessibility — usable by everyone (WCAG 2.2 level AA); C. Page speed (Google Core Web Vitals); D. Text and fonts; E. Design consistency; F. Screen states; G. Forms; H. Search engines and link previews (SEO); I. Code quality; J. Testing; K. UI/UX design; L. How the web works; M. Languages, regions and time; N. Product analytics and experiments) · 4. Security checks (Stop malicious scripts (XSS); Browser safety settings (security headers — OWASP #2 risk: bad configuration); Secrets and sessions; Outside code you depend on (supply chain — OWASP #3 risk, new in 2025); Login screens; Permissions (OWASP #1 risk); Links and redirects) · 5. Review questions · Sources and what's new

---

## 1. What frontend covers

| Area | What it includes |
|------|------------------|
| Public sites | Home, about, pricing, blog, contact, privacy/terms pages, 404 page |
| Login screens | Log in, sign up, forgot/reset password, 2-step code (MFA), passkey |
| Forms | Contact, checkout, sign-up steps, settings, search |
| Data screens | Tables, dashboards, lists, detail pages, filters, page numbers, charts |
| Shared parts | Header and menu, footer, sidebar, pop-ups, notifications, loading and error messages |
| Design and UX | User research, page organization, wireframes, visual design, usability testing, Figma |
| How the web works | URLs, DNS, HTTP and status codes, HTTPS, cookies, browser storage, CORS, caching, rendering, the event loop |
| Languages and analytics | Date, number and money formats, translations, time zones, product analytics, A/B tests |
| Under the hood | HTML, CSS, JavaScript/TypeScript, calling the backend, page speed, accessibility, browser security |

---

## 2. Build order — first step to last

Do the steps in this order. Steps 14–18 are the **final full check** before launch, but apply the same rules while you build each page — don't save them all for the end.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|-------|
| 1. Plan | Write who the users are, what pages are needed, and what each page must do; choose how pages are rendered (static, server, client) | Page list, user goals and rendering choice written down | UI/UX design (Section 3K), How the web works (Section 3L) |
| 2. Sitemap and user flows | List every page and how users move between them (e.g., Home → Pricing → Sign up) | Every page and path is mapped | UI/UX design (Section 3K) |
| 3. Wireframes | Rough black-and-white layout of each page, no colors yet | Layout of every key page agreed | UI/UX design (Section 3K) |
| 4. Design system | Decide colors, fonts, sizes, spacing, buttons, inputs | Design tokens and basic components designed | Text and fonts (Section 3D), Design consistency (Section 3E) |
| 5. Final designs | Full designs for phone and desktop, including every screen state | Designs approved; tested with 5 users | Design consistency (Section 3E), Screen states (Section 3F), UI/UX design (Section 3K) |
| 6. Project setup | Create the project with TypeScript, linting, formatting, Git, folders by feature | Project runs; checks run before each commit | Code quality (Section 3I) |
| 7. CI pipeline | Make tests and checks run automatically on every push | Pipeline runs green | Testing (Section 3J) |
| 8. Tokens in code | Put the design tokens into code once | Theme file done; dark mode works | Design consistency (Section 3E) |
| 9. Base components | Buttons, inputs, pop-ups, tables, notifications | Components pass keyboard and accessibility checks | Accessibility (Section 3B), Design consistency (Section 3E) |
| 10. Layout | Header, footer, menu, sidebar, page container | Works on phone, tablet, desktop | Design consistency (Section 3E) |
| 11. Pages (fake data) | Build each page with sample data first | Every page matches the design | Page structure (Section 3A) |
| 12. Connect to the backend | Replace sample data with real data | Real data shows; all screen states work | Screen states (Section 3F), Code quality (Section 3I) |
| 13. Forms and login | Build forms and connect login | Forms submit; login works end to end | Forms (Section 3G), Security: Login screens (Section 4) |
| 14. Tests | Component and end-to-end tests | Tests pass in CI | Testing (Section 3J) |
| 15. Accessibility check | Keyboard, screen reader, automatic scan | WCAG 2.2 AA met | Accessibility (Section 3B), Testing (Section 3J) |
| 16. Speed check | Measure and fix load and response time | Core Web Vitals targets met | Page speed (Section 3C) |
| 17. SEO | Titles, descriptions, link previews, sitemap | Lighthouse SEO 100; sitemap submitted | SEO (Section 3H) |
| 18. Security check | Go through all of Section 4 | All checks pass | All security checks (Section 4) |
| 19. Staging and review | Deploy to a test site; others test on real devices | Bugs fixed; approved | — |
| 20. Launch | Deploy to production | Site live on HTTPS | — |
| 21. Monitor and improve | Watch errors, speed and user behavior | Error and speed tracking active | — |

**Common tools by step:** Figma (3–5) · Next.js, ESLint, Prettier, Husky, Git (6) · GitHub Actions (7) · Tailwind, CSS variables (8) · shadcn/ui (9) · TanStack Query, Zod (12) · React Hook Form, Auth.js (13) · Vitest, Testing Library, Playwright (14) · axe, Lighthouse, NVDA (15) · PageSpeed Insights (16) · Search Console (17) · securityheaders.com, npm audit (18) · Vercel (19–20) · Sentry, analytics (21)

---

## 3. Best practices (complete list)

### A. Page structure (HTML)
- Use the right tag for the job: `button` for actions, `a` for links, `nav` for menus, `main` for main content, `table` for tables.
- Only one main title (`h1`) per page; headings go in order (h1 → h2 → h3), no skipping.
- Every image has `alt` text describing it (or `alt=""` if it's only decoration).
- Set the page language: `<html lang="en">`.

### B. Accessibility — usable by everyone (WCAG 2.2 level AA)
> In the EU, this is the law for consumer websites since 28 June 2025 (European Accessibility Act).

- Text is easy to read against its background (contrast at least 4.5 : 1).
- The whole site works with the keyboard only (Tab, Enter, Esc).
- You can always see which element is selected (visible focus outline). Sticky headers must not cover it.
- Buttons and links are at least **24×24 px** (44×44 px is better on phones).
- Don't use color alone to show meaning (errors need text or an icon, not just red).
- Videos have captions; animations can be turned off (respect the "reduce motion" setting).
- Form labels → see 3G. Login without puzzles → see Section 4. How to test → see 3J.

### C. Page speed (Google Core Web Vitals)
- Main content shows in **2.5 seconds or less** (LCP).
- Page reacts to clicks/taps in **0.2 seconds or less** (INP).
- Nothing jumps around while loading (CLS **0.1 or less**) — always set image width/height.
- Use modern image formats (WebP/AVIF) and correctly sized images.
- Load images and code below the screen only when needed (lazy loading).
- Split JavaScript so each page loads only what it needs.
- Measure with PageSpeed Insights and real-user data, not only on your fast computer.

### D. Text and fonts
- Body text at least 16px; inputs at least 16px on phones (otherwise iPhone zooms in).
- Line spacing 1.5–1.7 for paragraphs; 60–75 characters per line.
- One consistent size scale for headings.
- Use `rem` units so text grows when users zoom.
- Max 2 font families; load them without blocking text (`font-display: swap`).

### E. Design consistency
- Colors, spacing, corner radius and fonts are defined once (design tokens) and reused.
- Spacing follows an 8px grid (8, 16, 24, 32…).
- One main accent color, the rest neutral; supports dark mode.
- Use a tested component library (e.g., shadcn/ui) instead of building menus and pop-ups from scratch.
- Works on phone (375px), tablet (768px) and desktop (1280px+).

### F. Screen states
- **Loading:** show a placeholder outline (skeleton), not a blank screen.
- **Empty:** explain why it's empty and what to do next.
- **Error:** say what went wrong in plain words and offer "Try again". The page keeps working when the internet drops or a request fails.
- **Success:** confirm the action worked (message or notification).
- Buttons are disabled with "Saving…" while a request is running (prevents double clicks).

### G. Forms
- One column, visible labels above the inputs.
- Never use the grey placeholder text as the label.
- Set the right input type so phones show the right keyboard (`email`, `tel`, numbers).
- Set `autocomplete` so browsers and password managers can fill it in (login: `username`, `current-password`; sign up: `new-password`).
- Check input when the user leaves the field, not on every key press.
- Error messages say what's wrong **and how to fix it**, right under the field.
- Never erase what the user typed after an error.
- Button says the action ("Create account", "Send message"), not "Submit".
- Mark optional fields "(optional)"; remove fields you don't really need.

### H. Search engines and link previews (SEO)
- Public pages are rendered on the server (SSR/SSG), so Google sees the content.
- Every page has its own title (50–60 characters) and description (140–160 characters).
- Canonical tag (tells Google the main address of the page).
- Open Graph image and title, so links look good when shared.
- Clean addresses: `/blog/how-to-file-taxes`, not `/post?id=123`.
- `sitemap.xml` and `robots.txt` exist.

### I. Code quality
- TypeScript with `strict` mode; avoid `any`.
- Check data from the backend and forms with a validation library (Zod).
- Group files by feature (`features/auth`, `features/billing`).
- Automatic formatting and linting (Prettier, ESLint) before every commit.

### J. Testing
The full testing guide is on the Testing page. Frontend-specific must-haves:
- Component tests (React Testing Library) and E2E tests for login and main flows (Playwright).
- Accessibility: automatic scan (axe) plus a manual screen reader test (NVDA on Windows, VoiceOver on Mac/iPhone).
- Test in Chrome, Safari and Firefox, and on a real phone.

### K. UI/UX design
**Understand users first**
- Talk to real users before designing: what are they trying to do, what frustrates them today?
- Write the main user goals and tasks (e.g., "a clinic owner books a staff shift in under 1 minute").
- Organize pages and menus the way users think, not the way the database is built (information architecture). Use the words your users use.

**Visual design basics**
- **Hierarchy:** the most important thing on the screen is the biggest, boldest or highest. One primary button per screen.
- **Alignment:** everything lines up to a grid; left-align text.
- **Proximity:** related items sit close together; unrelated items have more space between them.
- **Contrast:** important things stand out; everything else stays calm and neutral.
- **White space:** empty space is not wasted — it makes the page easier to read and feel premium.
- **Consistency:** the same thing always looks and behaves the same way everywhere.

**Usability rules (Nielsen's 10 heuristics — the industry standard checklist)**
1. Show what's happening (loading, saved, step 2 of 3).
2. Use the user's words and real-world conventions, not technical terms.
3. Let users undo, cancel and go back easily.
4. Be consistent with your own app and with common patterns users already know.
5. Prevent errors before they happen (disable invalid options, confirm deletes).
6. Show options instead of making users remember them.
7. Add shortcuts for frequent users without confusing new users.
8. Keep screens minimal — remove anything not needed.
9. Error messages: plain language, say what happened and how to fix it.
10. Help should be easy to find and focused on tasks, but the design should need little explanation.

**Avoid AI slop (what makes a design look generated)**
- Avoid: purple-blue gradients everywhere, glowing blobs, glass cards, three identical cards with emoji icons, everything centered, fake dashboards and stock 3D people.
- Avoid copy like "Unlock", "Elevate", "Seamless", "Revolutionize", "Supercharge", "Next-level", and vague claims with no numbers.
- Instead: specific headlines (who + result), real numbers, real screenshots and photos, varied layouts, one accent color, and copy that sounds like a person talking.
- Study well-crafted sites: Stripe, Linear, Vercel, Notion, Basecamp, Cal.com.

**Testing designs**
- Test with **5 users** per round: watch them try real tasks without helping them. Five users find most of the big problems; fix them, then test again with 5 new people.
- If you have very different user groups (e.g., admins and customers), test 3–5 from each.
- Test early with wireframes or clickable prototypes — changing a design is cheaper than changing code.

**Working in Figma**
- Build with components and variants (button: primary/secondary, default/hover/disabled) and auto layout.
- Use the same tokens (colors, spacing, fonts) as the code.
- Hand off designs with all states and screen sizes, plus notes on behavior.

### L. How the web works
- **URL** parts: `https://` (protocol) `shop.example.com` (domain) `/products/42` (path) `?sort=price` (query) `#reviews` (fragment).
- **What happens when you open a page:** DNS turns the domain into an IP → the browser connects and sets up HTTPS (TLS) → sends an HTTP request → the server responds → the browser parses HTML, loads CSS and JS, builds the page and paints it.
- **HTTP** is request/response:
  - Methods: `GET` (read), `POST` (create), `PUT`/`PATCH` (update), `DELETE` (remove).
  - Status codes: **2xx** success (200 OK, 201 Created, 204 No Content), **3xx** redirect (301 permanent, 302/307 temporary, 304 not modified), **4xx** your mistake (400, 401 not logged in, 403 not allowed, 404, 429 too many requests), **5xx** server's mistake (500, 502, 503).
  - Headers carry extra info: `Content-Type`, `Authorization`, `Cache-Control`, `Set-Cookie`.
- **HTTP versions:** HTTP/1.1 (one request at a time per connection), HTTP/2 (many at once on one connection), HTTP/3 (runs over QUIC, faster on bad mobile networks; used by roughly a third or more of websites). Your host or CDN usually turns these on for you.
- **HTTPS/TLS** encrypts traffic and proves the site is who it says it is (certificate).
- **Cookies:** small values the browser sends back on every request to that site; used for sessions. Flags `HttpOnly`, `Secure` and `SameSite` control safety (see Section 4).
- **Browser storage:** `localStorage` (stays), `sessionStorage` (until the tab closes), IndexedDB (large data). Never store secrets or tokens there.
- **Same-origin policy:** a page can only read responses from its own origin (protocol + domain + port). **CORS** is how a server allows other origins.
- **Caching:** the browser and CDN keep copies based on `Cache-Control` and `ETag` headers.
- **Rendering choices:** client-side (CSR: browser builds the page), server-side (SSR: server sends ready HTML), static (SSG: built ahead of time), and mixes of these. SSR/SSG are better for SEO and first load.
- **The event loop:** JavaScript runs on one main thread; long tasks freeze the page. Use `async`/`await` for network calls and move heavy work off the main thread (web workers).
- **Real-time:** polling (ask repeatedly), Server-Sent Events (server pushes updates), WebSockets (two-way).
- **Browser dev tools:** Elements, Console, Network (see every request, status and timing), Performance, Application (cookies, storage), Lighthouse.

### M. Languages, regions and time
- Even a one-language app should format **dates, numbers and money** for the user's locale with `Intl` (`Intl.DateTimeFormat`, `Intl.NumberFormat`) — e.g., ₱1,250.00.
- Show times in the user's time zone; the backend stores UTC.
- If you support several languages: keep all text in translation files (i18next, next-intl, FormatJS), never hard-coded; use keys, not English sentences, as IDs.
- Handle plurals and word order with the library (ICU messages), not string joining.
- Leave room for longer text (German and Filipino can be 30%+ longer than English).
- Set `<html lang>` per language and `hreflang` links for SEO; support right-to-left (`dir="rtl"`) if you add Arabic or Hebrew.

### N. Product analytics and experiments
- Decide the few **key metrics** first (sign-ups, activation, retention, conversion), then track the events that measure them.
- Name events consistently (`signup_completed`, `checkout_started`) and document them in a tracking plan.
- Ask for consent before analytics cookies where the law requires it (see the Security page); don't send personal data to analytics.
- Prefer privacy-friendly tools (Plausible, PostHog self-hosted) or server-side tracking where possible.
- **A/B tests:** change one thing, decide the success metric and sample size **before** starting, run until the planned end, and don't stop early when it "looks good".
- Use feature flags to run experiments (see the DevOps page) and remove losing variants afterwards.

---

## 4. Security checks

### Stop malicious scripts (XSS)
- Never insert user text as raw HTML (`innerHTML`, `dangerouslySetInnerHTML`). If you must, clean it first with DOMPurify.
- Add a **Content Security Policy (CSP)** — a rule telling the browser which scripts may run. Test it in "report-only" mode first, then turn it on.
- Turn on **Trusted Types** in the CSP — it blocks unsafe HTML insertion. Works in all major browsers since early 2026.

### Browser safety settings (security headers — OWASP #2 risk: bad configuration)
- `Strict-Transport-Security` — always use HTTPS.
- `X-Content-Type-Options: nosniff` — browser won't guess file types.
- `frame-ancestors` in the CSP — other sites can't embed yours in a hidden frame (clickjacking).
- `Referrer-Policy` and `Permissions-Policy` set.
- Users never see technical error details or code traces (OWASP #10 risk: poor error handling).
- Check your site at securityheaders.com.

### Secrets and sessions
- No secret keys in frontend code — anything sent to the browser can be read by anyone.
- Some keys must be visible in the browser (e.g., maps). Use a separate key for that, limited to your website address and the APIs it needs, with a spending limit. Moving it to an env file doesn't hide it.
- Store login sessions in secure cookies (`HttpOnly`, `Secure`, `SameSite`), not in `localStorage`.
- Protect forms and actions against **CSRF** (fake requests sent from another site using the user's cookies) — `SameSite` cookies help, plus CSRF tokens from your framework.
- Don't put personal data in page addresses (URLs).

### Outside code you depend on (supply chain — OWASP #3 risk, new in 2025)
- Commit the lockfile and install with `npm ci`.
- Automatic update alerts on (Dependabot or Renovate); `npm audit` shows no high/critical problems.
- Scripts loaded from a CDN use **Subresource Integrity** (`integrity="..."`) so a changed file is blocked.
- Before adding a package, check it's popular, maintained, and spelled correctly (fake look-alike packages exist).
- Remove packages you no longer use.

### Login screens
- Error message never reveals which part was wrong: "Incorrect email or password."
- Paste and password managers work (autocomplete values in 3G).
- Password rules (NIST, July 2025): at least **15 characters** if the password is the only login factor, **8** if there's also a 2-step code; allow at least 64; **no forced symbol/uppercase rules**; block known leaked passwords.
- Offer passkeys or 2-step verification.
- No puzzle CAPTCHAs (WCAG 2.2 rule) — use invisible checks like Cloudflare Turnstile.
- Too many failed attempts are slowed down or blocked (server does it; test it).

### Permissions (OWASP #1 risk)
- Hiding a button is not protection. Important rules (prices, permissions) are checked on the server for every action.
- Test it: change an ID in the address bar — you must get "not allowed", not someone else's data.

### Links and redirects
- After login, only redirect to your own site's pages (block `?next=https://other-site.com`).
- Links that open a new tab use `rel="noopener noreferrer"`.

---

## 5. Review questions

<details><summary>1. What are Google's three page-speed targets?</summary>Main content in 2.5s (LCP), response to clicks in 0.2s (INP), layout shift 0.1 or less (CLS).</details>
<details><summary>2. Minimum button/link size in WCAG 2.2?</summary>24×24 px (44×44 px recommended on phones).</details>
<details><summary>3. Minimum password length: password only vs. with a 2-step code?</summary>15 characters alone; 8 with a 2-step code (NIST 2025).</details>
<details><summary>4. Why is hiding an admin button not enough?</summary>Anyone can call the server directly. The server must check permission every time.</details>
<details><summary>5. What does Subresource Integrity protect against?</summary>A file on a CDN being changed by an attacker; the browser refuses to run it.</details>
<details><summary>6. Where should login sessions be stored?</summary>In secure cookies (HttpOnly, Secure, SameSite), not localStorage.</details>
<details><summary>7. Why must login allow paste?</summary>So password managers work, and accessibility rules say users shouldn't have to memorize and retype.</details>
<details><summary>8. What 4 states should every screen have?</summary>Loading, empty, error, success.</details>
<details><summary>9. Why must phone inputs be at least 16px?</summary>iPhones zoom in on smaller inputs.</details>
<details><summary>10. What's the safe way to show user-written HTML?</summary>Show it as plain text; if HTML is needed, clean it with DOMPurify first.</details>
<details><summary>11. What is CSRF?</summary>Another site tricking the user's browser into sending a request to your site with their cookies. Stop it with SameSite cookies and CSRF tokens.</details>
<details><summary>12. Which OWASP 2025 risks are new?</summary>#3 Software supply chain failures (outside packages) and #10 Mishandling of exceptional conditions (poor error handling).</details>
<details><summary>13. How many users should you test a design with, and why?</summary>5 per round: they find most of the big problems; fix them and test again. 3–5 per group if user groups are very different.</details>
<details><summary>14. Name 5 of Nielsen's 10 usability heuristics.</summary>Show system status; use the user's language; undo/cancel; consistency; prevent errors; recognition over recall; shortcuts; minimal design; helpful error messages; help and documentation.</details>
<details><summary>15. What happens when you type a URL and press Enter?</summary>DNS finds the IP → connection and HTTPS (TLS) setup → HTTP request → server response → browser parses HTML, loads CSS/JS, builds and paints the page.</details>
<details><summary>16. What's the difference between 401 and 403?</summary>401: not logged in (who are you?). 403: logged in but not allowed.</details>
<details><summary>17. What does CORS do?</summary>Lets a server say which other origins may read its responses. Without it, the browser's same-origin policy blocks them.</details>
<details><summary>18. CSR vs SSR vs SSG?</summary>CSR: the browser builds the page with JS. SSR: the server sends ready HTML per request. SSG: HTML built ahead of time. SSR/SSG are better for SEO and first load.</details>
<details><summary>19. Why should JavaScript avoid long tasks?</summary>JS runs on one main thread; a long task freezes clicks and typing (bad INP). Split work, use async, or move it to a web worker.</details>
<details><summary>20. How should you show money and dates to users?</summary>Format them with `Intl` for the user's locale and time zone (e.g., ₱1,250.00); store times in UTC.</details>
<details><summary>21. What's the most common A/B testing mistake?</summary>Stopping early when results look good. Decide the metric and sample size first and run to the planned end.</details>

---

## Sources and what's new

| Standard | Latest version | What's new that matters here |
|----------|----------------|------------------------------|
| [OWASP Top 10](https://owasp.org/Top10/2025/0x00_2025-Introduction/) — top web risks | 2025 | Permissions still #1; bad configuration up to #2; outside packages new at #3; poor error handling new at #10 |
| [OWASP ASVS](https://github.com/OWASP/ASVS) — full security checklist | 5.0 (May 2025) | Covers CSP, SRI and security headers in detail; use it for big projects |
| [WCAG](https://w3.org/WAI/standards-guidelines/wcag/new-in-22/) — accessibility rules | 2.2 | 24×24px targets, focus not hidden, no puzzles at login |
| [European Accessibility Act](https://www.siteimprove.com/blog/european-accessibility-act-what-june-2025-deadline-means/) | In force 28 June 2025 | Accessibility is law for EU consumer sites |
| [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b/authenticators) — password rules | Rev. 4 (July 2025) | 15 chars password-only, 8 with MFA; no forced complexity |
| [Core Web Vitals](https://web.dev/articles/defining-core-web-vitals-thresholds) — page speed | Current | Targets unchanged |
| [Nielsen's 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | Since 1994, still the standard | The checklist used by UX teams to review designs |
| [Testing with 5 users (NN/g)](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) | Still the guideline | Many small tests beat one big test |
| [Trusted Types](https://caniuse.com/trusted-types) | Baseline early 2026 | Now supported in Chrome, Edge, Firefox 148+, Safari 26+ |

More reading:
- [The Register — OWASP 2025 list](https://www.theregister.com/2025/11/11/new_owasp_top_ten_broken/)
- [OWASP CSP Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html)
- [MDN — Content Security Policy](https://developer.mozilla.org/docs/Web/Security/CSP)
- [web.dev — Trusted Types](https://web.dev/articles/trusted-types)
- [WebAIM — WCAG 2.2](https://webaim.org/standards/wcag/wcag22)
- [Mozilla — Ship Trusted Types (Firefox 148)](https://bugzilla.mozilla.org/show_bug.cgi?id=1994690)
