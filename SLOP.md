# Anti-slop rules

**AI slop** = work that looks finished but wasn't understood, checked or needed.
The AI follows these rules while building. `audit` and `review` use them to check code from anyone, human or AI.

**Contents:** 1. Before writing code · 2. While writing · 3. Before saying "done" · 4. What to look for · 5. How to judge

---

## 1. Before writing code

1. **Understand the request.** Say the goal and what will count as working. If two readings lead to different products, ask. Otherwise state the assumption and continue.
2. **Read before writing.** Open the files you'll change, what calls them, and one similar feature in the project.
3. **Search for existing code first:** helpers, components, types, tables, routes. Extend them instead of making a second version.
4. **Check that things exist.** For every new package: look it up in the official registry, check the exact name, publisher, age, downloads, license and last release. A similar-looking or brand-new package is a warning. Never install a name from memory alone.
5. **Check the API for the installed version** in its docs or its source code. Don't guess function names, options or settings.
6. **Choose the smallest change** that fully solves the problem. A new dependency needs a reason.

## 2. While writing

- Match the project's style, names, folders and libraries.
- **No fakes presented as real:** no made-up data, statistics, reviews, logos, success messages or "simulated" calls in finished work. If something must be faked, label it in the interface and in your report.
- **No dead ends:** every button, link, form and setting works, or it isn't there.
- **No hidden errors:** don't catch an error and ignore it, return empty data, or show success. Handle it or let it surface.
- **No shortcuts to get past a check:** don't turn off lint or type rules, use `any` to silence an error, skip validation, or widen permissions.
- **Tests are evidence.** Never delete, skip or loosen a test, or write code just for the test's input, to make it pass. If the test itself seems wrong, stop, explain, and ask.
- Escape output for where it goes: HTML, SQL, shell, and **logs** (remove line breaks from user input). AI-written code often misses cross-site scripting and log injection.
- Comments explain **why**. Don't describe the obvious, and don't leave notes about the edit ("updated to fix bug").
- Don't touch unrelated code. Mention other problems instead of fixing them quietly.

## 3. Before saying "done"

Report with this proof. Only claim what you ran in this session.

| Claim | Proof needed |
|-------|--------------|
| "Tests pass" | The command and its result, including failures and skips |
| "It builds" | The build and type check commands and their result |
| "The page works" | Opened and used it, including an error case and a phone width |
| "It looks right" | The page was opened at 375px and desktop width: nothing cut off or overlapping, no sideways scrolling |
| "Bug fixed" | A test or steps that failed before and pass now |
| "It's faster" | Numbers before and after, measured the same way |
| "It's secure" | Don't claim this. Name the checks done and what wasn't checked |

- Couldn't run something? Say **"Not verified:"**, why, and how the user can check it.
- Read your full diff once as a reviewer. Remove leftover debug code, unused files and unused code you added.
- List: what changed, proof, what isn't verified, and decisions the user should know about.

## 4. What to look for

| Type | Signs |
|------|-------|
| **Fake or unfinished** | Placeholder text, mock data in live paths, `TODO` in main flows, functions that always return success, buttons with no action, example keys or URLs |
| **Hidden failure** | Empty `catch`, errors turned into empty lists, CI steps that ignore failures, disabled checks |
| **Weak tests** | No assertions, only checks that something exists, mocks the thing it should test, skipped tests, snapshots nobody reads, copies the code's logic |
| **Invented** | Packages, functions, settings or environment variables that don't exist; README steps that don't work |
| **Copied** | The same logic in several places, two components for one job, two libraries for one job |
| **Not connected** | Files nobody imports, routes nobody calls, a validation or permission function that exists but isn't used |
| **Overbuilt** | Layers with one use, options nobody sets, checks for cases that can't happen |
| **Inconsistent** | Each file has its own style, error format or way to load data |
| **Surface only** | Checks in the browser but not on the server; security headers named in docs but not sent |
| **Generic design** | Gradients, glowing shapes, the same card for everything, number cards and welcome banners nobody asked for, emoji icons, vague copy. Full list: FRONTEND.md, "Avoid AI slop" |
| **Empty docs** | Long README with claims the code doesn't support, comments that repeat the code |

**Useful commands** (use what the project already has; ask before installing anything): search for `TODO|FIXME|mock|placeholder|lorem|not implemented|example.com`, skipped tests (`.skip`, `xit`, `@pytest.mark.skip`), disabled checks (`eslint-disable`, `@ts-ignore`, `# noqa`, `# type: ignore`), unused code (`knip`, `vulture`) and repeated code (`jscpd`).

## 5. How to judge

- A search result is a **lead, not a finding**. Open the code and check that it's real, reachable and harmful.
- Fine as it is: mocks inside tests, labeled demos, `example.com` in docs, a `TODO` with a ticket, an ignored error with a good reason written next to it.
- **Judge the code, not who wrote it.** Don't guess or claim that something was written by AI.
- Severity comes from the effect: fake payment success is Critical; a comment that repeats the code is Low.
- Group repeated small problems into one finding with a few examples.

---

## Sources

- [Package hallucinations study, USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen): AI models suggest packages that don't exist (at least 5.2% for commercial models and 21.7% for open-source models in this study).
- [ImpossibleBench](https://arxiv.org/abs/2510.20270): AI agents may change tests or work around them instead of fixing the problem.
- [Veracode 2026 GenAI Code Security Report](https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk): cross-site scripting (15% passed) and log injection (12% passed) are the weakest areas.
