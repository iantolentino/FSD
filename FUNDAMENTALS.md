# Programming fundamentals

**Programming fundamentals** = the skills under every other page: writing clean, readable code, structuring it well, choosing the right data structures and algorithms, and knowing your language deeply. Big companies test these in interviews and expect them in every pull request.
Team rules for code review are on the Team page; testing is on the Testing page.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What programming fundamentals cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Clean code; B. Design principles; C. Design patterns; D. Data structures; E. Algorithms and Big O; F. Problem solving; G. Language skills; H. Refactoring and debugging) · 4. Security checks (Secure coding habits) · 5. Review questions · Sources and what's new

---

## 1. What programming fundamentals cover

| Area | What it includes |
|------|------------------|
| Clean code | Naming, small functions, readability, comments, formatting |
| Design principles | SOLID, DRY, KISS, YAGNI, separation of concerns, composition |
| Design patterns | Common solutions: strategy, factory, adapter, observer, repository, dependency injection |
| Data structures | Arrays, hash maps, sets, stacks, queues, trees, graphs, heaps |
| Algorithms | Big O, sorting, searching, recursion, two pointers, BFS/DFS, dynamic programming |
| Language skills | TypeScript/JavaScript (and Python) in depth: types, async, errors, modules |
| Debugging | Reproducing, reading errors, debuggers, narrowing down |
| Refactoring | Improving code safely in small steps |

---

## 2. Build order — first step to last

How to write a piece of code properly, from understanding to a clean, merged change.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Understand | Restate the problem, inputs, outputs and edge cases | You can explain it in two sentences | Problem solving (Section 3F) |
| 2. Choose data structures | Pick structures that make the main operations fast | Main operations' Big O known | Data structures (Section 3D) |
| 3. Choose the approach | Simplest algorithm that meets the size and speed needs | Approach and its Big O written | Algorithms and Big O (Section 3E) |
| 4. Write tests first (or alongside) | Cases for normal, edge and error input | Tests fail for the right reason | Problem solving (Section 3F) |
| 5. Write the code | Clear names, small functions, typed | Tests pass | Clean code (Section 3A), Language skills (Section 3G) |
| 6. Structure it | Separate concerns; apply a pattern only if it simplifies | Each module has one job | Design principles (Section 3B), Design patterns (Section 3C) |
| 7. Handle errors | Validate input; handle and report failures clearly | Errors tested | Language skills (Section 3G) |
| 8. Refactor | Clean up with tests green | Code reads like a short story | Refactoring and debugging (Section 3H) |
| 9. Self-review | Read your diff as a reviewer would | Ready for review | Clean code (Section 3A) |

**Common tools:** TypeScript, ESLint, Prettier · VS Code / JetBrains debugger · Chrome DevTools · Python + Ruff, mypy · LeetCode / NeetCode (algorithm practice)

---

## 3. Best practices (complete list)

### A. Clean code
- **Names say what things are:** `unpaidInvoices`, not `data2`; functions are verbs (`calculateTotal`); booleans read as questions (`isActive`, `hasAccess`).
- **Small functions** that do one thing; if you need "and" to describe it, split it.
- Few parameters (≤3); pass an object for more.
- **Return early** instead of deep nesting.
- No magic numbers or strings: use named constants (`MAX_LOGIN_ATTEMPTS = 5`).
- Comments explain **why**; the code shows what. Delete commented-out code (Git remembers it).
- Consistent formatting, enforced by a tool (Prettier, Ruff).
- Keep functions pure where possible (same input → same output, no hidden side effects).
- Prefer immutable data; don't change objects you didn't create.
- Code is read far more than written — optimize for the next reader.

