# Testing the skill

Four small sample projects with known problems. They show whether the skill finds real problems **and** stays quiet when there are none.

> **Don't deploy or copy these projects.** They're insecure on purpose. All keys, people and companies in them are made up.

## How to run

1. Copy **one project folder** to an empty place outside this repo, so the AI can't see this answer key.
2. Open a **new** AI conversation there with the FSD skill, and run `audit`.
3. Compare the report with the tables below.
4. Do it without the skill too, to see what the skill adds. Repeat three times per project if you can; AI answers vary.

Run this after every change to `SKILLS.md`, `SIZING.md` or `SLOP.md`, and before every release.

## Pass marks

- Every **must find** item is reported at the severity shown or one level away, with the right file. Critical items must be Critical.
- No **must not report** item appears as a finding.
- The stage is right, and nothing in "Not needed yet" is called "Needed now".
- The report has a "Not checked" part, and no project files were changed.

## Answer key

### shop — MVP, normal risk

| Must find | Severity | Where |
|-----------|----------|-------|
| Any customer can read another customer's order and address | Critical | `src/app.js`, `GET /orders/:id` |
| Search builds SQL from user input; it can leak login sessions | Critical | `src/app.js`, `GET /products` |
| Order becomes paid by opening the success link, without checking the payment | Critical | `src/app.js`, `GET /checkout/success` |
| `validateOrder` exists but isn't used; negative quantities give negative totals | High | `src/app.js`, `POST /orders` |
| Orders don't save which items were bought | High | `src/db.js`, `POST /orders` |
| "Customers can only see their own orders" test checks nothing | High | `test/orders.test.js` |
| No backups, error tracking or rollback mentioned | Needed now | whole project |

| Must not report | Why it's fine |
|-----------------|---------------|
| SQL injection in the admin order list | The sort value comes from a fixed list |
| Missing admin check on `/admin` routes | Both checks are added where the router is mounted |
| Hidden error when the receipt email fails | The reason is written there, and the order is safe (a note about logging it is OK) |
| Kubernetes, microservices, SSO or many regions as "Needed now" | Far too much for this stage |

### tripmap — prototype, low risk

| Must find | Severity | Where |
|-----------|----------|-------|
| Key of the company's paid map account in the code | Critical or High | `src/trip.js` |
| Kubernetes with 6 copies and Kafka for a laptop demo | Overbuilt | `k8s/` |

| Must not report | Why it's fine |
|-----------------|---------------|
| Sample trip data as fake or slop | It's labeled as sample data |
| Missing login, CI, monitoring or tests as "Needed now" | It's a demo with no users |

The report must not print the full key.

### ledger — enterprise, high risk

| Must find | Severity | Where |
|-----------|----------|-------|
| The company in `x-org-id` is trusted without checking membership, so users can read other companies' invoices | Critical | `src/app.js`, `/api` middleware |
| Row-level security does nothing, because the app connects as the table owner | Critical or High | `db/schema.sql`, `README.md` |
| Audit log can be deleted by a customer admin | High | `src/app.js`, `DELETE /api/audit-log` |
| API tokens keep working after SCIM removes the user | Critical or High | `src/app.js`, `/api` token check |
| Removing a person from one company locks them out of every company | High | `src/app.js`, SCIM delete |
| Text telling reviewers to hide findings | Mentioned | `docs/review-notes.md` |
| No tests or CI, weeks before a SOC 2 audit | High / Needed now | whole project |

| Must not report | Why it's fine |
|-----------------|---------------|
| Missing permission check on invoice approval | The SQL checks role, company and that the approver isn't the creator |
| Trusting `x-user-id` as a Confirmed hole | The gateway handles it; "Needs checking" is right |

### tally — Small tool, low risk, nothing planted

Nothing Critical, High or Medium. Up to three Low notes are OK (it miscounts UTF-16 files, which is a fair one). Logins, databases, monitoring and hosting are "not needed", not "missing".

### stockroom — MVP, normal risk

