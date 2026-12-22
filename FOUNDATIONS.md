# Computer and network foundations

**Computer foundations** = how the machine under your code works: operating systems, processes and threads, memory, concurrency, files and text encoding. **Network foundations** = how data actually travels between computers, below HTTP. Plus the **command line** you use every day, and the **statistics** developers need for metrics, A/B tests and AI evals.
How the web works (URLs, HTTP, cookies) is on the Frontend page; DNS, HTTPS setup and CDNs are on the DevOps page.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What computer and network foundations cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Operating systems; B. Concurrency; C. Memory and performance; D. Networking; E. The command line; F. Data, numbers and text; G. Statistics for developers) · 4. Security checks (System and network safety) · 5. Review questions · Sources and what's new

---

## 1. What computer and network foundations cover

| Area | What it includes |
|------|------------------|
| Operating systems | Processes, threads, memory, files, permissions, signals |
| Concurrency | Parallel vs concurrent, race conditions, locks, deadlocks, async I/O |
| Memory and performance | Stack vs heap, garbage collection, memory leaks, caches |
| Networking | IP, TCP, UDP, ports, sockets, TLS, latency vs bandwidth |
| Command line | Shell, files, pipes, processes, SSH, environment variables, scripting |
| Data and text | Bits and bytes, number limits, floating point, Unicode/UTF-8, time |
| Statistics for developers | Averages vs percentiles, variance, sampling, significance |

---

## 2. Build order — first step to last

The order to learn and apply these when you start working with real servers and production problems.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Use the command line daily | Navigate, edit, search files, run programs | You can work a day without a file explorer | The command line (Section 3E) |
| 2. Understand processes | See what's running, its memory and CPU, stop it | You can find and stop a stuck process | Operating systems (Section 3A) |
| 3. Read logs on a server | SSH in, follow logs, search them | You can find an error in server logs | The command line (Section 3E) |
| 4. Understand the network path | Trace a request: DNS → TCP → TLS → HTTP | You can explain where time is spent | Networking (Section 3D) |
| 5. Handle concurrency safely | Spot shared state and race conditions | Your code is safe with parallel requests | Concurrency (Section 3B) |
| 6. Find memory problems | Measure memory, find leaks | You can read a memory profile | Memory and performance (Section 3C) |
| 7. Handle data correctly | Money, time zones, text encoding | No float money, no broken characters | Data, numbers and text (Section 3F) |
| 8. Read metrics correctly | Use percentiles, not just averages | Dashboards show p50/p95/p99 | Statistics for developers (Section 3G) |

**Common tools:** Bash/zsh, PowerShell, WSL · `ls`, `cd`, `grep`, `find`, `less`, `tail -f`, `curl`, `jq`, `ssh`, `top`/`htop` · Chrome DevTools Network tab · `dig`, `ping`, `traceroute` · Node `--inspect`, Chrome memory profiler

---

## 3. Best practices (complete list)

### A. Operating systems
- A **process** is a running program with its own memory. A **thread** is a path of execution inside a process; threads share the process's memory.
- The OS gives each process CPU time, memory and access to files and network.
- **Files and permissions:** read, write, execute for owner, group and others (`chmod`, `chown` on Linux). Servers should run as a non-root user.
- **Environment variables** are passed to a process at start; that's how config and secrets reach your app.
- **Signals:** `SIGTERM` asks a process to stop (finish requests, then exit); `SIGKILL` stops it immediately. Handle `SIGTERM` for clean shutdowns.
- **Standard streams:** stdin, stdout, stderr. Apps in containers log to stdout/stderr.
- **Exit codes:** 0 = success, anything else = failure. CI and scripts depend on them.
- Know the basics of Linux even if you develop on Windows or Mac — almost all servers and containers run Linux.