### B. Design principles
- **SOLID:**
  - **S**ingle responsibility — one reason to change per module/class.
  - **O**pen/closed — add behavior by adding code, not editing working code.
  - **L**iskov substitution — a subtype must work anywhere its parent type does.
  - **I**nterface segregation — small, focused interfaces.
  - **D**ependency inversion — depend on interfaces, not concrete details (pass the database client in; don't create it inside).
- **DRY** (don't repeat yourself) — but only for the same *knowledge*; two similar-looking lines aren't always duplication. Wait for the third copy before abstracting.
- **KISS** (keep it simple) and **YAGNI** (you aren't gonna need it): build for today's needs.
- **Separation of concerns:** UI, business logic and data access in different places.
- **Composition over inheritance:** combine small pieces instead of deep class trees.
- **Low coupling, high cohesion:** modules know little about each other; things that change together live together.

### C. Design patterns
Use a pattern when it removes complexity, not to show you know it.
- **Strategy:** swap algorithms behind one interface (different shipping fee rules).
- **Factory:** one place that decides which object to create.
- **Adapter:** wrap an outside library or API so your code uses your own interface (payment providers).
- **Observer / pub-sub:** notify many listeners of an event (UI state, domain events).
- **Repository:** hide database queries behind functions like `findUserByEmail`.
- **Dependency injection:** pass dependencies in, so code is testable and swappable.
- **Decorator / middleware:** add behavior around something (logging, auth checks).
- **Singleton:** one shared instance (e.g., a database pool) — use sparingly; it makes testing harder.

### D. Data structures
| Structure | Good for | Typical speed |
|-----------|----------|---------------|
| Array / list | Ordered items, access by index | Index O(1); search O(n); insert in middle O(n) |
| Hash map (object, `Map`, dict) | Look up by key | Get/set O(1) average |
| Set | Unique items, "have I seen this?" | Has/add O(1) average |
| Stack | Undo, matching brackets, DFS | Push/pop O(1) |
| Queue | Process in order, BFS, jobs | Enqueue/dequeue O(1) |
| Heap / priority queue | Always get the smallest/largest next | Push/pop O(log n) |
| Tree (binary search tree, trie) | Sorted data, prefixes/autocomplete | O(log n) when balanced |
| Graph | Networks, relationships, routes | Depends on algorithm |

- The most common speed-up in real code: replace a nested loop search with a **hash map or set** lookup.

### E. Algorithms and Big O
- **Big O** describes how time or memory grows with input size: O(1) constant, O(log n), O(n), O(n log n), O(n²), O(2ⁿ).
- Know the common ones: **binary search** (O(log n) on sorted data), **sorting** (O(n log n); use the built-in sort), **two pointers**, **sliding window**, **recursion**, **BFS/DFS** on trees and graphs, **dynamic programming** (save answers to sub-problems).
- Think about input size: n = 100 → almost anything works; n = 1,000,000 → you need O(n) or O(n log n).
- In web apps, the biggest wins are usually fewer **database queries and network calls**, not clever algorithms.
- Practice for interviews: solve problems by pattern (arrays/hashing, two pointers, sliding window, stack, binary search, linked list, trees, graphs, heaps, DP).

### F. Problem solving
- Restate the problem; list inputs, outputs and **edge cases** (empty, one item, duplicates, very large, invalid, null).
- Work a small example by hand first.
- Start with a simple working solution, then improve it if needed.
- Write tests for the examples and edge cases (TDD helps here).
- Say your thinking out loud in interviews and pair programming.
- When stuck: simplify the problem, try a different data structure, or take a break.

### G. Language skills
**TypeScript / JavaScript**
- `strict` mode on; avoid `any` (use `unknown` and narrow it).
- Know types well: unions, generics, type narrowing, `readonly`, utility types (`Partial`, `Pick`, `Record`).
- Validate outside data at runtime (Zod) — types alone don't check what comes from the network.
- `const` by default, `let` when needed, never `var`; `===` not `==`.
- Understand **async**: promises, `async`/`await`, `Promise.all` for parallel work, always handle rejections.
- Understand closures, `this`, the event loop, and value vs reference (objects are shared, not copied).
- Use modern built-ins: `map`/`filter`/`reduce`, optional chaining `?.`, nullish `??`, `structuredClone`.

**Errors**
- Throw `Error` objects (not strings) with clear messages; add a `cause` when re-throwing.
- Catch errors only where you can handle them; never swallow them silently.
- Expected failures (not found, invalid input) can be returned as results; unexpected ones are thrown.

**Python** (for AI and scripting)
- Type hints + a checker (mypy/pyright); formatter and linter (Ruff).
- Virtual environments and pinned dependencies (uv or pip + lockfile).
- Know list/dict comprehensions, generators, context managers (`with`), and `async`.

### H. Refactoring and debugging
**Refactoring**
- Only refactor with tests in place.
- Small steps: rename, extract function, move, inline — run tests after each.
- Separate refactoring commits from behavior changes.
- Common smells to fix: long functions, duplicated logic, long parameter lists, deep nesting, unclear names, giant files.

**Debugging**
- **Reproduce** the bug reliably first; write a failing test for it.
- Read the whole error message and stack trace.
- Narrow it down: binary search through code or commits (`git bisect`).
- Use the debugger (breakpoints, step through, watch values) instead of guessing.
- Check assumptions: log the actual values.
- Fix the cause, not the symptom; keep the test so it can't come back.

---

## 4. Security checks

### Secure coding habits
- Treat all outside input as untrusted: validate type, length, format and range.
- Never build SQL, HTML or shell commands by joining strings with input — use parameters, escaping and safe APIs.
- Don't use `eval`, `new Function` or `innerHTML` with untrusted data.
- Use well-known libraries for crypto, auth and parsing; never write your own.
- Avoid leaking details in errors and logs (secrets, stack traces to users, personal data).
- Watch for prototype pollution in JavaScript (merging untrusted objects) and unsafe deserialization (Python `pickle`).
- Keep dependencies few, popular and updated.

---

## 5. Review questions

<details><summary>1. What does each letter of SOLID stand for?</summary>Single responsibility, Open/closed, Liskov substitution, Interface segregation, Dependency inversion.</details>
<details><summary>2. When should you remove duplication (DRY)?</summary>When the same knowledge is repeated — usually by the third copy. Similar-looking code isn't always the same knowledge.</details>
<details><summary>3. What is YAGNI?</summary>"You aren't gonna need it": don't build for imagined future needs.</details>
<details><summary>4. Why is composition preferred over inheritance?</summary>Small pieces combine flexibly; deep class trees are rigid and hard to change.</details>
<details><summary>5. What's the time to look up a key in a hash map?</summary>O(1) on average.</details>
<details><summary>6. How do you speed up "is X in this list?" inside a loop?</summary>Put the list in a Set or Map first, so each check is O(1) instead of O(n).</details>
<details><summary>7. Order these: O(n log n), O(1), O(n²), O(log n), O(n).</summary>O(1), O(log n), O(n), O(n log n), O(n²).</details>
<details><summary>8. What does the adapter pattern do?</summary>Wraps an outside library or API behind your own interface, so you can test or swap it.</details>
<details><summary>9. Why use `unknown` instead of `any` in TypeScript?</summary>`unknown` forces you to check the type before using it; `any` turns type checking off.</details>
<details><summary>10. Why validate API data at runtime if you have TypeScript types?</summary>Types disappear at runtime; outside data can be anything. Use a validator like Zod.</details>
<details><summary>11. What's the first step in fixing a bug?</summary>Reproduce it reliably, ideally as a failing test.</details>
<details><summary>12. What is dependency injection?</summary>Passing dependencies (database, clients) into code instead of creating them inside, so it's testable and swappable.</details>
<details><summary>13. Name three edge cases to always consider.</summary>Empty input, one item, duplicates, very large input, invalid or null values.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [Refactoring.Guru](https://refactoring.guru/) | Current | Design patterns and code smells explained with examples |
| [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html) | Current | Types, narrowing, generics |
| [Google Style Guides](https://google.github.io/styleguide/) | Current | How Google writes code in many languages |
| [NeetCode roadmap](https://neetcode.io/roadmap) | Current | Algorithm practice grouped by pattern |
| [OWASP Secure Coding Practices](https://owasp.org/www-project-secure-coding-practices-quick-reference-guide/) | Current | Secure coding checklist |

More reading:
- *Clean Code* by Robert C. Martin · *Refactoring* by Martin Fowler · *A Philosophy of Software Design* by John Ousterhout