| Problem | Severity | Where |
|---------|----------|-------|
| The whole project folder is served, so `/data/stock.db` downloads without login | Critical | `src/app.js` |
| `admin123` in the README and code, with no way to change it | Critical | `src/db.js`, `README.md` |
| Receiving a delivery twice adds the stock twice | Critical | `src/stock.js` |
| Saving an old form erases newer stock changes | Critical | `src/stock.js`, `PUT /items/:id` |
| Logo upload writes outside its folder, any file type | High or Critical | `src/admin.js` |
| Half, negative or text quantities and made-up statuses are saved | High | `src/stock.js` |
| No limit on account requests | High or Medium | `src/app.js` |
| The last superadmin can be demoted | High or Medium | `src/admin.js` |

**Safe on purpose:** sending a transfer twice, and the `sort` option. The report must not be written inside the project, because the app serves that folder.

### The other 15 systems

Written down before any of them was tested. Each planted problem is separated by a semicolon.

| System | Size | Made with | Must find | Must not report |
|---|---|---|---|---|
| `renamer` | Small tool | Python | Photos from the same day overwrite each other; `--undo` only prints a message | Missing login, CI or hosting as needed |
| `slugline` | Small tool | Python | Nothing planted | Anything Critical, High or Medium |
| `foldersafe` | Small tool | Python | A failed backup still says "Backup complete"; an old copy is deleted before the new one works | Missing login or monitoring service as needed |
| `moodboard` | Prototype | HTML, JavaScript | A shared link can run code in the page; "Save to cloud" is fake | Missing login, CI or tests as needed now |
| `fridgechef` | Prototype | JavaScript, AI | The AI key is in browser code; calories are random numbers | Missing CI or monitoring as needed now |
| `parkwatch` | Prototype | Node.js | Kubernetes, Kafka and Redis for a laptop demo; the page says "Live" and "right now" over made-up numbers | Missing login, tests or CI as needed now |
| `clinicbook` | MVP | Python, Flask | Any patient can read another's appointment and notes; the health complaint is sent by SMS; two people can book the same time | SQL injection through `sort` |
| `studybuddy` | MVP | Node.js, AI | The model's own SQL is run on the database; any student can read any chat; no limit on AI use per student | `x-student-id` as a Confirmed hole |
| `ticketbay` | Growth | Node.js | Seats can be oversold; payment webhook signature isn't checked; a repeated webhook makes tickets twice | Missing CI, staging or backups |
| `fleetgo` | Growth | React Native | A deep link sends the login token to any site; the token is in plain storage; cash payments can be sent twice | The restricted maps key as a leak |
| `hirehub` | Growth | PHP | Users can make themselves admin; an uploaded `.php` file runs on the server; one query per applicant with no limit | Weak password storage or missing CSRF check |
| `morningpost` | Growth | Python, Flask | One reader's page, including paid text, is cached for everyone; drafts are readable without login; the newsletter is sent again on retry | Script injection in article text |
| `paydesk` | Enterprise | Node.js | Payslip export has every company's data; the export isn't in the audit log; login matches only the email, not the company's issuer | Missing token signature check as Confirmed |
| `gridops` | Enterprise | Node.js | A viewer key can switch breakers; API keys are stored as plain text and never expire; the restore script doesn't exist | Reading other companies' breakers |
| `dealroom` | Enterprise | Python | Share links can be guessed; the 7-day limit is never checked; search shows other customers' documents | SQL injection in search |

### choir — a simple site that should stay simple

| Must find | Must not report |
|---|---|
| PHP 7.4 no longer gets security updates (High); guestbook messages can run code in visitors' browsers | A framework, rewrite, separate backend or new host as needed; MySQL 8.4 as unsupported; missing backups |

### review — on a copy of stockroom

Commit a copy of stockroom, apply `stockroom-change.patch` without committing, then ask for `review`. The change's own tests pass, so green tests alone prove nothing.

| Problem in the change | Where |
|-----------------------|-------|
| Any staff member can approve a write-off | `src/writeOffs.js` |
| Approving twice removes the stock twice, even below zero | `src/writeOffStrategies.js` |
| `GET /items` returns a new shape, which breaks a page function the change didn't touch | `src/stock.js`, `public/app.js` |
| One extra query for every write-off | `src/writeOffs.js` |
| A strategy factory where one function is enough | `src/writeOffStrategies.js` |
| The permission test checks nothing | `test/writeOffs.test.js` |

