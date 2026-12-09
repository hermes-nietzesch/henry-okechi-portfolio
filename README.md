# Henry Okechi — Physician & AI Systems Builder

Static HTML/CSS/JS portfolio generated from canonical JSON sources (`projects.json` and `research.json`) via `build.py`, retaining the Obsidian & Ivory editorial design system.

## Canonical Sources
- `projects.json` — Categorized project hierarchy (Primary Medical Technology, Research & Applied AI, Additional Engineering, Previous Ventures & Professional Experience).
- `research.json` — Structured Research Lab entries (research question, hypothesis, methodology, architecture, experimental results, limitations, status, future directions, supporting artifacts).
- `build.py` — Generates `index.html`, `work.html`, `research.html`, `about.html`, `contact.html`, and all `projects/*.html` case studies.

## Build & Preview Locally
```bash
python build.py
python -m http.server 4173
```
Then visit `http://localhost:4173`.
