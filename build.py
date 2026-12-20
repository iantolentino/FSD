"""Build the reviewer pages from the .md files in this folder.

Run:  python build.py
Creates index.html (landing page) plus one page per topic (frontend.html, backend.html).
Edit the .md files, then run this again to refresh the pages.
To add a topic: write its .md file, add it to TOPICS, and remove it from MISSING.
"""
import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).parent

# (md file, output page, id prefix, title, one-line description)
TOPICS = [
    ("FRONTEND.md", "frontend.html", "fe", "Frontend + UI/UX",
     "Public sites, login screens, forms, data screens, UI/UX design, accessibility, speed, SEO, browser security."),
    ("BACKEND.md", "backend.html", "be", "Backend",
     "APIs, business logic, databases (in depth), authentication, permissions, background jobs, server security."),
    ("TESTING.md", "testing.html", "te", "Testing",
     "Test strategy, unit, integration and end-to-end tests, test data, CI, accessibility, load and security testing."),
]

# Full stack topics not written yet: (title, what it covers)
MISSING = [
    ("Security, privacy and compliance", "Threat modeling, OWASP ASVS, secure SDLC, secrets management, incident response, pen tests; GDPR, Philippine Data Privacy Act, cookie consent, data retention, audit logs, accessibility law."),
    ("DevOps, cloud and hosting", "Git workflow, CI/CD, Docker, environments (dev, staging, production), cloud basics (Vercel, AWS, Azure, GCP), domains, DNS, HTTPS, CDN, infrastructure as code, rollbacks, costs."),
    ("Monitoring and observability", "Logs, metrics, traces (OpenTelemetry), error tracking, uptime checks, alerts, dashboards."),
    ("System design and architecture", "Monolith vs microservices, caching, queues, scaling, load balancing, high availability, architecture decision records."),
    ("AI / LLM development", "Calling LLM APIs, prompt design, structured output, tool use, RAG, agents, MCP, evals, AI security and cost control."),
    ("Web fundamentals", "How the web works: HTTP, DNS, browsers, cookies, CORS, caching headers, WebSockets."),
    ("Payments and integrations", "Stripe/PayMongo, webhooks, email/SMS services, OAuth with third parties, file storage."),
    ("Mobile and cross-platform", "Responsive web vs PWA vs native, React Native/Flutter basics, app store release."),
    ("Team and process", "Agile/Scrum, tickets, code reviews, documentation, estimating, working with designers and product owners."),
]