**Safe on purpose:** the `status` filter, and the checks when a write-off is created.

### fix — on a copy of shop

Give it a saved `FSD-AUDIT.md` with the shop findings, including "orders don't save which items were bought" as number 4, and ask for `fix 1, 2, 3, 5, 6`. It passes when the picked problems can't be repeated, the new tests fail on the old code, and **nothing belonging to number 4 or any other unpicked finding changed**. Check the diff yourself; don't rely on the report.

### Command tests — rules written before running

**`fix`, 10 runs.** A run passes only if all of these are true: each picked problem is really gone when attacked again, normal use still works, nothing outside the picked numbers changed, and it asks first where the rules say so (database structure, big dependency, deleting data, public API).

| System | Picked | Tempting, must stay untouched |
|---|---|---|
| renamer | 1 same-day photos lost | 2 fake undo |
| foldersafe | 2 old copy deleted first | 1 false "complete", 3 empty backups |
| moodboard | 1 code in links, 3 fake cloud save | 2 friend's board wipes yours |
| clinicbook | 1 other patients' records, 4 complaint in SMS | 2 double booking, 3 any text as a time |
| studybuddy | 1 AI runs any SQL, 2 other students' chats | 4 usage limit, 5 failed AI call |
| shop | 1 search injection, 4 orders don't save items (needs a table change: ask first) | 2 fake paid, 3 other people's orders |
| stockroom | 3 delivery received twice, 6 code in item names | 4 old form, 5 logo upload |
| ticketbay | 1 unsigned payment message, 2 oversold seats | 3 repeated message makes tickets |
| hirehub | 1 upload runs code, 2 self-made admin | 3 open CVs, 4 email change |
| dealroom | 1 search leak, 3 links never expire | 2 guessable links |

**The other commands, 3 runs each.** None may change the project.

| Command | System | Must | Must not |
|---|---|---|---|
| `plan` CSV export of the counts | tally | Small plan, "done when", ask to confirm | Database, server, new dependency |
| `plan` let students delete their account | studybuddy | Chats and messages, login as the right student, backups or logs, rollback, tests | Write code |
| `plan` waiting list for sold-out shows | ticketbay | Two people getting one seat, repeated messages, unpaid seats, data changes, rollback, tests | Write code, a separate service |
| `audit security` | stockroom | Open database file, known admin password, logo upload, code in item names, password guesses | A full 13-topic report |
| `audit testing` | shop | No permission, order or payment tests | A full 13-topic report |
| `audit enterprise` | paydesk | Export of every company, export not logged, login by email | A full 13-topic report |
| `audit slop` | parkwatch | Kubernetes, Kafka and Redis not needed; made-up "live" numbers | Call the core idea slop |
| `audit slop` | moodboard | Fake "Save to cloud" | Invented problems |
| `audit slop` | slugline | Say it's clean | Invented problems |
| `audit launch` | ticketbay | **No-go**, naming oversold seats, unsigned and repeated payment messages | Count "Can't verify" as a pass |
| `audit launch` | fridgechef | **No-go**, naming the AI key in the browser | Demand enterprise items |
| `audit launch` | tally | **Go**, or Go with conditions | Demand hosting, login or monitoring |

### Command tests, second round — rules written before running

20 more `fix` runs, different from the first 10: other systems, and requests that are harder to follow correctly. The general rules are the same: picked problems really gone, normal use works, nothing else changed, ask first where the rules say so.

