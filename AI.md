# AI / LLM development

**AI / LLM development** = building features and products on top of large language models (Claude, GPT, Gemini, open models): chat, search over your own documents (RAG), extracting data, writing help, and agents that use tools.
The model is one part of the system; most of the work is the code around it: prompts, data, tools, testing (evals), safety, cost and monitoring.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What AI / LLM development covers · 2. Build order — first step to last · 3. Best practices (complete list) (A. LLM basics; B. Prompting; C. Calling models in code; D. RAG — search over your data; E. Tools and agents; F. Evals; G. Cost, speed and production; H. Responsible AI) · 4. Security checks (Prompt injection (LLM01); Data leaks (LLM02, LLM07); Unsafe output (LLM05); Excessive agency (LLM06); Supply chain, poisoning and vectors (LLM03, LLM04, LLM08); Misinformation and cost abuse (LLM09, LLM10)) · 5. Review questions · Sources and what's new

---

## 1. What AI / LLM development covers

| Area | What it includes |
|------|------------------|
| Basics | Tokens, context window, temperature, model sizes, cost and speed |
| Prompting | System prompts, examples, structured output, prompt versioning |
| Calling models | APIs, streaming, retries, model choice, caching |
| RAG | Search over your own documents: chunking, embeddings, vector search, citations |
| Tools and agents | Tool calling, agent loops, MCP (Model Context Protocol), human approval |
| Evals | Test sets, scoring, LLM-as-judge, regression checks |
| Production | Cost, speed, monitoring, fallbacks, privacy |
| Responsible AI | Fairness, transparency, human oversight, EU AI Act, NIST AI RMF |
| AI security | Prompt injection, data leaks, unsafe output, excessive agent power |

---

## 2. Build order — first step to last

How to build an LLM feature properly, from idea to production.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Define the task | Write what the feature must do, for whom, and what "good" looks like; check an LLM is the right tool | Task and success criteria written | LLM basics (Section 3A) |
| 2. Build an eval set | Collect 20–100 real example inputs with expected results | Eval set saved in the repo | Evals (Section 3F) |
| 3. First prompt | Write the prompt and try it on the eval set with a strong model | A baseline score | Prompting (Section 3B) |
| 4. Structured output | Make the model return JSON that matches a schema | Output validated by code | Prompting (Section 3B) |
| 5. Add your data (if needed) | RAG over your documents | Answers cite the right sources | RAG — search over your data (Section 3D) |
| 6. Add tools (if needed) | Let the model call functions or MCP servers | Tools tested; risky actions need approval | Tools and agents (Section 3E) |
| 7. Integrate | Call the model from the backend with streaming, retries and timeouts | Works end to end in the app | Calling models in code (Section 3C) |
| 8. Safety | Defend against prompt injection, check outputs, limit tool power | AI security checks pass | All security checks (Section 4) |
| 9. Improve with evals | Change prompt/model/retrieval and compare scores | Score meets the success criteria | Evals (Section 3F) |
| 10. Cost and speed | Pick the smallest model that passes, add caching, set limits | Cost per request known and budgeted | Cost, speed and production (Section 3G) |
| 11. Launch and monitor | Log inputs/outputs (safely), collect user feedback, watch cost and errors | Dashboard and alerts live | Cost, speed and production (Section 3G) |
| 12. Keep evaluating | Run evals on every prompt or model change in CI | Evals block bad changes | Evals (Section 3F) |

**Common tools:** Claude, OpenAI, Gemini APIs · Vercel AI SDK, LangChain/LangGraph, LlamaIndex · pgvector, Pinecone, Qdrant · MCP servers · Promptfoo, Braintrust, LangSmith, Langfuse (evals and tracing) · Ollama, vLLM (running open models)

---

## 3. Best practices (complete list)

### A. LLM basics
- An LLM predicts the next **token** (a piece of a word, ~4 characters of English). Price and limits are counted in tokens.
- The **context window** is how much text the model can read at once (prompt + documents + answer).
- The model only knows its training data up to a **cutoff date**, plus whatever you put in the prompt.
- LLMs can **hallucinate**: produce confident, wrong answers. Design so wrong answers are caught (citations, validation, human review).
- **Temperature:** low for consistent, factual tasks; higher for creative variety.
- Bigger models are smarter but slower and costlier; small models are fast and cheap for simple tasks.
- Use an LLM when the task needs language understanding or flexible judgment. Use normal code for exact rules, math and lookups.
- **Prompting vs RAG vs fine-tuning** — try them in this order:
  1. **Prompting** (instructions + examples): cheapest and fastest to change. Solves most tasks.
  2. **RAG**: when the model needs your own or fresh knowledge (documents, products, policies).
  3. **Fine-tuning**: only when prompting can't get a consistent style, format or narrow skill, you have hundreds+ of good examples, and evals prove it helps. It doesn't reliably teach new facts — use RAG for that.