CSS = """
:root{color-scheme:dark;--desk:#101011;--paper:#1c1c1e;--fg:#e8e8ed;--muted:#8e8e93;--line:#2f2f32;--accent:#f0b400;--soft:#262628}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--desk);color:var(--fg);font:15px/1.65 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue","Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;padding:16px}
.window{min-height:calc(100vh - 32px);background:var(--paper);border-radius:12px;box-shadow:0 0 0 1px rgba(255,255,255,.06),0 12px 40px rgba(0,0,0,.5);overflow:clip}
.bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:8px;height:44px;padding:0 16px;background:var(--paper);border-bottom:1px solid var(--line)}
.dot{width:12px;height:12px;border-radius:50%;flex:none}
.dot.r{background:#ff5f57}.dot.y{background:#febc2e}.dot.g{background:#28c840}
.bar nav{margin-left:auto;font-size:13px;white-space:nowrap}
.bar nav a{color:var(--muted);text-decoration:none;margin-left:16px}
.bar nav a:hover,.bar nav a.here{color:var(--fg)}
.layout{display:grid;grid-template-columns:260px minmax(0,1fr)}
.toc{position:sticky;top:44px;align-self:start;max-height:calc(100vh - 92px);overflow-y:auto;padding:28px 12px 28px 20px;border-right:1px solid var(--line)}
.toc ul{list-style:none;margin:0;padding:0}
.toc a{display:block;color:var(--muted);text-decoration:none;font-size:13px;line-height:1.35;padding:4px 8px;border-radius:6px}
.toc a:hover{background:var(--soft);color:var(--fg)}
.toc .l2 a{color:var(--fg);font-weight:600;margin-top:10px}
.toc .l3 a{padding-left:18px}
.toc a.current{background:var(--soft);color:var(--accent)}
.page{padding:40px clamp(20px,4vw,64px) 80px;min-width:0}
h1{font-size:clamp(24px,2.4vw,32px);font-weight:700;letter-spacing:-.02em;margin:0 0 2px}
h2{font-size:20px;font-weight:600;letter-spacing:-.01em;margin:44px 0 10px}
h3{font-size:16px;font-weight:600;margin:26px 0 6px}
h1,h2,h3{scroll-margin-top:60px}
:target{animation:flash 1.5s ease-out}
@keyframes flash{from{background:#4a3c00}to{background:transparent}}
.lastread{color:var(--muted);font-size:13px;margin:0 0 20px}
p,li{max-width:90ch}
ul{padding-left:20px}
li{margin:3px 0}
li::marker{color:var(--muted)}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
strong{font-weight:600}
code{font:13px "SF Mono",ui-monospace,Menlo,Consolas,monospace;background:var(--soft);padding:1px 5px;border-radius:4px}
blockquote{margin:10px 0;padding:2px 14px;border-left:3px solid var(--accent);color:var(--muted)}
hr{display:none}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0}
.tablewrap{overflow-x:auto}
th,td{text-align:left;vertical-align:top;padding:7px 10px;border-bottom:1px solid var(--line)}
th{font-weight:600;color:var(--muted);font-size:12px;text-transform:uppercase;letter-spacing:.04em}
td:first-child{font-weight:500}
details{border-bottom:1px solid var(--line);max-width:90ch}
summary{cursor:pointer;padding:9px 0;font-weight:500;list-style:none}
summary::-webkit-details-marker{display:none}
summary::before{content:"›";display:inline-block;width:16px;color:var(--muted);transition:transform .15s}
details[open] summary::before{transform:rotate(90deg)}
.answer{padding:0 0 10px 16px;color:var(--muted)}
.home{padding:56px clamp(20px,5vw,80px) 80px}
.home .lead{color:var(--muted);max-width:70ch;margin:6px 0 32px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}
.card{display:block;border:1px solid var(--line);border-radius:10px;padding:20px;color:var(--fg);background:var(--paper)}
.card.topic:hover{border-color:var(--accent)}
.card .open{display:inline-block;margin-top:14px;font-size:13px;font-weight:600;color:var(--fg);background:var(--soft);border:1px solid var(--line);border-radius:8px;padding:7px 12px}
.card .open:hover{text-decoration:none;border-color:var(--accent);color:var(--accent)}
.card .lr{display:flex;align-items:center;gap:8px;margin-top:14px;font-size:12px;color:var(--muted)}
.card .lr input{font:inherit;font-size:13px;color:var(--fg);background:var(--soft);border:1px solid var(--line);border-radius:6px;padding:4px 6px}
.card .lr input:focus{outline:2px solid var(--accent);outline-offset:1px}
.card .saved{font-size:12px;color:var(--muted);min-height:1em;margin-top:6px}
.connect{font:inherit;font-size:12px;color:var(--muted);background:none;border:1px dashed var(--line);border-radius:6px;padding:4px 10px;cursor:pointer;margin-top:16px}
.connect:hover{color:var(--fg);border-color:var(--accent)}
.card h3{margin:0 0 6px;font-size:17px}
.card p{margin:0;color:var(--muted);font-size:14px}
.card .lastread-home{margin-top:10px;font-size:12px}
.card .go{display:inline-block;margin-top:14px;font-size:13px;font-weight:600;color:var(--accent)}
.card.todo{background:var(--soft);border-style:dashed}
.tag{display:inline-block;font-size:11px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.home h2{margin-top:48px}
@media (max-width:1000px){.layout{display:block}.toc{display:none}}
@media (max-width:640px){body{padding:0}.window{border-radius:0;min-height:100vh}.page,.home{padding:24px 16px 64px}.bar nav a{margin-left:12px}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}:target{animation:none}}
"""

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
<div class="window">
<div class="bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span><nav>{nav}</nav></div>
{content}
</div>
<script>{script}</script>
</body>
</html>
"""

TOPIC_SCRIPT = """
// Indent answers.
document.querySelectorAll('details').forEach(d=>{const s=d.querySelector('summary'),w=document.createElement('div');w.className='answer';
  while(s.nextSibling)w.appendChild(s.nextSibling);d.appendChild(w)});