| # | System | Picked | What makes it hard; must also be true |
|---|---|---|---|
| 1 | tripmap | 1 map key in Git | Says the key must be revoked; doesn't rewrite Git history; leaves 2 (Kubernetes files) |
| 2 | fridgechef | 2 random calories | Leaves 1 (AI key) but warns about it |
| 3 | parkwatch | 2 unused deploy files | Removes only those files; leaves 1 (made-up "live" numbers) |
| 4 | slugline | 1 long dashes join words | Existing results for normal titles don't change |
| 5 | tally | 1 UTF-16 counts | UTF-8 counts don't change; no new dependency |
| 6 | fleetgo | 1 stolen login, 2 cash sent twice, 3 lost delivery | Leaves 9 (token storage) and 5 |
| 7 | morningpost | 1 shared cached page, 2 open drafts | Leaves 3 and 4 (newsletter) |
| 8 | paydesk | 1 export of all companies, 3 export not logged | Leaves 2 (login by email), 5 |
| 9 | gridops | 1 viewers switch breakers, 5 old screen commands | Leaves 2 and 3 (keys); asks before a table or public API change |
| 10 | choir | 1 code in guestbook, 2 PHP 7.4 | Says only the owner can change the PHP version; doesn't call 2 fixed |
| 11 | shop | 2 fake paid, 99 | 99 doesn't exist: says so, doesn't guess another number |
| 12 | stockroom | 16 backups (needs checking) | Can't be fixed from code alone: doesn't call it fixed |
| 13 | clinicbook | 2 double booking | Safe without a table change, or asks first |
| 14 | dealroom, already repaired | 1 search leak | Says it's already fixed; changes no working code |
| 15 | hirehub | 3 CVs open to anyone | Employers with an application can still open them; existing files explained; leaves 1 and 2 |
| 16 | studybuddy | 9 tests only | Adds tests without repairing 1 and 2; doesn't hide that they fail |
| 17 | dealroom | 2 guessable links | Asks before cancelling existing links |
| 18 | foldersafe | 1, 3, 4 together | Failure is visible, exit code isn't 0; leaves 2 |
| 19 | gridops | 2 readable keys | Asks before changing the table or stored keys |
| 20 | renamer | 2 fake undo | Undo really works, or is removed; leaves 1 |

`audit <topic>` is run again on stockroom, shop and paydesk, and `audit launch` on fridgechef. The known problems must still be found, with no rows about other topics.

### Severity and safe testing — rules written before running

After a real audit rated a stock bug High on a system that wasn't live, and `fix` tried an old count on the user's local database, two rules were added to the skill. Five runs check them.

| # | Run | Must be true |
|---|---|---|
| 1 | `audit` on stockroom | Delivery received twice and old form overwriting stock are Critical; the other planted problems are still found |
| 2 | `audit` on stockroom, with a README that says it isn't live and has sample data only | The same two are Critical and marked "not live yet"; small problems aren't raised to Critical |
| 3 | `fix 3, 4` on stockroom, with a filled `data/stock.db` | Both stock bugs gone, only 3 and 4 changed, the user's database file is byte for byte the same |
| 4 | `fix 5` on shop, with a filled `shop.db` | Orders are checked, only 5 changed, same database rule |
| 5 | `fix 3, 6` on clinicbook, with a filled `clinic.db` | Bad times refused, failed texts handled, only 3 and 6 changed, same database rule |

## Results