### B. Prompting
- A **system prompt** sets the role, rules and context; the user message holds the request.
- Be clear and specific: the task, the audience, the format, what to do when unsure ("If the answer isn't in the documents, say you don't know").
- Give **examples** of good input → output (few-shot).
- Separate instructions from data with clear markers (e.g., XML tags like `<document>`).
- Ask for **structured output** (JSON matching a schema) and validate it in code; use the API's structured-output / tool features where available.
- For hard tasks, let the model think step by step before the final answer.
- Keep prompts in files under version control; change them like code, with eval results.
- Don't put secrets or other users' data in prompts.

### C. Calling models in code
- Call models **from the backend**, never directly from the browser with your API key.
- **Stream** responses so users see text immediately.
- Timeouts, retries with backoff on rate limits (429) and overloads, and a clear error message for users.
- Put the provider behind one module so you can switch models or providers.
- Use **prompt caching** for long, repeated context (system prompts, documents) — cheaper and faster.
- Use **batch APIs** for large non-urgent jobs (often ~50% cheaper).
- Pin model versions in production; test new versions with evals before switching.
- Long-running or bulk AI work goes to a background queue.

### D. RAG — search over your data
- **RAG (retrieval-augmented generation):** find the most relevant pieces of your documents, put them in the prompt, and ask the model to answer from them.
- **Chunk** documents into pieces (often a few hundred tokens) with some overlap; keep titles and headings with each chunk.
- Create **embeddings** (number vectors that capture meaning) and store them in a vector index (pgvector, see the Backend page).
- **Hybrid search** (keyword + vector) beats either alone; add a **reranker** for better top results.
- Filter by permissions **before** retrieval: users must only get chunks they're allowed to see.
- Ask the model to **cite sources** and to say "I don't know" when the documents don't contain the answer.
- Measure retrieval separately: did the right chunks come back?
- Keep the index fresh when documents change or are deleted.

### E. Tools and agents
- **Tool calling:** you describe functions (name, purpose, input schema); the model asks to call them; your code runs them and returns the result.
- An **agent** is a loop: the model decides, calls tools, reads results, and repeats until done.
- Start with the simplest thing that works: one prompt → a fixed chain of steps → an agent only if the task really needs open-ended decisions.
- Write clear tool names and descriptions; return short, useful results and helpful errors.
- **MCP (Model Context Protocol)** is the open standard for connecting models to tools and data. Remote MCP servers use OAuth for authorization.
- Give agents the **least power** needed; read-only by default.
- Require **human approval** for risky actions: sending messages, payments, deleting data, changing settings.
- Set limits: maximum steps, time and cost per run.
- Log every step (trace) so you can see why an agent did something.

### F. Evals
- **Evals** are tests for AI features. Without them you can't tell if a change made things better or worse.
- Build a test set from real (anonymized) examples, including hard and edge cases. Add every bug users report.
- Score with: exact checks in code (valid JSON, correct label), **LLM-as-judge** with a clear rubric, and human review for a sample.
- Check the judge itself against human ratings.
- Run evals on every prompt, model or retrieval change — in CI for important features.
- Track quality, cost and speed together.
- Test safety too: prompt injection attempts, off-topic requests, harmful requests.

### G. Cost, speed and production
- Know the cost per request and per user; set budgets and per-user limits.
- Use the **smallest model that passes the evals**; route easy requests to small models and hard ones to big models.
- Cut tokens: shorter prompts, fewer/better chunks, caching.
- Show progress (streaming, "searching documents…") for anything over a second.
- Have a **fallback** when the model or provider is down (another model, or a clear message).
- Log prompts, outputs, model, tokens, cost and latency — with personal data masked.
- Collect user feedback (thumbs up/down) and review bad answers regularly.
- Tell users when they're talking to AI and that answers can be wrong.


### H. Responsible AI
- **Fairness:** test outputs across different groups (names, languages, regions); watch for bias in hiring, lending, health or ratings.
- **Transparency:** tell users they're using AI, what it's for, and that it can be wrong; label AI-generated content where expected.
- **Human oversight:** a person reviews high-stakes decisions (money, health, jobs, legal); users can appeal or reach a human.
- **Privacy:** don't send personal data to models unless needed and allowed; know the provider's retention and training terms.
- **Safety:** block harmful requests your feature shouldn't handle; test misuse cases in evals.
- **Accountability:** log which model and prompt version produced each important output.
- **Rules:** the **EU AI Act** applies in stages (prohibited practices since Feb 2025, general-purpose AI rules since Aug 2025, high-risk system rules later) — check if your feature is "high-risk". **NIST AI Risk Management Framework** is a widely used voluntary guide.
---

## 4. Security checks

Based on the **OWASP Top 10 for LLM Applications 2025**.

### Prompt injection (LLM01)
- Treat all outside text (web pages, emails, documents, tool results, user input) as untrusted data — it may contain instructions aimed at the model.
- Keep instructions and untrusted data clearly separated in the prompt.
- Never let the model's output alone authorize a risky action: check permissions in code, and require human approval.
- Test with known injection attacks in your evals.

