"""Build the FSD pages from the .md files in this folder.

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
    ("FUNDAMENTALS.md", "fundamentals.html", "fu", "Programming fundamentals",
     "Clean code, SOLID and design principles, design patterns, data structures, algorithms and Big O, TypeScript and Python skills, refactoring, debugging."),
    ("FRONTEND.md", "frontend.html", "fe", "Frontend + UI/UX",
     "Public sites, login screens, forms, data screens, UI/UX design, accessibility, speed, SEO, browser security."),
    ("BACKEND.md", "backend.html", "be", "Backend",
     "APIs, business logic, databases (in depth), authentication, permissions, payments and integrations, background jobs, server security."),
    ("SECURITY.md", "security.html", "se", "Security, privacy and compliance",
     "Threat modeling, secure development, team access, secrets, infrastructure, incident response, privacy, Philippine Data Privacy Act, GDPR."),
    ("TESTING.md", "testing.html", "te", "Testing",
     "Test strategy, unit, integration and end-to-end tests, test data, CI, accessibility, load and security testing."),
    ("DEVOPS.md", "devops.html", "do", "DevOps, cloud and hosting",
     "Git workflow, CI/CD, Docker, environments, releases and rollbacks, hosting choices, cloud basics, DNS, HTTPS, CDN, costs."),
    ("SYSTEM.md", "system.html", "sy", "System design and architecture",
     "Requirements and estimates, monolith vs microservices, data, queues and events, caching, scaling, reliability, C4 diagrams, ADRs."),
    ("AI.md", "ai.html", "ai", "AI / LLM development",
     "Prompting, calling models, structured output, RAG, tools and agents, MCP, evals, cost and speed, OWASP LLM Top 10."),
    ("MOBILE.md", "mobile.html", "mo", "Mobile and cross-platform",
     "Web vs PWA vs React Native/Expo vs Flutter vs native, mobile UI, offline data, permissions, performance, store release, mobile security."),
    ("TEAM.md", "team.html", "tm", "Team and process",
     "Agile, tickets and user stories, estimating, code review, documentation, communication, quality habits, AI in the team, growing as a developer."),
    ("FOUNDATIONS.md", "foundations.html", "fo", "Computer and network foundations",
     "Operating systems, processes and threads, concurrency, memory, TCP/IP and TLS, Linux command line, encoding, statistics for developers."),
    ("MAINTENANCE.md", "maintenance.html", "ma", "Maintenance and legacy code",
     "Learning a codebase, safe changes, upgrades, deprecation, zero-downtime data migrations, rewrites, technical debt, ownership."),
    ("GLOSSARY.md", "glossary.html", "gl", "Glossary",
     "Every important term in FSD with a one-line plain meaning and the page that explains it."),
]

# Full stack topics not written yet: (title, what it covers)
MISSING = []

CSS = """
:root{color-scheme:dark;--desk:#101011;--paper:#1c1c1e;--fg:#e8e8ed;--muted:#8e8e93;--line:#2f2f32;--accent:#f0b400;--soft:#262628}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{overflow-x:clip;margin:0;background:var(--desk);color:var(--fg);font:15px/1.65 -apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue","Segoe UI",sans-serif;-webkit-font-smoothing:antialiased;padding:16px}
.window{min-height:calc(100vh - 32px);background:var(--paper);border-radius:12px;box-shadow:0 0 0 1px rgba(255,255,255,.06),0 12px 40px rgba(0,0,0,.5);overflow:clip}
.bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:8px;height:44px;padding:0 16px;background:var(--paper);border-bottom:1px solid var(--line)}
.dot{width:12px;height:12px;border-radius:50%;flex:none}
.dot.r{background:#ff5f57}.dot.y{background:#febc2e}.dot.g{background:#28c840}
.bar nav{margin-left:auto;font-size:13px;white-space:nowrap;overflow-x:auto;scrollbar-width:none;min-width:0}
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
.dots{display:flex;gap:8px}
.mside{display:contents}
.mbtn{display:none;align-items:center;justify-content:center;width:34px;height:34px;border:0;background:none;color:var(--muted);border-radius:8px;cursor:pointer;padding:0;text-decoration:none}
.mbtn:hover,.mbtn[aria-expanded="true"]{background:var(--soft);color:var(--fg)}
.mbtn svg{width:20px;height:20px}
.scrim{display:none}
@media (max-width:768px){
.bar{display:grid;grid-template-columns:1fr auto 1fr;padding:0 6px;z-index:6}
.mside{display:flex;align-items:center;gap:2px;grid-row:1}
.mside.l{grid-column:1;justify-self:start}
.mside.r{grid-column:3;justify-self:end}
.dots{grid-column:2;grid-row:1}
.mbtn{display:inline-flex}
.bar nav{position:fixed;top:44px;right:0;bottom:0;width:min(280px,80vw);margin:0;padding:12px;display:flex;flex-direction:column;gap:2px;background:var(--paper);border-left:1px solid var(--line);font-size:15px;white-space:normal;overflow-y:auto;transform:translateX(100%);visibility:hidden;transition:transform .25s ease,visibility .25s}
.bar nav a{margin:0;padding:10px 12px;border-radius:8px}
.bar nav a[href="index.html"]{display:none}
.bar nav a.here{background:var(--soft);color:var(--accent)}
body.nav-open .bar nav{transform:none;visibility:visible}
.layout .toc{display:block;position:fixed;top:44px;left:0;bottom:0;z-index:5;width:min(300px,85vw);max-height:none;background:var(--paper);transform:translateX(-100%);visibility:hidden;transition:transform .25s ease,visibility .25s}
body.toc-open .layout .toc{transform:none;visibility:visible}
.scrim{position:fixed;inset:44px 0 0;z-index:4;background:rgba(0,0,0,.5)}
body.nav-open .scrim,body.toc-open .scrim{display:block}
}
.enter-forward .window{transform:translateX(100%);opacity:.4}.enter-back .window{transform:translateX(-100%);opacity:.4}
"""

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='%231c1c1e'/><path d='M32 12 52 22 32 32 12 22z' fill='%23f0b400'/><path d='M14 31.5 32 40.5 50 31.5' fill='none' stroke='%23f0b400' stroke-width='4' stroke-linecap='round' stroke-linejoin='round' opacity='.75'/><path d='M14 41.5 32 50.5 50 41.5' fill='none' stroke='%23f0b400' stroke-width='4' stroke-linecap='round' stroke-linejoin='round' opacity='.45'/></svg>">
<meta name="theme-color" content="#1c1c1e">
<style>{css}</style>
<script>try{{var d=sessionStorage.getItem("fsd-dir");if(d&&!matchMedia("(prefers-reduced-motion: reduce)").matches){{document.documentElement.classList.add("enter-"+d);setTimeout(function(){{document.documentElement.classList.remove("enter-forward","enter-back")}},1500)}}}}catch(e){{}}</script>
</head>
<body>
<div class="window">
<div class="bar"><span class="mside l">{mleft}</span><span class="dots"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span></span><nav id="topics">{nav}</nav><span class="mside r">{mright}</span></div><div class="scrim"></div>
{content}
</div>
<script>{script}</script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
<script>{transition}</script>
<script>{menu}</script>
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
// Last Read: when the page is opened through serve.py (start.bat), changing a date saves it into the
// topic's .md file, rebuilds the pages, commits and pushes to GitHub.
const served=['127.0.0.1','localhost'].includes(location.hostname);
document.querySelectorAll('.lr input').forEach(inp=>{
  const md=inp.dataset.md, msg=inp.closest('.card').querySelector('.saved');
  const local=!served&&localStorage.getItem('fsd-lastread-'+md);
  if(local&&local>inp.value)inp.value=local;
  inp.addEventListener('change',async()=>{
    if(!inp.value)return;
    if(!served){localStorage.setItem('fsd-lastread-'+md,inp.value);msg.textContent='Kept in this browser only.';return;}
    inp.disabled=true;msg.textContent='Saving to GitHub…';
    try{
      const r=await fetch('/api/last-read',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({md,date:inp.value})});
      const d=await r.json();msg.textContent=d.ok?d.message+'.':'Not saved: '+d.message;
    }catch(e){msg.textContent='Not saved: the start.bat window is closed.';}
    inp.disabled=false;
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
    if current == "index.html":
        return ""
    short = {"frontend.html": "Frontend", "security.html": "Security", "devops.html": "DevOps", "fundamentals.html": "Fundamentals", "foundations.html": "Foundations", "maintenance.html": "Maintenance",
             "system.html": "System design", "ai.html": "AI / LLM", "mobile.html": "Mobile", "team.html": "Team"}
    items = [("index.html", "Home")] + [(page, short.get(page, title)) for _, page, _, title, _ in TOPICS]
    out = []
    for href, label in items:
        cls = ' class="here"' if href == current else ""
        out.append(f'<a href="{href}"{cls}>{label}</a>')
    return "".join(out)


ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ICON_BACK = ICON.format('<path d="M15 18l-6-6 6-6"/>')
ICON_TOC = ICON.format('<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>')
ICON_MENU = ICON.format('<path d="M4 6h16M4 12h16M4 18h16"/>')


def mobile_buttons(name):
    """Phone-only top bar: back arrow + contents button (left), topics menu (right)."""
    if name == "index.html":
        return {"mleft": "", "mright": ""}
    return {
        "mleft": f'<a class="mbtn" href="index.html" aria-label="Back to home">{ICON_BACK}</a>'
                 f'<button class="mbtn" data-open="toc" aria-label="Contents of this topic" aria-expanded="false">{ICON_TOC}</button>',
        "mright": f'<button class="mbtn" data-open="nav" aria-label="Other topics" aria-controls="topics" aria-expanded="false">{ICON_MENU}</button>',
    }


MENU_SCRIPT = r"""
(function(){
  const btns=document.querySelectorAll('.mbtn[data-open]');
  if(!btns.length) return;
  const close=()=>{document.body.classList.remove('nav-open','toc-open');btns.forEach(b=>b.setAttribute('aria-expanded','false'));};
  btns.forEach(b=>b.addEventListener('click',()=>{
    const cls=b.dataset.open+'-open', was=document.body.classList.contains(cls);
    close();
    if(!was){document.body.classList.add(cls);b.setAttribute('aria-expanded','true');}
  }));
  document.querySelector('.scrim').addEventListener('click',close);
  document.querySelectorAll('.toc a').forEach(a=>a.addEventListener('click',close));
  addEventListener('keydown',e=>{if(e.key==='Escape')close();});
  matchMedia('(min-width:769px)').addEventListener('change',close);
})();
"""


def write(name, title, content, script):
    (ROOT / name).write_text(
        PAGE.format(title=title, css=CSS, nav=nav(name), content=content, script=script, transition=TRANSITION,
                    menu=MENU_SCRIPT, **mobile_buttons(name)), encoding="utf-8"
    )
    print("Built", name)


def main():
    for md, page, p, title, _ in TOPICS:
        body, toc = build_doc((ROOT / md).read_text(encoding="utf-8"), p)
        items = "".join(
            f'<li class="l{lvl}"><a href="#{hid}">{html.escape(text)}</a></li>' for lvl, hid, text in toc
        )
        content = f'<div class="layout"><aside class="toc"><ul>{items}</ul></aside><main class="page">{body}</main></div>'
        write(page, f"{title} — FSD", content, TOPIC_SCRIPT)

    ready = "".join(
        f'<div class="card topic"><h3>{title}</h3><p>{html.escape(desc)}</p>'
        f'<a class="open" href="{page}">Open {title} →</a>'
        f'<label class="lr">Last Read <input type="date" value="{last_read(md)}" data-md="{md}"></label>'
        f'<div class="saved" aria-live="polite"></div></div>'
        for md, page, p, title, desc in TOPICS
    )
    todo = "".join(
        f'<div class="card todo"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>'
        for t, d in MISSING
    )
    content = (
        '<main class="home"><h1>FSD</h1>'
        '<p class="lead">Full Stack Development and AI/LLM development, based on current industry standards. '
        'Pick a topic to review.</p>'
        f'<div class="cards">{ready}</div>'
        + (f'<h2>Still missing for full stack development ({len(MISSING)})</h2>'
           '<p class="lead">Topics to write next. Each one gets its own page in the same format.</p>'
           f'<div class="cards">{todo}</div>' if MISSING else '')
        + '</main>'
    )
    write("index.html", "FSD", content, HOME_SCRIPT)


# Page slide: opening a topic slides right-to-left; going Home slides left-to-right.
TRANSITION = r"""
(function(){
  const root=document.documentElement;
  const clearEnter=()=>root.classList.remove('enter-forward','enter-back');
  if(!window.gsap){ clearEnter(); sessionStorage.removeItem('fsd-dir'); return; }
  const win=document.querySelector('.window');
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isHome=p=>/(^|\/)(index\.html)?$/.test(p);
  const dir=sessionStorage.getItem('fsd-dir');
  sessionStorage.removeItem('fsd-dir');
  if(dir && !reduce){
    gsap.set(win,{xPercent:dir==='back'?-100:100,opacity:0.4});
    clearEnter();
    gsap.fromTo(win,{xPercent:dir==='back'?-100:100,opacity:0.4},
      {xPercent:0,opacity:1,duration:0.45,ease:'power3.out',clearProps:'transform,opacity'});
  }
  clearEnter();
  addEventListener('pageshow',e=>{ if(e.persisted){
    clearEnter(); sessionStorage.removeItem('fsd-dir');
    document.body.classList.remove('nav-open','toc-open');
    gsap.killTweensOf(win); gsap.set(win,{clearProps:'transform,opacity'});
  }});
  document.addEventListener('click',e=>{
    const a=e.target.closest('a[href]');
    if(!a||reduce||e.metaKey||e.ctrlKey||e.shiftKey||a.target) return;
    const href=a.getAttribute('href');
    if(!/^[\w-]+\.html$/.test(href)) return;
    if(href===location.pathname.split('/').pop()) return;
    e.preventDefault();
    const back=isHome(href);
    sessionStorage.setItem('fsd-dir',back?'back':'forward');
    document.body.classList.remove('nav-open','toc-open');
    gsap.to(win,{xPercent:back?100:-100,opacity:0.4,duration:0.35,ease:'power3.in',
      onComplete:()=>{location.href=href;}});
  });
})();
"""

if __name__ == "__main__":
    main()

