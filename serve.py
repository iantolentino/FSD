"""Run the FSD Reviewer locally and auto-save Last Read to GitHub.

Start:  python serve.py   (or double-click start.bat)
Opens http://127.0.0.1:8765 in your browser. When you change a Last Read date on the home page,
this server writes it into the topic's .md file, rebuilds the pages, commits and pushes to GitHub.
Only reachable from this computer.
"""
import json
import re
import subprocess
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock

import build

PORT = 8765
ROOT = build.ROOT
ALLOWED = {md: title for md, _, _, title, _ in build.TOPICS}
lock = Lock()


def git(*args):
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout) else "git failed")
    return r.stdout


def save_last_read(md, iso_date):
    if md not in ALLOWED:
        raise ValueError("Unknown topic file")
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", iso_date or "")
    if not m:
        raise ValueError("Date must be YYYY-MM-DD")
    us = f"{m.group(2)}/{m.group(3)}/{m.group(1)}"
    path = ROOT / md
    text = path.read_text(encoding="utf-8")
    line = f"**Last Read:** {us}"
    if re.search(r"^\*\*Last Read:\*\*.*$", text, re.M):
        new = re.sub(r"^\*\*Last Read:\*\*.*$", line, text, count=1, flags=re.M)
    else:
        new = re.sub(r"^(# .*\n)", lambda h: h.group(1) + "\n" + line + "\n", text, count=1)
    if new == text:
        return f"{ALLOWED[md]} already set to {us}"
    path.write_text(new, encoding="utf-8")
    build.main()
    git("add", "-A")
    git("commit", "-m", f"Last Read {ALLOWED[md]}: {us}")
    git("push")
    return f"Saved {us} and pushed to GitHub"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT), **k)

    def do_POST(self):
        if self.path != "/api/last-read":
            return self.send_error(404)
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            with lock:
                msg = save_last_read(body.get("md"), body.get("date"))
            self._json(200, {"ok": True, "message": msg})
        except Exception as e:  # report any failure to the page
            self._json(400, {"ok": False, "message": str(e)})

    def _json(self, code, data):
        out = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        if self.command == "POST":
            super().log_message(fmt, *args)


if __name__ == "__main__":
    build.main()
    url = f"http://127.0.0.1:{PORT}/index.html"
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"FSD Reviewer running at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