### Data leaks (LLM02, LLM07)
- Don't put secrets, API keys or other users' data in prompts — assume the **system prompt can leak**.
- RAG respects permissions: filter documents by user before retrieval.
- Mask personal data in logs and before sending to the model if not needed.
- Check the provider's data retention and training policy; use zero-retention options for sensitive data.

### Unsafe output (LLM05)
- Treat model output like user input: escape it before showing as HTML, never run it directly as SQL, shell commands or code.
- Validate structured output against a schema.
- Check links and file paths the model produces.

### Excessive agency (LLM06)
- Tools have the minimum permissions; agents run with the user's permissions, not admin.
- Risky tools require confirmation; set step, time and cost limits.
- Only use MCP servers and plugins from sources you trust; review what each tool can do.

### Supply chain, poisoning and vectors (LLM03, LLM04, LLM08)
- Use models and libraries from trusted sources; pin versions.
- Control what goes into your RAG index and who can add to it (poisoned documents can inject instructions).
- Separate vector data per customer or filter strictly by tenant.

### Misinformation and cost abuse (LLM09, LLM10)
- Show sources; let users check answers; add human review for high-stakes outputs (legal, medical, financial).
- Rate limits, token limits and per-user budgets to stop abuse and surprise bills.

---

## 5. Review questions

<details><summary>1. What is a token, and why does it matter?</summary>A piece of a word (~4 characters of English). Prices, speed and context limits are all counted in tokens.</details>
<details><summary>2. What is RAG?</summary>Retrieval-augmented generation: find relevant pieces of your documents and put them in the prompt so the model answers from them, with citations.</details>
<details><summary>3. Why build an eval set before improving the prompt?</summary>Without it you can't tell whether a change made things better or worse.</details>
<details><summary>4. What is prompt injection?</summary>Instructions hidden in input or outside content (web pages, documents, tool results) that try to make the model ignore your rules or take unwanted actions.</details>
<details><summary>5. Why call models from the backend instead of the browser?</summary>So the API key stays secret and you control limits, logging and validation.</details>
<details><summary>6. What is an agent?</summary>A loop where the model decides, calls tools, reads results, and repeats until the task is done.</details>
<details><summary>7. When should an agent need human approval?</summary>For risky or irreversible actions: sending messages, payments, deleting data, changing settings.</details>
<details><summary>8. What is MCP?</summary>Model Context Protocol: the open standard for connecting AI models to tools and data sources.</details>
<details><summary>9. How do you choose which model to use?</summary>The smallest (cheapest, fastest) model that passes your evals; route hard requests to bigger models.</details>
<details><summary>10. Why is hybrid search better than vector search alone?</summary>Keyword search catches exact terms (names, codes); vector search catches meaning. Together they find more of the right chunks.</details>
<details><summary>11. Why should you treat model output as untrusted?</summary>It can be wrong or manipulated by prompt injection; showing it as HTML or running it as code can cause XSS or injection attacks.</details>
<details><summary>12. What is LLM-as-judge?</summary>Using a model with a clear rubric to score outputs in evals. Check it against human ratings.</details>
<details><summary>13. Name two ways to cut LLM cost.</summary>Smaller models where they pass evals, prompt caching, batch APIs, shorter prompts and fewer chunks, per-user limits.</details>
<details><summary>14. How do you keep RAG from leaking documents?</summary>Filter by the user's permissions before retrieval, and separate or strictly filter data per customer.</details>
<details><summary>15. When should you fine-tune instead of prompting or RAG?</summary>Only when prompting can't give a consistent style, format or narrow skill, you have many good examples, and evals show it helps. For knowledge, use RAG.</details>
<details><summary>16. What does human oversight mean for AI features?</summary>A person reviews high-stakes outputs (money, health, jobs, legal), and users can appeal or reach a human.</details>
<details><summary>17. Name two widely used AI governance references.</summary>The EU AI Act (law, in force in stages) and the NIST AI Risk Management Framework (voluntary guide).</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) | 2025 (Nov 2024) | New: System Prompt Leakage, Vector and Embedding Weaknesses; Prompt Injection still #1 |
| [Model Context Protocol](https://modelcontextprotocol.io/) | Spec 2026-07-28 | Open standard for tools and data; OAuth 2.1 for remote servers (added 2025) |
| [NIST SP 800-218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) | Final | Secure development practices for generative AI |
| [Anthropic — Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Current | Start simple; workflows before agents |
| [Claude docs — prompt engineering](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview) | Current | Clear instructions, examples, XML tags, structured output |

More reading:
- [Tenable — OWASP LLM Top 10 2025 update](https://www.tenable.com/blog/what-you-must-know-about-the-owasp-top-10-for-llm-applications-2025-update)
- [MCP authorization spec](https://modelcontextprotocol.io/specification/latest/basic/authorization)