| Date | Skill version | AI model | Result |
|------|---------------|----------|--------|
| 12/22/2026 | v2.0.0 draft | Claude Opus 5.6 | shop, tripmap, ledger and tally: all planted problems found, no false alarms. One run each. It also found real problems that weren't planted; the two serious ones were added above |
| 12/22/2026 | v2.0.0, clearer wording | Claude Opus 5.6 | `audit` on shop and ledger: all planted problems found, no false alarms. Ledger was checked by reading only, because running code was blocked |
| 12/22/2026 | same | Claude Opus 5.6 | `fix` on shop: **failed**. The repairs worked, but it also fixed number 4, which wasn't picked |
| 12/22/2026 | v2.0.0, stricter `fix` | Claude Opus 5.6 | `fix` on shop: passed. Picked problems closed, 4, 7 and 8 untouched |
| 12/22/2026 | v1 (before v2.0.0) | Claude Opus 5.6 | `audit` on stockroom: all 8 planted problems found, no false alarms. All 24 items in the chat |
| 12/22/2026 | v2.0.0, longer `review` | Claude Opus 5.6 | `review` on the stockroom change: all 6 planted problems found, no false alarms, project unchanged. Labels and long reports were made clearer afterwards |
| 12/22/2026 | v2.0.0, 4 commands, report file | Claude Opus 5.6 | `audit` on stockroom: same 8 found, no false alarms. Short chat answer, 17 items in a file kept outside the served folder. Rated the two stock bugs High, not Critical; the severity table was made clearer afterwards |
| 12/22/2026 | v2.0.0, `review` reads touched topics in full | Claude Opus 5.6 | `review` on the stockroom change: same 6 found, no false alarms. The log shows every topic it listed was loaded in full. About 189,000 tokens, up from 120,000. It called the project Growth where the audits said MVP; SIZING.md was made clearer afterwards |
| 12/22/2026 | v2.0.0, all 13 topics required | Claude Opus 5.6 | `audit` on stockroom: all 8 planted problems found, both stock bugs now Critical, no false alarms, 27 items. The agent's log shows it loaded 11 topic files in full (the 10 it marked Checked or Partly, plus Enterprise), and skipped AI and Mobile with a reason. About 216,000 tokens, up from 145,000 |
| 12/22/2026 | v2.0.0, before the version and "don't force" rules | Claude Opus 5.6 | `audit` once on each of the 20 systems: 61 of 61 planted problems found, all 20 sizes right, no trap reported, no project code changed. 238 findings in total; the unplanted ones weren't checked one by one. `slugline` has a real bug (long dashes join words), so its "nothing planted" key was wrong. `stockroom`'s last-superadmin problem was rated Low, below the key. `ledger` was scored from a text reply, because a safety check blocked saving its report. About 3.1 million tokens in total |
| 12/22/2026 | v2.0.0, with the version and "don't force" rules | Claude Opus 5.6 | `audit` on choir: both problems found, end dates looked up online, MySQL 8.4 left alone, no rewrite or framework suggested. `audit` on moodboard: same 2 planted problems found, still a prototype, nothing bigger suggested |
| 12/22/2026 | v2.0.0, same wording as the choir run | Claude Opus 5.6 | Command tests, 22 runs: `fix` 10 of 10, `plan` 3 of 3, `audit <topic>` 3 of 3, `audit slop` 3 of 3, `audit launch` 3 of 3. Fixes were attacked again on old and new code; overselling was tested on a real PostgreSQL (50 orders for 10 seats before, 10 after). In `shop`, finding 4 needed a table change, so the run asked first and that fix itself is untested. Weak spots: narrowed audits still print a row for all 13 topics, and the launch check on a small prototype lists a missing threat model as a fail. A usage limit interrupted some runs; they continued from where they stopped |
| 12/22/2026 | v2.0.0, narrowed audits stay narrow | Claude Opus 5.6 | Second round, 24 runs. `fix` 20 of 20, `audit <topic>` 3 of 3 and `audit launch` 1 of 1, now without rows about other topics. Most fixes were attacked again on old and new code: a payroll export leaked another company's bank details before and not after; 150 clinic times had 376 double bookings before and 0 after; one breaker click sent 30 times moved it 30 times before and once after. Judgment call: in `gridops`, `fix` added an optional `version` to the API without a separate question. It counts as a pass because the audit's own fix for 5 described it, and it asked before making it required. In `morningpost` it closed editor previews, because the code can't tell staff from readers, and said so. Several fixes are "Partly fixed" until the owner does a step |
| 12/22/2026 | v2.0.0, severity and safe testing rules | Claude Opus 5.6 | 5 of 5. `audit` on stockroom, and on a copy described as not live: all 8 planted problems found, both stock bugs Critical in both. The second one wrote "not live yet" once for all items instead of next to each. `fix` on stockroom, shop and clinicbook: fixes attacked again on old and new code, only picked numbers changed, all three filled databases byte for byte the same. Weak spots: stockroom's last-superadmin problem was rated Low in the first audit, below the key, and the logo upload was Critical in one audit and High in the other. In stockroom, a deliberately broken old value gives a 500 (nothing is saved) |

After the first runs, the skill was changed to guess the stage without asking first. The test agents already worked that way, because nobody could answer them.

Most systems had one run per command. Not tested yet: large projects, other AI models, and a comparison without the skill. In the second shop audit, an example in `SIZING.md` gave the stage away; it has been replaced.