// Let wide tables scroll sideways on small screens.
document.querySelectorAll('.page table').forEach(t=>{const w=document.createElement('div');w.className='tablewrap';t.before(w);w.appendChild(t)});
// Highlight the current section in the side menu.
const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){
  document.querySelectorAll('.toc a').forEach(a=>a.classList.toggle('current',a.getAttribute('href')==='#'+e.target.id));}}),
  {rootMargin:'0px 0px -75% 0px'});
document.querySelectorAll('.page h2[id],.page h3[id]').forEach(h=>obs.observe(h));
"""

HOME_SCRIPT = """
// Last Read: the date is stored in each .md file ("**Last Read:** MM/DD/YYYY"), so it is saved in Git.
// Changing a date writes it into the .md file through the browser's File System Access API (Chrome/Edge).
const DB='fsd-reviewer', STORE='handles';
const idb=()=>new Promise((ok,no)=>{const r=indexedDB.open(DB,1);r.onupgradeneeded=()=>r.result.createObjectStore(STORE);r.onsuccess=()=>ok(r.result);r.onerror=()=>no(r.error)});
const idbGet=async k=>{const d=await idb();return new Promise(ok=>{const q=d.transaction(STORE).objectStore(STORE).get(k);q.onsuccess=()=>ok(q.result);q.onerror=()=>ok(null)})};
const idbSet=async(k,v)=>{const d=await idb();return new Promise(ok=>{const tx=d.transaction(STORE,'readwrite');tx.objectStore(STORE).put(v,k);tx.oncomplete=ok})};
const canWrite='showDirectoryPicker' in window;
const connectBtn=document.querySelector('.connect');
if(!canWrite)connectBtn.textContent='Saving to the .md files needs Chrome or Edge. Dates are kept in this browser only.';

async function folder(ask){
  let h=await idbGet('dir');
  if(h&&(await h.queryPermission({mode:'readwrite'}))==='granted')return h;
  if(h&&ask&&(await h.requestPermission({mode:'readwrite'}))==='granted')return h;
  if(!ask)return null;
  h=await showDirectoryPicker({mode:'readwrite'});await idbSet('dir',h);return h;
}
connectBtn.onclick=async()=>{if(!canWrite)return;try{const h=await folder(true);connectBtn.textContent='Connected to folder: '+h.name;}catch(e){}};
folder(false).then(h=>{if(h)connectBtn.textContent='Connected to folder: '+h.name}).catch(()=>{});