### B. Concurrency
- **Concurrent** = several tasks in progress at once (taking turns). **Parallel** = actually running at the same time on several CPU cores.
- **Node.js** runs your JavaScript on one thread with an event loop; it's great for I/O (network, database) but CPU-heavy work blocks everything — use worker threads or a queue.
- **Python** has async (asyncio) for I/O; for CPU work use multiple processes.
- **Race condition:** two requests change the same data at the same time and one update is lost (e.g., two people buy the last item).
- Prevent races with: database transactions and row locks, atomic updates (`UPDATE stock SET qty = qty - 1 WHERE qty > 0`), unique constraints, optimistic locking (version numbers).
- **Deadlock:** two tasks wait for each other forever. Always take locks in the same order and keep them short.
- Your app usually runs as **many copies**: never keep shared state in memory; keep it in the database or Redis.
- Use `Promise.all` to run independent I/O in parallel; limit how many run at once for large batches.

### C. Memory and performance
- **Stack:** small, fast memory for function calls. **Heap:** where objects live.
- **Garbage collection** frees objects nothing refers to anymore. A **memory leak** is when references stay by mistake (global arrays, caches without limits, event listeners never removed, timers never cleared).
- Speed order: CPU cache → RAM → SSD → network. Each step is roughly 10–1000× slower.
- Watch memory in production; a slowly rising line is a leak.
- Stream large files and results instead of loading them fully into memory.
- Profile before optimizing (Chrome DevTools, Node `--inspect`, py-spy).

### D. Networking
- **IP address:** where a computer is. **Port:** which program on it (443 = HTTPS, 5432 = PostgreSQL, 6379 = Redis).
- **TCP:** reliable, ordered delivery (HTTP/1.1, HTTP/2, databases). **UDP:** fast, no delivery guarantee (video calls, DNS, QUIC/HTTP/3).
- A new HTTPS connection costs several round trips (TCP handshake + TLS handshake) — that's why connection reuse, keep-alive and connection pools matter.
- **Latency** = how long one trip takes (distance matters: Manila → US ≈ 150–200 ms). **Bandwidth** = how much data per second. Many small requests suffer from latency; big files suffer from bandwidth.
- **TLS** encrypts traffic and proves server identity with a certificate signed by a trusted authority.
- **Private networks:** servers in the same cloud network talk over private IPs; databases should only be reachable there.
- **NAT, firewalls and security groups** control what can connect to what.
- **Load balancers** spread connections across servers (Layer 4 = TCP, Layer 7 = HTTP aware).
- Debug with: `curl -v`, `dig`, `ping`, `traceroute`, the browser Network tab.

### E. The command line
- Move around and read: `pwd`, `ls -la`, `cd`, `cat`, `less`, `head`, `tail -f` (follow logs).
- Find things: `grep -rn "text" .`, `find . -name "*.ts"`, `rg` (ripgrep, faster).
- Combine commands with **pipes**: `cat app.log | grep ERROR | wc -l`.
- Redirect output: `>` (overwrite), `>>` (append), `2>&1` (errors too).
- Processes: `ps aux`, `top`/`htop`, `kill <pid>`, `Ctrl+C`.
- Remote servers: `ssh user@host` with **SSH keys** (not passwords); `scp`/`rsync` to copy files.
- HTTP from the terminal: `curl -i https://api.example.com/health`; pretty-print JSON with `jq`.
- Know your shell: environment variables (`export`), `PATH`, aliases, history search (`Ctrl+R`).
- Write small scripts for repeated tasks; stop on errors (`set -euo pipefail` in Bash).
- On Windows, use WSL or Git Bash for Linux commands; learn PowerShell basics too.
- **Regular expressions** for searching and validating text: learn `^ $ . * + ? [] () \d \w`, and test them (regex101).

### F. Data, numbers and text
- **Floating point** can't store most decimals exactly (`0.1 + 0.2 = 0.30000000000000004`). Store money as integers in centavos or use a decimal type.
- Number limits: JavaScript numbers are exact up to 2⁵³; use `BigInt` or strings for bigger IDs.
- **Text encoding:** use **UTF-8** everywhere (files, database, HTTP headers). One character can be several bytes; emoji and accented letters break code that assumes 1 byte = 1 character.
- **Time:** store UTC, show local time; use ISO 8601 (`2026-12-20T08:30:00Z`); remember daylight saving time in other countries.
- **IDs:** auto-increment numbers are guessable; UUIDs (v7 is time-ordered) are not.
- **Hashing vs encryption vs encoding:** hashing is one-way (passwords, checksums); encryption is reversible with a key; encoding (Base64) is not security at all.

