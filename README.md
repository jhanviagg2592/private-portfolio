# Jhanvi Aggarwal — Portfolio

A Streamlit portfolio website with magazine-style typography, file-driven case studies and dashboards, and zero-code content updates.

---

## ⚠ BEFORE DEPLOY — Blur dashboard images

The `assets/dashboards/*.jpg` screenshots currently contain **real client names, employee names, deal IDs, and financial figures** copied directly from your work environment. **DO NOT push to GitHub or deploy to Streamlit Cloud until each image is manually blurred.**

**What to blur in each image:**
- Client/company names (e.g., "JSW Renewable", "SBI", "HSBC", "Vodafone")
- Employee names ("Soumya Shah GAA", "Aayush Jain GAA", etc.)
- Deal numbers / JID codes (e.g., "5654 - GGN - Capital Gain - …")
- ₹ figures and totals
- Any other PII that identifies a real person or client

**What's safe to leave visible:**
- Dashboard layout, structure, chart types
- Column/field labels (Total, IGST, CGST, SGST, Stage Name, etc.)
- Time periods / month labels
- Tab names (In progress / Closed / Conversion)

**Tools to use:** Snip & Sketch (Windows built-in), Paint.NET, Photoshop, GIMP, or any image editor with a blur/redact tool. Save each blurred image **with the same filename** to overwrite the original.

After blurring, verify by opening each `assets/dashboards/*.jpg` and confirming no PII is readable.

### Pre-deploy checklist

- [ ] All 8 `assets/dashboards/*.jpg` reviewed and PII/financial figures blurred
- [ ] Smoke-tested locally end-to-end (`python -m streamlit run Home.py`)
- [ ] LinkedIn URL still correct in `data/personal.json`
- [ ] No master/aspirational content on the public site
- [ ] `git status` shows expected files only (no `.venv/`, no `__pycache__/`)

---

## Local development (Windows / VS Code)

### 1. Open the folder in VS Code
Open `C:\Users\Admin\Downloads\PM-discussions\portfolio` as a workspace in VS Code.

### 2. Create and activate a virtual environment

In the VS Code terminal (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

If `python` isn't found, install Python 3.11+ from python.org first.

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Run the site

```powershell
streamlit run Home.py
```

The site opens automatically at `http://localhost:8501`. Files auto-reload on save (configured in `.streamlit/config.toml`).

---

## Folder layout

```
portfolio/
├── Home.py                      # Landing page
├── pages/
│   ├── 1_Case_Studies.py        # Index of all case studies
│   ├── 2_Case_Study.py          # Detail view (?case=<slug>)
│   └── 3_Resume.py              # Resume display + download
├── data/
│   ├── personal.json            # Bio, contacts, taglines
│   ├── experience.json          # Work history
│   ├── education.json           # Education + in-progress certs
│   ├── skills.json              # Categorized skills
│   └── case_studies/
│       └── invoice_followup.md  # Case study (frontmatter + markdown)
├── assets/
│   ├── styles.css               # All custom CSS
│   ├── resume.pdf               # Resume PDF for download
│   └── photo.jpg                # (Optional) hero photo
├── utils/
│   ├── render.py                # All HTML builders + CSS injection
│   └── content.py               # Frontmatter parsing, file loaders
├── .streamlit/config.toml       # Theme + server config
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Editing content

All content is data-driven — edit JSON or markdown files; no Python changes needed.

| To change… | Edit… |
|---|---|
| Name, tagline, contact info, services | `data/personal.json` |
| Work experience bullets | `data/experience.json` |
| Education / certifications-in-progress | `data/education.json` |
| Skills lists | `data/skills.json` |
| Existing case study text | `data/case_studies/<slug>.md` |
| Visual style (colors, fonts, spacing) | `assets/styles.css` |

---

## Adding a new case study

1. Create a new file in `data/case_studies/`, e.g. `lead_pipeline.md`
2. Begin the file with **YAML frontmatter** (between `---` lines), then markdown content. Use the existing `invoice_followup.md` as the template.
3. Required frontmatter fields:
   - `slug:` URL-friendly id (e.g. `lead-pipeline`)
   - `title:`, `subtitle:`, `role:`, `timeline:`, `tools:`, `domain:`
   - `hero_metrics:` list of `value`/`caption` pairs
   - `tags:` list of strings
   - `order:` integer for sort position (lower = first)
   - `featured: true` to feature on the home page
4. Save. Reload the site — the new case study auto-appears on the index and the home page (if featured).

---

## Replacing the hero photo

Drop a square JPG or PNG at `assets/photo.jpg`. If absent, the hero shows a stylized "JA" monogram instead — works fine until you have a professional headshot.

---

## Deploying to Streamlit Cloud (free)

### One-time setup

1. **Create a GitHub account** if you don't have one: github.com/signup (free).
2. **Create a new repository** (public or private) — e.g., `jhanvi-aggarwal/portfolio`.
3. **Initialize git in the portfolio folder**:

   ```powershell
   cd C:\Users\Admin\Downloads\PM-discussions\portfolio
   git init
   git add .
   git commit -m "Initial portfolio commit"
   git branch -M main
   git remote add origin https://github.com/<your-username>/portfolio.git
   git push -u origin main
   ```

4. **Sign in to Streamlit Cloud**: visit `share.streamlit.io` and sign in with GitHub.
5. **Click "New app"**:
   - Repository: `<your-username>/portfolio`
   - Branch: `main`
   - Main file path: `Home.py`
6. **Deploy**. After ~2 minutes, you get a URL like `https://jhanvi-aggarwal-portfolio.streamlit.app`.

### Future updates

Any change you make locally:

```powershell
git add .
git commit -m "Update <what>"
git push
```

Streamlit Cloud auto-redeploys within ~60 seconds. No manual step.

### Cold-start mitigation (recommended)

Streamlit Cloud free-tier apps sleep after ~7 days of no traffic. To make sure recruiters never hit a slow first load:

1. Sign up for **UptimeRobot** (free): uptimerobot.com
2. Add a new monitor:
   - Type: HTTP(s)
   - URL: your `*.streamlit.app` URL
   - Interval: 5 minutes
3. UptimeRobot pings the site, keeping it awake 24/7.

### Optional: custom domain

Streamlit Cloud's free tier doesn't support custom domains directly. Workarounds (most → least effort):

- **Cloudflare redirect** (~$10/yr for the domain, free Cloudflare account): buy `jhanviaggarwal.com` on Namecheap, point Cloudflare DNS at the streamlit.app URL via a redirect rule.
- **Direct on Streamlit Teams plan** ($250/yr) — overkill for v1.

---

## Honesty boundary

The content on this portfolio is **only what's currently true**. Aspirational items (certifications-in-progress, expanded skills, bigger numbers) get added the moment they're earned — not before. The `Master_Resume.docx` in the parent folder stays private as a roadmap.

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'streamlit'`** — virtual env isn't active. Run `.\.venv\Scripts\activate` first.

**Page shows raw HTML instead of rendered** — `unsafe_allow_html=True` is required everywhere; check that `utils/render.py` wasn't edited to remove it.

**Case study page shows "not found"** — slug in the URL must match the `slug:` field in the markdown's frontmatter (or the filename minus `.md`).

**Fonts look wrong** — Google Fonts blocked? Check internet access; the CSS uses CDN-hosted Fraunces + Inter.

**Streamlit Cloud says "Error installing requirements"** — make sure `requirements.txt` has no Windows-specific paths.
