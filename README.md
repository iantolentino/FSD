# FSD Reviewer

A reviewer for **Full Stack Development (FSD)** and AI/LLM development, based on current industry standards (OWASP, WCAG, NIST, Google Core Web Vitals, Nielsen Norman Group).

Each topic explains what the area covers, the order to build things in, the best practices, the security checks, and review questions to test yourself.

## How to open it

Double-click **`index.html`**. It opens in your browser, with no internet or install needed.

- The home page has a button for each topic, and a **Last Read** date you set yourself.
- Inside a topic, the menu on the left jumps to any section. In the build-order table, click a name in the "Where to read" column to jump to its section.
- Review questions show the question first. Click to see the answer.

## Last Read

Each topic's date is stored in its `.md` file, on the line `**Last Read:** MM/DD/YYYY`, so it is saved in Git with everything else.

To update it, change the date under a topic's button on the home page:
- **Chrome or Edge:** the first time, click **Connect folder** and pick this folder. After that, changing a date writes it straight into the `.md` file. Then commit and push to save it on GitHub.
- **Other browsers:** the date is kept in that browser only. You can also edit the line in the `.md` file by hand.

Run `python build.py` afterwards so the pages show the new dates.

## Topics

| Topic | Source file | Page |
|-------|-------------|------|
| Frontend + UI/UX | `FRONTEND.md` | `frontend.html` |
| Backend (includes databases) | `BACKEND.md` | `backend.html` |
| Testing | `TESTING.md` | `testing.html` |

Topics still to write are listed on the home page under "Still missing".

## Folder contents

| File | What it is |
|------|------------|
| `*.md` | The content. Edit these. |
| `*.html` | The pages you read. Generated, so don't edit them by hand. |
| `build.py` | Turns the `.md` files into the `.html` pages. |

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