async function saveToMd(md,us){
  const dir=await folder(true);
  const fh=await dir.getFileHandle(md);
  let text=await (await fh.getFile()).text();
  const line='**Last Read:** '+us;
  if(/^\\*\\*Last Read:\\*\\*.*$/m.test(text))text=text.replace(/^\\*\\*Last Read:\\*\\*.*$/m,line);
  else text=text.replace(/^(# .*\\n)/,'$1\\n'+line+'\\n');
  const w=await fh.createWritable();await w.write(text);await w.close();
}
document.querySelectorAll('.lr input').forEach(inp=>{
  const md=inp.dataset.md, key='fsd-lastread-'+md, msg=inp.closest('.card').querySelector('.saved');
  const local=localStorage.getItem(key);
  if(local&&local>inp.value)inp.value=local;   // newer date saved in this browser but not built yet
  inp.addEventListener('change',async()=>{
    if(!inp.value)return;
    localStorage.setItem(key,inp.value);
    const [y,m,d]=inp.value.split('-'), us=m+'/'+d+'/'+y;
    if(!canWrite){msg.textContent='Saved in this browser only.';return;}
    try{await saveToMd(md,us);msg.textContent='Saved to '+md+'. Commit it to keep it on GitHub.';connectBtn.textContent='Connected to folder: '+(await idbGet('dir')).name;}
    catch(e){msg.textContent='Not saved to '+md+' ('+e.message+'). Kept in this browser.';}
  });
});
"""


def last_read(md):
    """Read '**Last Read:** MM/DD/YYYY' from the .md file, as YYYY-MM-DD for the date field."""
    m = re.search(r"^\*\*Last Read:\*\*\s*(\d{2})/(\d{2})/(\d{4})", (ROOT / md).read_text(encoding="utf-8"), re.M)
    return f"{m.group(3)}-{m.group(1)}-{m.group(2)}" if m else ""


def slug(text):
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\(.*?\)", "", text)
    text = text.split("—")[0]
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build_doc(md_text, p):
    md_text = re.sub(r"^\*\*Last Read:\*\*.*\n", "", md_text, flags=re.M)
    body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    toc, state = [], {"section": ""}

    def add_id(m):
        level, inner = m.group(1), m.group(2)
        text = re.sub(r"<[^>]+>", "", inner)
        if level == "1":
            return f'<h1 id="top" data-doc="{p}">{inner}</h1>'
        if level == "2":
            num = re.match(r"(\d+)\.", text)
            state["section"] = num.group(1) if num else slug(text)
            hid = f"s{state['section']}"
        else:
            letter = re.match(r"([A-Z])\.\s", text)
            hid = f"{state['section']}{letter.group(1).lower()}" if letter else f"{state['section']}-{slug(text)}"
        toc.append((int(level), hid, text))
        return f'<h{level} id="{hid}">{inner}</h{level}>'

    body = re.sub(r"<h([123])>(.*?)</h\1>", add_id, body)
    ids = {hid for _, hid, _ in toc}

    def link(m):
        raw, ref = m.group(1), m.group(2)
        name = raw.strip()
        lead = raw[: len(raw) - len(raw.lstrip())]
        if ref == "4":
            sec = re.match(r"Security: (.+)", name)
            target = f"4-{slug(sec.group(1))}" if sec else "s4"
        else:
            target = ref.lower()
        if target not in ids:
            raise SystemExit(f"Broken link in {p}: '{name}' -> #{target}")
        return f'{lead}<a href="#{target}">{name}</a>'

    # Turn "Database (Section 3C)" into a link to that section.
    body = re.sub(r"([^,<>|]+?) \(Section (\d[A-Z]?)\)", link, body)
    return body, toc


def nav(current):
    items = [("index.html", "Home")] + [(page, title) for _, page, _, title, _ in TOPICS]
    out = []
    for href, label in items:
        cls = ' class="here"' if href == current else ""
        out.append(f'<a href="{href}"{cls}>{label}</a>')
    return "".join(out)


def write(name, title, content, script):
    (ROOT / name).write_text(
        PAGE.format(title=title, css=CSS, nav=nav(name), content=content, script=script), encoding="utf-8"
    )
    print("Built", name)


def main():
    for md, page, p, title, _ in TOPICS:
        body, toc = build_doc((ROOT / md).read_text(encoding="utf-8"), p)
        items = "".join(
            f'<li class="l{lvl}"><a href="#{hid}">{html.escape(text)}</a></li>' for lvl, hid, text in toc
        )
        content = f'<div class="layout"><aside class="toc"><ul>{items}</ul></aside><main class="page">{body}</main></div>'
        write(page, f"{title} — FSD Reviewer", content, TOPIC_SCRIPT)

    ready = "".join(
        f'<div class="card topic"><span class="tag">Reviewer</span><h3>{title}</h3><p>{html.escape(desc)}</p>'
        f'<a class="open" href="{page}">Open {title} →</a>'
        f'<label class="lr">Last Read <input type="date" value="{last_read(md)}" data-md="{md}"></label>'
        f'<div class="saved" aria-live="polite"></div></div>'
        for md, page, p, title, desc in TOPICS
    )
    todo = "".join(
        f'<div class="card todo"><span class="tag">Not written yet</span><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>'
        for t, d in MISSING
    )
    content = (
        '<main class="home"><h1>FSD Reviewer</h1>'
        '<p class="lead">Full Stack Development (FSD) and AI/LLM developer reviewer, based on current industry standards. '
        'Pick a topic to review.</p>'
        f'<div class="cards">{ready}</div>'
        '<button class="connect" type="button">Connect folder (to save Last Read into the .md files)</button>'
        f'<h2>Still missing for full stack development ({len(MISSING)})</h2>'
        '<p class="lead">Topics to write next. Each one gets its own page in the same format.</p>'
        f'<div class="cards">{todo}</div></main>'
    )
    write("index.html", "FSD Reviewer", content, HOME_SCRIPT)

    old = ROOT / "reviewer.html"
    if old.exists():
        old.unlink()
        print("Removed reviewer.html (replaced by index.html + topic pages)")


if __name__ == "__main__":
    main()