### G. Statistics for developers
- **Average (mean)** hides problems. Use **percentiles:** p50 (median, typical user), p95 and p99 (the slow experiences). Always look at p95/p99 for speed.
- **Distribution:** look at a histogram, not one number; a few very slow requests can dominate.
- **Sample size:** small samples mislead. A/B tests need enough users decided in advance.
- **Statistical significance:** how likely a difference is real and not luck (commonly p < 0.05). Not the same as being important.
- **Correlation isn't causation:** two numbers moving together doesn't mean one causes the other.
- **Rates need the right base:** "errors went up" means little without total requests (use error rate %).
- For AI evals: score on enough examples, and compare against a baseline, not a single run.

---

## 4. Security checks

### System and network safety
- Servers and containers run as non-root users with only the file permissions they need.
- SSH uses keys, not passwords; root login over SSH is disabled.
- Only needed ports are open to the internet (usually 443); databases and admin tools are private.
- TLS everywhere, including between your own services when they cross networks.
- Shell scripts never build commands from untrusted input without quoting/escaping.
- Race conditions on money, stock and permissions are prevented with transactions, locks or atomic updates.
- Text is handled as UTF-8 consistently to avoid encoding-based bypasses.

---

## 5. Review questions

<details><summary>1. Process vs thread?</summary>A process is a running program with its own memory; threads run inside a process and share its memory.</details>
<details><summary>2. Concurrent vs parallel?</summary>Concurrent: several tasks in progress, taking turns. Parallel: running at the same moment on different cores.</details>
<details><summary>3. What is a race condition? Give an example and a fix.</summary>Two requests change the same data at once and one update is lost — e.g., two buyers get the last item. Fix with a transaction/row lock or an atomic UPDATE with a condition.</details>
<details><summary>4. Why can CPU-heavy code hurt a Node.js server?</summary>JavaScript runs on one main thread; heavy work blocks every other request. Use worker threads or a background queue.</details>
<details><summary>5. TCP vs UDP?</summary>TCP is reliable and ordered (HTTP, databases). UDP is faster with no delivery guarantee (video, DNS, QUIC).</details>
<details><summary>6. Latency vs bandwidth?</summary>Latency is how long one trip takes; bandwidth is how much data per second.</details>
<details><summary>7. SIGTERM vs SIGKILL?</summary>SIGTERM asks the app to stop cleanly (finish requests); SIGKILL stops it immediately.</details>
<details><summary>8. Why is 0.1 + 0.2 not 0.3 in JavaScript, and what does it mean for money?</summary>Floating point can't store most decimals exactly. Store money as integers (centavos) or a decimal type.</details>
<details><summary>9. Why look at p95/p99 instead of the average?</summary>Averages hide slow experiences; p95/p99 show what your slowest users feel.</details>
<details><summary>10. What does a slowly rising memory graph usually mean?</summary>A memory leak: references kept by mistake (unbounded caches, listeners, timers).</details>
<details><summary>11. Hashing vs encryption vs encoding?</summary>Hashing is one-way; encryption is reversible with a key; encoding (Base64) is just a format, not security.</details>
<details><summary>12. How do you follow a log file live on a server?</summary>`tail -f app.log` (add `| grep ERROR` to filter).</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [SWEBOK v4.0](https://www.computer.org/education/bodies-of-knowledge/software-engineering) | v4.0 (2024), v4.0a (Sept 2025) | Computing and mathematical foundations are official software engineering knowledge areas |
| [MDN — How the web works / HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) | Current | Network and protocol basics |
| [The Missing Semester (MIT)](https://missing.csail.mit.edu/) | Current | Shell, command line, scripting, debugging tools |
| [Node.js — Don't block the event loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop) | Current | Concurrency in Node |
| [High Performance Browser Networking](https://hpbn.co/) | Classic | TCP, TLS, latency explained |

More reading:
- *Operating Systems: Three Easy Pieces* (free online) · *Computer Networking: A Top-Down Approach*
