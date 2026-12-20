# FSD

My daily book for **Full Stack Development (FSD)** and AI/LLM development, based on current industry standards (OWASP, WCAG, NIST, Google Core Web Vitals, Nielsen Norman Group).

Each topic explains what the area covers, the order to build things in, the best practices, the security checks, and review questions to test yourself.

## How to open it

Double-click **`index.html`**. It opens in your browser, with no internet or install needed.

- The home page has a button for each topic, and a **Last Read** date you set yourself.
- Inside a topic, the menu on the left jumps to any section. In the build-order table, click a name in the "Where to read" column to jump to its section.
- Review questions show the question first. Click to see the answer.

## Last Read

Each topic's date is stored in its `.md` file, on the line `**Last Read:** MM/DD/YYYY`, so it's saved in Git.

To change a date and save it to GitHub automatically:
1. Double-click **`start.bat`**. A small window opens and FSD opens in your browser at `http://127.0.0.1:8765`.
2. Change the date under a topic's button on the home page.
3. It's written into the `.md` file, the pages are rebuilt, and the change is committed and pushed. The card says "Saved … and pushed to GitHub".
4. Close the `start.bat` window when you're done.

If you open `index.html` directly or on GitHub Pages, a date you change is kept in that browser only.

## Topics

| Topic | Source file | Page |
|-------|-------------|------|
| Frontend + UI/UX | `FRONTEND.md` | `frontend.html` |
| Backend (includes databases) | `BACKEND.md` | `backend.html` |
| Security, privacy and compliance | `SECURITY.md` | `security.html` |
| Testing | `TESTING.md` | `testing.html` |
| DevOps, cloud and hosting | `DEVOPS.md` | `devops.html` |
| System design and architecture | `SYSTEM.md` | `system.html` |
| AI / LLM development | `AI.md` | `ai.html` |
| Mobile and cross-platform | `MOBILE.md` | `mobile.html` |
| Team and process | `TEAM.md` | `team.html` |

Topics still to write are listed on the home page under "Still missing".

## Folder contents

| File | What it is |
|------|------------|
| `*.md` | The content. Edit these. |
| `*.html` | The pages you read. Generated, so don't edit them by hand. |
| `build.py` | Turns the `.md` files into the `.html` pages. |
| `serve.py`, `start.bat` | Run FSD locally and auto-save Last Read to GitHub. |

## Updating the pages

After editing any `.md` file, rebuild the pages:

```powershell
python build.py
```

This needs Python 3 and the `markdown` package (`pip install markdown`).

`build.py` checks every "Where to read" link. If a name doesn't match a real heading, it stops and tells you which link is broken.

## Writing a topic

Every topic `.md` file follows the same layout:

1. **What it covers**: a table of areas.
2. **Build order**: the steps from first to last. The "Where to read" column links to sections, written like `Database (Section 3C)` or `Security: Login screens (Section 4)`.
3. **Best practices**: groups labeled `### A.`, `### B.`, and so on.
4. **Security checks**: groups with plain headings.
5. **Review questions**: `<details><summary>Question</summary>Answer</details>`.
6. **Sources and what's new**: a table of standards, versions and links.

Then, in `build.py`:

1. Add the topic to `TOPICS`.
2. Remove it from `MISSING`.
3. Run `python build.py`.
