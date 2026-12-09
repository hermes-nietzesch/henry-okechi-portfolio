"""Build the static portfolio for Henry Okechi — Physician & AI Systems Builder.
Canonical data sources: projects.json, research.json.
Usage: python build.py
"""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
PROJECTS = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
RESEARCH = json.loads((ROOT / "research.json").read_text(encoding="utf-8"))

TIERS = [
    ("medical", "01", "Primary Medical Technology", "Flagship medical AI, active-recall medical education, and clinical UX systems."),
    ("research", "02", "Research & Applied AI", "Ongoing experimental tracks, learning systems architecture, and custom GPU model training."),
    ("engineering", "03", "Additional Engineering", "Full-stack platforms, serverless AI pipelines, and interactive 3D browser software."),
    ("ventures", "04", "Previous Ventures & Professional Experience", "Prior blockchain product founding, partnerships, and multi-project community operations."),
]

FILTER_GROUPS = [
    ("all", f"All ({len(PROJECTS)})"),
    ("medical", "Primary Medical Tech (3)"),
    ("research", "Research & Applied AI (3)"),
    ("engineering", "Additional Engineering (5)"),
    ("ventures", "Previous Ventures (3)"),
    ("live", f"Live & Playable ({sum(1 for p in PROJECTS if p.get('live'))})"),
]

CAPABILITIES = [
    (
        "01",
        "Medical AI & Clinical Systems",
        "Applying medical training (MBBS) to source-grounded medical education software, deterministic citation and hallucination checks, and explicit validation taxonomy design.",
        "MedForge AI (v0.1.0-alpha.1) · Source Provenance · Offline Software Evaluation · MedFlash",
    ),
    (
        "02",
        "AI Architecture, Evaluation & Data QA",
        "Designing provider-independent AI orchestration, reproducible offline evaluation suites, independent custom GPU LoRA training (Runpod), and multi-modal ML data annotation (Appen).",
        "Anthropic / OpenAI / Gemini Adapters · Offline Benchmarks · Runpod LoRA · Appen Data QA",
    ),
    (
        "03",
        "Full-Stack & Human-Computer Interaction",
        "Implementing modular TypeScript monorepos, React/Vite interfaces, Hono and Firebase APIs, strict browser/server security isolation, and accessible workflows.",
        "TypeScript Monorepos · React 19 / Vite 8 · Hono · Firebase & Vitest · Accessible HCI",
    ),
    (
        "04",
        "Adaptive Learning & Assessment Systems",
        "Modeling explainable Beta-Bernoulli mastery with epistemic uncertainty, prerequisite DAG routing, bounded SM-2 spaced repetition, and server-isolated MCQ/SEQ/OSCE blueprints.",
        "Beta-Bernoulli Mastery · DAG Prerequisites · SM-2 Spacing · Answer-Key Isolation",
    ),
    (
        "05",
        "Interactive 3D & Generative Media",
        "Directing and shipping browser-native 3D multiplayer web games and shot-consistent generative video pipelines across Kling AI, Seedance, and Cloudflare Workers.",
        "3D WebGL · Cloudflare Workers · Kling AI · Seedance · Kasala · Wayo",
    ),
    (
        "06",
        "Technical Writing & Ecosystem Operations",
        "Six years of long-form analytical research and scriptwriting alongside multilingual partnerships and high-traffic community operations across English, Russian (B1), and French (A2).",
        "Technical Documentation · 6 Yrs Scriptwriting · Partnerships · Trust & Safety",
    ),
]

EXPERIENCE = [
    (
        "2026 — Present",
        "Creator & Maintainer — MedForge AI",
        "Open Source (Apache 2.0 · v0.1.0-alpha.1)",
        "Architected a 13-workspace, offline-first, provider-independent medical education framework with 173 automated tests and reproducible offline evaluation.",
        "Architected and released MedForge AI v0.1.0-alpha.1 (Apache 2.0): a 13-workspace TypeScript monorepo separating source-grounded knowledge processing, answer-key isolated assessments, explainable Beta-Bernoulli adaptive learning, server-only Anthropic/OpenAI/Gemini adapters, and reproducible offline evaluation (173 tests passing, 0 billable calls by default; not clinically validated, 0/64 independent educator reviews).",
    ),
    (
        "2026 — Present",
        "Independent AI Systems & Software Builder",
        "Independent Projects (MedFlash, Project Mucci, Hodos, Browser Games)",
        "Built and deployed MedFlash, Project Mucci (Firebase RBAC + Vitest), Hodos (Anthropic API), and three playable 3D browser games.",
        "Built and shipped medical education tools, full-stack web platforms, and mobile-first 3D browser games including MedFlash (Netlify), Project Mucci (Firebase + Vitest), Hodos (Anthropic API + Netlify Functions), Kasala (Cloudflare Workers), Wayo, and Naija Undead.",
    ),
    (
        "2026 — Present",
        "Independent Generative AI & LoRA Training Projects",
        "Independent (Runpod GPU, Kling AI, Seedance, Gemini, ChatGPT)",
        "Trained custom character-consistency LoRA checkpoints (azarun_god_v1) on Runpod GPUs and produced the Azarun trailer using Kling AI and Seedance.",
        "Independent applied media project (Azarun): trained custom character-consistency LoRA checkpoints (azarun_god_v1) using Runpod GPU infrastructure, evaluated checkpoint outputs qualitatively, and produced multi-shot trailer sequences using Kling AI, Seedance, Gemini, and ChatGPT.",
    ),
    (
        "2019 — 2021",
        "AI Data Annotator (Remote Contractor)",
        "Appen",
        "Annotated and evaluated multi-modal text, image, and audio ML datasets under detailed, evolving quality guidelines.",
        "Annotated and labeled text, image, and audio datasets for machine-learning pipelines as a remote contractor—executing categorization, relevance rating, and content evaluation under evolving quality benchmarks (general ML data annotation, distinct from formal clinical LLM evaluation).",
    ),
    (
        "2018 — 2024",
        "Research & Script Writer",
        "Savvy Economist",
        "Six years researching and writing clear, accurate long-form economics and finance scripts for a public educational channel.",
        "Six years researching, structuring, and writing long-form finance and economics scripts for a public educational YouTube channel—translating complex technical and financial concepts into clear, accurate narratives.",
    ),
    (
        "2024 — Present",
        "Founder & Partnerships Lead",
        "Irysnameservice · HERMES ALPHA ZONE · Gem Jungle",
        "Founded Irysnameservice on Irys and led Web3 partnerships across 75K+ combined community reach (CV).",
        "Founded Irysnameservice (documented in CV as reaching #1 dApp in the Irys ecosystem) with EVM/Solana wallets, mutable-reference transfers, and interactive flashcards; operated HERMES ALPHA ZONE and Gem Jungle (CV documents 50+ paid crypto campaigns and 75K+ combined reach).",
    ),
    (
        "2021 — 2026",
        "Community, Advisory & Technical Comms",
        "DTCSI Academy · Cointracts · Beraskool · Webacy · DeGods · Pudgy Penguins",
        "Technical communications, partner account sales, advisory, and high-traffic community trust & safety operations.",
        "Content Writer & Community Comms at DTCSI Academy (2021–2026); Ambassador & Account Sales at Cointracts (2025–2026); Product Marketer & Growth at Beraskool (2025–2026); Project & Content Advisor at Webacy (2024–2025); Project Manager at Anavrin DAO (2022–2023); Community Manager for DeGods, Pudgy Penguins, Beraskool, and Primates (2021–2025).",
    ),
]


def e(val) -> str:
    return escape(str(val), quote=True)


def header(active: str, prefix: str = "", light_top: bool = False) -> str:
    nav_items = [
        (f"{prefix}index.html", "Home", "home", False),
        (f"{prefix}work.html", "Projects", "work", False),
        (f"{prefix}research.html", "Research Lab", "research", False),
        (f"{prefix}about.html", "About", "about", False),
        (f"{prefix}contact.html", "Contact", "contact", False),
        (f"{prefix}assets/Henry_Okechi_CV.pdf", "CV", "cv", True),
    ]
    links_html = "".join(
        f'<a href="{href}"'
        + (' aria-current="page"' if active == key else "")
        + (" download" if is_dl else "")
        + f">{label}</a>"
        for href, label, key, is_dl in nav_items
    )
    drawer_links = "".join(
        f'<a href="{href}"' + (" download" if is_dl else "") + f">{label}</a>"
        for href, label, _key, is_dl in nav_items
    )
    cls = "site-header is-light-top" if light_top else "site-header"
    return f"""
<div class="scroll-progress" data-scroll-progress aria-hidden="true"></div>
<a class="skip-link" href="#main">Skip to content</a>
<header class="{cls}" data-site-header data-scrolled="false">
  <div class="container nav-inner">
    <a class="brand-wordmark" href="{prefix}index.html" aria-label="Henry Okechi home">
      <span class="brand-monogram" aria-hidden="true">HO</span>
      <span>HENRY OKECHI</span>
    </a>
    <div class="nav-right">
      <nav class="nav-links" aria-label="Primary navigation">
        {links_html}
      </nav>
      <button type="button" class="theme-btn" data-theme-toggle aria-label="Toggle reading theme" aria-pressed="false">◐</button>
      <button type="button" class="nav-toggle" data-menu-toggle aria-expanded="false" aria-controls="mobile-drawer">Menu</button>
    </div>
  </div>
</header>
<div class="mobile-drawer" id="mobile-drawer" data-mobile-drawer>
  <nav aria-label="Mobile navigation">
    {drawer_links}
  </nav>
  <div class="mobile-drawer-foot">
    <span>enryvanie@gmail.com</span>
    <span>github.com/hermes-nietzesch · t.me/enryvanie</span>
  </div>
</div>
"""


def closing_contact_band(prefix: str = "", include_cta_block: bool = True) -> str:
    cta_html = ""
    if include_cta_block:
        cta_html = f"""
    <div class="closing-spread reveal">
      <div>
        <div class="eyebrow">07 · Collaboration &amp; Contact</div>
        <h2 class="closing-headline">Let's build reliable <em>medical &amp; AI systems.</em></h2>
        <p class="closing-copy">Open to medical AI evaluation and training roles, open-source clinical education research collaborations, and thoughtful engineering teams working at the intersection of medicine, AI, and human-computer interaction.</p>
        <div class="oversized-email-wrap">
          <a class="oversized-email" href="mailto:enryvanie@gmail.com">enryvanie@gmail.com</a>
          <button type="button" class="btn-primary" data-copy-email>Copy Email Address</button>
        </div>
      </div>

      <div class="closing-directory">
        <dl class="closing-meta-grid">
          <div>
            <dt>Availability</dt>
            <dd>Remote Worldwide · UTC+1</dd>
          </div>
          <div>
            <dt>Languages</dt>
            <dd>English · Russian (B1) · French (A2)</dd>
          </div>
        </dl>
        <nav class="closing-dir-list" aria-label="Direct contact channels">
          <a class="closing-dir-row" href="https://github.com/hermes-nietzesch" target="_blank" rel="noopener noreferrer">
            <span>GitHub (hermes-nietzesch)</span>
            <span>Repositories ↗</span>
          </a>
          <a class="closing-dir-row" href="https://www.linkedin.com/in/henry-okechi-b20283422" target="_blank" rel="noopener noreferrer">
            <span>LinkedIn</span>
            <span>Profile ↗</span>
          </a>
          <a class="closing-dir-row" href="https://t.me/enryvanie" target="_blank" rel="noopener noreferrer">
            <span>Telegram (@enryvanie)</span>
            <span>Direct Message ↗</span>
          </a>
          <a class="closing-dir-row" href="https://x.com/Vanieofweb3" target="_blank" rel="noopener noreferrer">
            <span>X (@Vanieofweb3)</span>
            <span>Updates ↗</span>
          </a>
          <a class="closing-dir-row" href="{prefix}assets/Henry_Okechi_CV.pdf" download>
            <span>Curriculum Vitae (PDF)</span>
            <span>Download ↓</span>
          </a>
          <a class="closing-dir-row" href="{prefix}contact.html">
            <span>Compose a Structured Brief</span>
            <span>Contact Page →</span>
          </a>
        </nav>
      </div>
    </div>
"""
    return f"""
<footer class="band-obsidian closing-frame" id="contact">
  <div class="container">
    {cta_html}
    <div class="site-footer-bar">
      <span>© <span data-year>2026</span> Henry Okechi — Physician &amp; AI Systems Builder</span>
      <span>Nigeria · Remote Worldwide (UTC+1)</span>
    </div>
  </div>
</footer>
<script src="{prefix}site.js" defer></script>
"""


SITE_URL = "https://henryokechi.netlify.app"


def page_shell(active: str, title: str, description: str, body: str, prefix: str = "", light_top: bool = False, include_closing_cta: bool = True, canonical_path: str = "") -> str:
    full_title = title if "Henry Okechi" in title else f"{title} — Henry Okechi"
    canon_url = f"{SITE_URL}/{canonical_path.lstrip('/')}" if canonical_path else f"{SITE_URL}/"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="theme-color" content="#10131A">
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{e(canon_url)}">
  <meta property="og:url" content="{e(canon_url)}">
  <meta property="og:title" content="{e(full_title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:type" content="website">
  <title>{e(full_title)}</title>
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{prefix}style.css">
</head>
<body>
  {header(active, prefix, light_top=light_top)}
  <main id="main">
    {body}
  </main>
  {closing_contact_band(prefix, include_cta_block=include_closing_cta)}
</body>
</html>
"""


def render_media_inner(p: dict, prefix: str = "") -> str:
    if p.get("image_style") == "typographic-plate" or not p.get("image"):
        return f"""
    <div class="typographic-plate">
      <span class="typographic-plate-code">{e(p.get('plate_code', p['index']))}</span>
      <span class="typographic-plate-title">{e(p['name'])}</span>
      <span class="typographic-plate-sub">{e(p.get('plate_caption', p['stage']))}</span>
    </div>
"""
    frame_cls = "work-media-frame"
    if p.get("image_style") == "framed-ui":
        frame_cls += " is-ui"
    elif p.get("image_style") == "framed-portrait":
        frame_cls += " is-portrait"
    elif p.get("image_style") == "app-contain":
        frame_cls += " is-app-contain"
    img_src = f"{prefix}{e(p['image'])}"
    return f"""
    <div class="{frame_cls}">
      <img src="{img_src}" alt="{e(p['name'])} — {e(p['short'])}" loading="lazy">
    </div>
"""


def render_work_item(p: dict, prefix: str = "", allow_dark_plate: bool = True, idx_pos: int = 0, display_index: str = None, show_limitations: bool = False) -> str:
    case_href = f"{prefix}projects/{e(p['slug'])}.html"
    shown_idx = display_index or p["index"]

    is_dark = allow_dark_plate and p.get("feature_layout") == "obsidian-full"
    is_reversed = (not is_dark) and (p.get("feature_layout") == "ivory-right" or (idx_pos % 2 == 1 and p.get("feature_layout") != "ivory-left"))
    wrapper_cls = "work-feature-dark reveal" if is_dark else ("work-row is-reversed reveal" if is_reversed else "work-row reveal")

    primary_action = ""
    if p.get("video_reel"):
        lbl = "Watch Trailer Reel" if len(p["video_reel"]) > 1 else "Watch Product Demo"
        primary_action = f'<a class="btn-link" href="{case_href}#media-player">{lbl} <span class="arrow">→</span></a>'
    elif p.get("links"):
        first = p["links"][0]
        href = first["url"]
        if href.startswith("../"):
            href = f"{prefix}{href[3:]}"
        is_ext = href.startswith("http")
        attrs = ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
        arrow = "↗" if is_ext else "→"
        primary_action = f'<a class="btn-link" href="{e(href)}"{attrs}>{e(first["label"])} <span class="arrow">{arrow}</span></a>'

    stack_text = " · ".join(p["stack"][:4])
    notice_html = ""
    if show_limitations and p.get("limitations_notice"):
        notice_html = f"""
    <div class="notice-box" style="margin:0 0 20px;padding:13px 15px">
      <span class="notice-box-title">Validation Scope &amp; Limitations</span>
      <p>{e(p['limitations_notice'])}</p>
    </div>
"""

    return f"""
<article class="{wrapper_cls}" data-work-item data-tier="{e(p['tier'])}" data-category="{e(p['category'])}" data-live="{str(bool(p.get('live'))).lower()}">
  <a href="{case_href}" class="work-media" aria-label="View {e(p['name'])} case study">
    {render_media_inner(p, prefix)}
    <div class="work-media-bar">
      <span>{e(p['media_label'])}</span>
      <span class="status-txt">{e(p['stage'])}</span>
    </div>
  </a>
  <div class="work-info">
    <div class="work-index">
      <strong>{e(shown_idx)}</strong>
      <span>— {e(p['category_label'])}</span>
    </div>
    <h3 class="work-title"><a href="{case_href}">{e(p['name'])}</a></h3>
    <p class="work-tagline">{e(p['tagline'])}</p>
    {notice_html}
    <dl class="work-meta-list">
      <div>
        <dt>Role</dt>
        <dd>{e(p['role'])}</dd>
      </div>
      <div>
        <dt>Stack &amp; Craft</dt>
        <dd>{e(stack_text)}</dd>
      </div>
    </dl>
    <div class="work-links">
      <a class="btn-primary" href="{case_href}">Read Case Study →</a>
      {primary_action}
    </div>
  </div>
</article>
"""


def render_capabilities_tiered() -> str:
    primary = CAPABILITIES[:3]
    secondary = CAPABILITIES[3:]
    return f"""
    <div class="cap-tier-label reveal">
      <span>Primary Focus — Medical AI, Evaluation &amp; Systems Engineering</span>
      <span>01 — 03</span>
    </div>
    <div class="cap-grid is-primary">
      {''.join(f'''
      <article class="cap-item is-primary reveal">
        <span class="cap-num">{e(num)}</span>
        <h3>{e(title)}</h3>
        <p>{e(desc)}</p>
        <div class="cap-detail">{e(detail)}</div>
      </article>
      ''' for num, title, desc, detail in primary)}
    </div>

    <div class="cap-tier-label is-secondary reveal">
      <span>Extended Practice — Adaptive Learning, 3D Media &amp; Communications</span>
      <span>04 — 06</span>
    </div>
    <div class="cap-grid">
      {''.join(f'''
      <article class="cap-item is-secondary reveal">
        <span class="cap-num">{e(num)}</span>
        <h3>{e(title)}</h3>
        <p>{e(desc)}</p>
        <div class="cap-detail">{e(detail)}</div>
      </article>
      ''' for num, title, desc, detail in secondary)}
    </div>
"""


# =========================================================
# 1. HOMEPAGE (7 FOCUSED SECTIONS — PHYSICIAN & AI SYSTEMS BUILDER)
# =========================================================
medical_projects = [p for p in PROJECTS if p["tier"] == "medical"]
engineering_projects = [p for p in PROJECTS if p["tier"] == "engineering"]
venture_projects = [p for p in PROJECTS if p["tier"] == "ventures"]

home_body = f"""
<!-- 01. PROFESSIONAL IDENTITY & INTRODUCTION (OBSIDIAN) -->
<section class="band-obsidian hero">
  <div class="container">
    <div class="hero-top-meta hero-stagger-1">
      <span class="eyebrow">01 · Physician &amp; AI Systems Builder / Nigeria</span>
      <span class="availability-note"><span class="status-dot" aria-hidden="true"></span>Available for Remote AI &amp; Research Roles · UTC+1</span>
    </div>

    <div class="hero-main">
      <div>
        <h1 class="hero-headline hero-stagger-2">Physician &amp; AI <em>Systems Builder.</em></h1>
        <p class="hero-sub hero-stagger-3">
          I'm Henry Okechi, a physician building AI systems for medical education, reliable machine intelligence and human-computer interaction.
        </p>
        <p class="hero-sub hero-stagger-3">
          My work explores how intelligent systems can understand, teach and augment human knowledge.
        </p>
        <div class="hero-actions hero-stagger-4">
          <a class="btn-primary" href="#medical-systems">Explore Medical AI Systems →</a>
          <a class="btn-link" href="research.html">Research Lab <span class="arrow">→</span></a>
          <a class="btn-link" href="assets/Henry_Okechi_CV.pdf" download>Curriculum Vitae <span class="arrow">↓</span></a>
        </div>
      </div>

      <div class="hero-portrait-col hero-stagger-3">
        <figure class="editorial-portrait" style="margin:0">
          <div class="editorial-portrait-frame">
            <img src="assets/images/henry-headshot.jpg" alt="Portrait of Dr. Henry Okechi">
          </div>
          <figcaption>
            <span class="portrait-name">Dr. Henry Okechi</span>
            <span class="portrait-role">MBBS · AI Systems</span>
          </figcaption>
        </figure>
      </div>
    </div>

    <div class="hero-bottom hero-stagger-4">
      <div class="hero-stat">
        <small>Clinical Foundation</small>
        <span>Medical Doctor (MBBS)</span>
      </div>
      <div class="hero-stat">
        <small>Flagship Framework</small>
        <span>MedForge AI v0.1.0-alpha.1 (13 Workspaces)</span>
      </div>
      <div class="hero-stat">
        <small>AI Systems &amp; Eval</small>
        <span>Offline Evaluation · Runpod LoRA · Appen QA</span>
      </div>
      <div class="hero-stat">
        <small>Languages</small>
        <span>English (Native) · Russian (B1) · French (A2)</span>
      </div>
    </div>
  </div>
</section>

<!-- 02. FEATURED MEDICAL AI & HEALTHCARE SYSTEMS (WARM IVORY + OBSIDIAN PLATE) -->
<section class="band-soft section" id="medical-systems">
  <div class="container">
    <div class="section-header reveal">
      <div>
        <div class="eyebrow"><span class="eyebrow-num">02</span> Featured Medical AI &amp; Healthcare Systems</div>
        <h2 class="section-title">Grounded systems for <em>medical learning &amp; care.</em></h2>
      </div>
      <p class="section-intro">Prioritizing verifiable source provenance, transparent validation boundaries, and usable clinical interfaces—explicitly separating software verification from clinical validation.</p>
    </div>

    <div class="editorial-works">
      {''.join(render_work_item(p, allow_dark_plate=True, idx_pos=i, display_index=f'{i+1:02d}', show_limitations=(p['slug'] == 'medforge')) for i, p in enumerate(medical_projects))}
    </div>
  </div>
</section>

<!-- 03. RESEARCH LAB (OBSIDIAN) -->
<section class="band-obsidian section" id="research-lab">
  <div class="container">
    <div class="section-header reveal">
      <div>
        <div class="eyebrow"><span class="eyebrow-num">03</span> Research Lab</div>
        <h2 class="section-title">Structured inquiry, <em>honest boundaries.</em></h2>
      </div>
      <div>
        <p class="section-intro">Documenting research questions, hypotheses, architectures, verifiable offline results, and explicit limitations across medical AI evaluation, motion modeling, and learning systems.</p>
        <div style="margin-top:16px">
          <a class="btn-link" href="research.html">Open full Research Lab dossier <span class="arrow">→</span></a>
        </div>
      </div>
    </div>

    <div class="research-grid">
      {''.join(f'''
      <article class="research-card reveal">
        <div class="research-card-meta">
          <span class="r-idx">{e(r['index'])} · {e(r['domain'])}</span>
          <span class="r-status">{e(r['status_label'])}</span>
        </div>
        <h3><a href="research.html#{e(r['slug'])}">{e(r['title'])}</a></h3>
        <p>{e(r['summary'])}</p>
        <div class="research-card-limit">Scope note: {e(r['limitations'][:175])}{'...' if len(r['limitations']) > 175 else ''}</div>
      </article>
      ''' for r in RESEARCH)}
    </div>
  </div>
</section>

<!-- 04. TECHNICAL CAPABILITIES (OBSIDIAN-ACCENTED LIGHT/DARK ALTERNATION: WARM IVORY -> OBSIDIAN? LET'S USE OBSIDIAN CAPABILITY MATRIX ON CHARCOAL/OBSIDIAN OR KEEP IVORY/OBSIDIAN RHYTHM!) -->
<section class="band-ivory section" id="capabilities">
  <div class="container">
    <div class="section-header reveal">
      <div>
        <div class="eyebrow"><span class="eyebrow-num">04</span> Technical Capabilities</div>
        <h2 class="section-title">Clinical judgment backed by <em>systems engineering.</em></h2>
      </div>
      <p class="section-intro">Anchored in medical AI, reproducible evaluation, and full-stack HCI—extended across adaptive learning, interactive 3D software, and technical communications.</p>
    </div>

    <div class="band-obsidian" style="padding:clamp(28px,4vw,48px);border-radius:var(--radius)">
      {render_capabilities_tiered()}
    </div>
  </div>
</section>

<!-- 05. CLINICAL FOUNDATION & PROFESSIONAL EXPERIENCE (SOFT WHITE) -->
<section class="band-soft section" id="experience">
  <div class="container">
    <div class="section-header reveal">
      <div>
        <div class="eyebrow"><span class="eyebrow-num">05</span> Clinical Foundation &amp; Professional Experience</div>
        <h2 class="section-title">Medicine first, applied through <em>AI &amp; engineering.</em></h2>
      </div>
      <div>
        <p class="section-intro">MBBS clinical training combined with open-source medical AI architecture, GPU model training, data evaluation, and six years of analytical research writing.</p>
        <div style="margin-top:16px">
          <a class="btn-link" href="about.html#full-timeline">View complete experience archive <span class="arrow">→</span></a>
        </div>
      </div>
    </div>

    <div class="timeline">
      <div class="timeline-row reveal">
        <span class="timeline-date">MBBS</span>
        <div class="timeline-role">
          <h3>Bachelor of Medicine, Bachelor of Surgery</h3>
          <span>Ebonyi State University College of Health Sciences</span>
        </div>
        <p class="timeline-desc">Medical Doctor (MBBS) providing the clinical foundation for medical education systems, healthcare UX, and reproducible evaluation design. Technical certifications: IBM Watson AI, Google IT Support, IT Security.</p>
      </div>
      {''.join(f'''
      <div class="timeline-row reveal">
        <span class="timeline-date">{e(dates)}</span>
        <div class="timeline-role">
          <h3>{e(role)}</h3>
          <span>{e(org)}</span>
        </div>
        <p class="timeline-desc">{e(short_desc)}</p>
      </div>
      ''' for dates, role, org, short_desc, _full in EXPERIENCE[:5])}
    </div>
  </div>
</section>

<!-- 06. SELECTED WORK BEYOND MEDICINE (WARM IVORY) -->
<section class="band-ivory section" id="beyond-medicine">
  <div class="container">
    <div class="section-header reveal">
      <div>
        <div class="eyebrow"><span class="eyebrow-num">06</span> Selected Work Beyond Medicine</div>
        <h2 class="section-title">Engineering systems &amp; <em>previous ventures.</em></h2>
      </div>
      <div>
        <p class="section-intro">Full-stack software, serverless AI applications, 3D browser games, and earlier Web3 product and community leadership—preserved transparently outside the primary medical track.</p>
        <div style="margin-top:16px">
          <a class="btn-link" href="work.html">Browse full 14-project catalogue <span class="arrow">→</span></a>
        </div>
      </div>
    </div>

    <div class="beyond-columns">
      <div class="reveal">
        <div class="beyond-group-title">Additional Engineering</div>
        {''.join(f'''
        <a class="beyond-row" href="projects/{e(p['slug'])}.html">
          <div>
            <strong>{e(p['name'])}</strong>
            <span>{e(p['short'])}</span>
          </div>
          <span class="beyond-stage">{e(p['stage'])} →</span>
        </a>
        ''' for p in engineering_projects)}
      </div>

      <div class="reveal">
        <div class="beyond-group-title">Previous Ventures &amp; Professional Experience</div>
        {''.join(f'''
        <a class="beyond-row" href="projects/{e(p['slug'])}.html">
          <div>
            <strong>{e(p['name'])}</strong>
            <span>{e(p['short'])}</span>
          </div>
          <span class="beyond-stage">{e(p['stage'])} →</span>
        </a>
        ''' for p in venture_projects)}
      </div>
    </div>
  </div>
</section>
"""

(ROOT / "index.html").write_text(
    page_shell(
        "home",
        "Henry Okechi — Physician & AI Systems Builder",
        "Portfolio of Dr. Henry Okechi, Medical Doctor (MBBS) and Physician & AI Systems Builder creating source-grounded medical education AI frameworks, offline evaluation architectures, and interactive software.",
        home_body,
        light_top=False,
        canonical_path="",
    ),
    encoding="utf-8",
)


# =========================================================
# 2. PROJECTS PAGE (work.html — EXACT 4-TIER HIERARCHY)
# =========================================================
filter_btns_html = "".join(
    f'<button type="button" class="filter-btn{" is-active" if i == 0 else ""}" data-filter="{e(code)}" aria-pressed="{str(i == 0).lower()}">{e(label)}</button>'
    for i, (code, label) in enumerate(FILTER_GROUPS)
)

tier_blocks = []
for tier_code, tier_num, tier_title, tier_desc in TIERS:
    tier_items = [p for p in PROJECTS if p["tier"] == tier_code]
    tier_blocks.append(f"""
    <section class="tier-section" data-tier-section="{e(tier_code)}" id="tier-{e(tier_code)}">
      <div class="tier-header">
        <div>
          <div class="eyebrow"><span class="eyebrow-num">{e(tier_num)}</span> Tier</div>
          <h2>{e(tier_title)}</h2>
        </div>
        <span class="mono-meta">{e(tier_desc)}</span>
      </div>
      <div class="editorial-works">
        {''.join(render_work_item(p, allow_dark_plate=True, idx_pos=i, show_limitations=(p['slug'] == 'medforge')) for i, p in enumerate(tier_items))}
      </div>
    </section>
""")

work_body = f"""
<section class="band-obsidian page-header">
  <div class="container">
    <div class="eyebrow">Projects — {len(PROJECTS)} Entries</div>
    <h1>Medical AI, research &amp; <em>applied engineering.</em></h1>
    <p>Organized into four explicit tiers separating primary medical technology and ongoing research from additional engineering and earlier Web3 ventures.</p>
  </div>
</section>

<section class="band-ivory section-compact">
  <div class="container">
    <div class="filter-bar">
      <div class="filter-group" role="group" aria-label="Filter projects by tier">
        {filter_btns_html}
      </div>
      <span class="mono-meta" aria-live="polite" data-result-count>{len(PROJECTS)} projects</span>
    </div>

    {''.join(tier_blocks)}
  </div>
</section>
"""

(ROOT / "work.html").write_text(
    page_shell(
        "work",
        "Projects",
        "Categorized catalogue of medical AI systems, research tracks, applied engineering, and previous ventures by Henry Okechi.",
        work_body,
        light_top=False,
        canonical_path="work.html",
    ),
    encoding="utf-8",
)


# =========================================================
# 3. DEDICATED RESEARCH LAB PAGE (research.html)
# =========================================================
research_entries_html = []
for r in RESEARCH:
    artifacts_html = "".join(
        f'<a class="btn-link" href="{e(a["url"])}"'
        + (' target="_blank" rel="noopener noreferrer"' if a["url"].startswith("http") else "")
        + f'>{e(a["label"])} <span class="arrow">{"↗" if a["url"].startswith("http") else "→"}</span></a>'
        for a in r.get("supporting_artifacts", [])
    )
    research_entries_html.append(f"""
    <article class="research-entry reveal" id="{e(r['slug'])}">
      <div class="research-entry-head">
        <span class="eyebrow"><span class="eyebrow-num">{e(r['index'])}</span> {e(r['domain'])}</span>
        <span class="mono-meta">{e(r['status_label'])} · {e(r['year'])}</span>
      </div>
      <h2 class="research-entry-title">{e(r['title'])}</h2>
      <p class="research-entry-summary">{e(r['summary'])}</p>

      <dl class="research-dl">
        <div class="research-dl-item">
          <dt>Research Question</dt>
          <dd>{e(r['research_question'])}</dd>
        </div>
        <div class="research-dl-item">
          <dt>Hypothesis</dt>
          <dd>{e(r['hypothesis'])}</dd>
        </div>
        <div class="research-dl-item">
          <dt>Methodology</dt>
          <dd>{e(r['methodology'])}</dd>
        </div>
        <div class="research-dl-item">
          <dt>Technical Architecture</dt>
          <dd>{e(r['technical_architecture'])}</dd>
        </div>
        <div class="research-dl-item">
          <dt>Experimental Results</dt>
          <dd>{e(r['experimental_results'])}</dd>
        </div>
        <div class="research-dl-item">
          <dt>Current Status</dt>
          <dd>{e(r['current_status'])}</dd>
        </div>
        <div class="research-dl-item is-full">
          <dt>Limitations &amp; Explicit Non-Claims</dt>
          <dd>{e(r['limitations'])}</dd>
        </div>
        <div class="research-dl-item is-full">
          <dt>Future Directions</dt>
          <dd>{e(r['future_directions'])}</dd>
        </div>
      </dl>

      <div class="research-artifacts">
        <span class="mono-meta">Supporting Artifacts:</span>
        {artifacts_html}
      </div>
    </article>
""")

research_body = f"""
<section class="band-obsidian page-header">
  <div class="container">
    <div class="eyebrow">Research Lab — Structured Documentation</div>
    <h1>Evidence, methodology &amp; <em>explicit limits.</em></h1>
    <p>Active and completed technical investigations across source-grounded medical education AI, offline evaluation, vision-to-motion exploration, learning systems, and custom model training.</p>
  </div>
</section>

<section class="band-ivory section-compact">
  <div class="container">
    <div class="notice-box" style="margin-top:0">
      <span class="notice-box-title">Scientific Integrity &amp; Scope Policy</span>
      <p>Every Research Lab entry distinguishes software verification from empirical efficacy and clinical validation. Unpublished projects (such as Vision-to-Motion Engine) and evolving learning systems (such as AXIOM Academy) explicitly omit unverified benchmarks, public links, or efficacy claims until reproducible evidence exists.</p>
    </div>

    {''.join(research_entries_html)}
  </div>
</section>
"""

(ROOT / "research.html").write_text(
    page_shell(
        "research",
        "Research Lab",
        "Structured research notes, methodologies, technical architectures, verified offline results, and explicit limitations by Henry Okechi.",
        research_body,
        light_top=False,
        canonical_path="research.html",
    ),
    encoding="utf-8",
)


# =========================================================
# 4. ABOUT PAGE (PHYSICIAN & AI SYSTEMS BUILDER + FULL ARCHIVE)
# =========================================================
about_body = f"""
<section class="band-obsidian page-header">
  <div class="container">
    <div class="eyebrow">About Henry Okechi</div>
    <h1>Medicine as foundation. AI as discipline. <em>Engineering as craft.</em></h1>
    <p>Physician &amp; AI Systems Builder focused on reliable medical education software, offline evaluation, human-computer interaction, and applied intelligent systems.</p>
  </div>
</section>

<section class="band-ivory section">
  <div class="container about-grid">
    <aside class="about-sidebar">
      <div class="about-portrait">
        <img src="assets/images/henry-headshot.jpg" alt="Portrait of Dr. Henry Okechi">
      </div>
      <dl class="about-facts">
        <div><dt>Name</dt><dd>Dr. Henry Okechi</dd></div>
        <div><dt>Identity</dt><dd>Physician &amp; AI Builder</dd></div>
        <div><dt>Qualification</dt><dd>Medical Doctor (MBBS)</dd></div>
        <div><dt>Location</dt><dd>Nigeria (Remote · UTC+1)</dd></div>
        <div><dt>Languages</dt><dd>EN · RU (B1) · FR (A2)</dd></div>
        <div><dt>Direct</dt><dd><a href="mailto:enryvanie@gmail.com">enryvanie@gmail.com</a></dd></div>
        <div><dt>GitHub</dt><dd><a href="https://github.com/hermes-nietzesch" target="_blank" rel="noopener noreferrer">hermes-nietzesch ↗</a></dd></div>
      </dl>
      <div style="display:grid;gap:12px">
        <a class="btn-primary" href="assets/Henry_Okechi_CV.pdf" download>Download Full CV (PDF) ↓</a>
        <a class="btn-link" href="research.html">Explore Research Lab <span class="arrow">→</span></a>
      </div>
    </aside>

    <div class="intro-prose">
      <div class="eyebrow">Background</div>
      <h2 class="section-title" style="margin-bottom:28px">Clinical rigor applied to <em>AI software architecture.</em></h2>
      <p>I am a Medical Doctor (MBBS), graduate of Ebonyi State University College of Health Sciences. Medical training shapes how I approach artificial intelligence: accuracy cannot be hand-waved, provenance must be inspectable, and software verification must never be conflated with clinical validation.</p>
      <p>That principle anchors my flagship open-source project, <strong>MedForge AI (v0.1.0-alpha.1)</strong>—a 13-workspace, offline-first, provider-independent medical education framework emphasizing source grounding, answer-key isolation, explainable Beta-Bernoulli mastery estimation, and reproducible evaluation.</p>
      <p>Alongside medical technology, my background includes custom GPU model training on Runpod, AI data annotation and evaluation at Appen, six years of economics and finance scriptwriting for Savvy Economist, full-stack web and 3D game development, and earlier Web3 product founding and community leadership. Across every domain, the objective remains consistent: clear reasoning, honest limitations, and working software.</p>

      <div class="eyebrow" style="margin-top:64px">Education &amp; Certifications</div>
      <div class="timeline" style="margin-top:20px">
        <div class="timeline-row">
          <span class="timeline-date">MBBS</span>
          <div class="timeline-role">
            <h3>Bachelor of Medicine, Bachelor of Surgery</h3>
            <span>Ebonyi State University College of Health Sciences</span>
          </div>
          <p class="timeline-desc">Medical Doctor (MBBS).</p>
        </div>
        <div class="timeline-row">
          <span class="timeline-date">2020</span>
          <div class="timeline-role">
            <h3>AI, IT Support &amp; Security</h3>
            <span>IBM &amp; Google</span>
          </div>
          <p class="timeline-desc">Getting Started with AI using IBM Watson · Google IT Support Specialization · IT Security: Defense against the digital dark arts.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band-obsidian section-compact">
  <div class="container">
    <div class="section-header">
      <div>
        <div class="eyebrow">Capabilities</div>
        <h2 class="section-title">Technical &amp; clinical <em>capabilities.</em></h2>
      </div>
    </div>
    {render_capabilities_tiered()}
  </div>
</section>

<section class="band-soft section-compact" id="full-timeline">
  <div class="container">
    <div class="section-header">
      <div>
        <div class="eyebrow">Timeline</div>
        <h2 class="section-title">Complete experience <em>archive.</em></h2>
      </div>
    </div>
    <div class="timeline">
      {''.join(f'''
      <div class="timeline-row">
        <span class="timeline-date">{e(dates)}</span>
        <div class="timeline-role">
          <h3>{e(role)}</h3>
          <span>{e(org)}</span>
        </div>
        <p class="timeline-desc">{e(full_desc)}</p>
      </div>
      ''' for dates, role, org, _short, full_desc in EXPERIENCE)}
    </div>
  </div>
</section>
"""

(ROOT / "about.html").write_text(
    page_shell(
        "about",
        "About",
        "Clinical foundation as a Medical Doctor (MBBS), MedForge AI architecture, independent AI projects, and professional experience of Dr. Henry Okechi.",
        about_body,
        light_top=False,
        canonical_path="about.html",
    ),
    encoding="utf-8",
)


# =========================================================
# 5. CONTACT PAGE
# =========================================================
contact_body = f"""
<section class="band-obsidian page-header">
  <div class="container">
    <div class="eyebrow">Contact</div>
    <h1>Collaboration &amp; <em>inquiries.</em></h1>
    <p>Open to medical AI evaluation and systems roles, open-source clinical education collaborations, independent educator reviews for MedForge AI, and engineering work.</p>
  </div>
</section>

<section class="band-ivory section">
  <div class="container contact-layout">
    <div>
      <div class="eyebrow">Direct Channels</div>
      <h2 class="section-title" style="font-size:clamp(34px,4vw,52px)">Reach me <em>directly.</em></h2>
      <p style="margin:18px 0 0;color:var(--ink-soft)">Email, GitHub, LinkedIn, or Telegram are the quickest routes. You can also draft a structured note here to open in your mail client or copy to clipboard.</p>

      <div class="channel-list">
        <a class="channel-item" href="mailto:enryvanie@gmail.com">
          <div><small>Email</small><strong>enryvanie@gmail.com</strong></div>
          <span class="mono-meta">Email ↗</span>
        </a>
        <a class="channel-item" href="#" data-copy-email>
          <div><small>Clipboard</small><strong>Copy email address</strong></div>
          <span class="mono-meta">Copy</span>
        </a>
        <a class="channel-item" href="https://github.com/hermes-nietzesch" target="_blank" rel="noopener noreferrer">
          <div><small>GitHub</small><strong>hermes-nietzesch</strong></div>
          <span class="mono-meta">Repositories ↗</span>
        </a>
        <a class="channel-item" href="https://www.linkedin.com/in/henry-okechi-b20283422" target="_blank" rel="noopener noreferrer">
          <div><small>LinkedIn</small><strong>henry-okechi-b20283422</strong></div>
          <span class="mono-meta">Profile ↗</span>
        </a>
        <a class="channel-item" href="https://t.me/enryvanie" target="_blank" rel="noopener noreferrer">
          <div><small>Telegram</small><strong>@enryvanie · t.me/enryvanie</strong></div>
          <span class="mono-meta">Message ↗</span>
        </a>
        <a class="channel-item" href="https://x.com/Vanieofweb3" target="_blank" rel="noopener noreferrer">
          <div><small>X (Twitter)</small><strong>@Vanieofweb3</strong></div>
          <span class="mono-meta">Profile ↗</span>
        </a>
      </div>
    </div>

    <form class="editorial-form" data-contact-form>
      <div class="eyebrow" style="margin-bottom:24px">Compose Inquiry</div>
      <div class="form-grid">
        <div class="field">
          <label for="c-name">Your Name</label>
          <input id="c-name" name="name" autocomplete="name" required placeholder="Your name">
        </div>
        <div class="field">
          <label for="c-org">Organization</label>
          <input id="c-org" name="org" autocomplete="organization" placeholder="Lab, hospital, or company (optional)">
        </div>
      </div>
      <div class="field">
        <label for="c-subject">Subject</label>
        <input id="c-subject" name="subject" required placeholder="Medical AI role, research collaboration, or engineering">
      </div>
      <div class="field">
        <label for="c-message">Message</label>
        <textarea id="c-message" name="message" required placeholder="Share a brief overview of what you're working on..."></textarea>
      </div>
      <div class="form-actions">
        <button type="submit" class="btn-primary">Open Email Draft ↗</button>
        <button type="button" class="btn-link" data-copy-brief>Copy Formatted Brief <span class="arrow">→</span></button>
      </div>
      <p class="form-status" aria-live="polite" data-form-status></p>
    </form>
  </div>
</section>
"""

(ROOT / "contact.html").write_text(
    page_shell(
        "contact",
        "Contact",
        "Contact Dr. Henry Okechi for medical AI systems roles, research collaborations, and software engineering.",
        contact_body,
        light_top=False,
        include_closing_cta=False,
        canonical_path="contact.html",
    ),
    encoding="utf-8",
)


# =========================================================
# 6. CASE STUDY PAGES (ALL 14 PROJECTS — EXISTING URLS PRESERVED)
# =========================================================
(ROOT / "projects").mkdir(exist_ok=True)
for idx, p in enumerate(PROJECTS):
    prev_p = PROJECTS[(idx - 1) % len(PROJECTS)]
    next_p = PROJECTS[(idx + 1) % len(PROJECTS)]

    if p.get("video_reel"):
        first_vid = p["video_reel"][0]
        tabs_block = ""
        if len(p["video_reel"]) > 1:
            tabs_html = "".join(
                f'''<button type="button" class="reel-tab{" is-active" if i == 0 else ""}" role="tab" aria-selected="{str(i == 0).lower()}"
                  data-reel-tab
                  data-src="../{e(v['src'])}"
                  data-poster="../{e(v['poster'])}"
                  data-title="{e(v['title'])}"
                  data-meta="{e(v['meta'])}">
                  <small>Clip 0{i+1}</small>
                  <strong>{e(v['title'].split('—', 1)[-1].strip())}</strong>
                </button>'''
                for i, v in enumerate(p["video_reel"])
            )
            tabs_block = f'<div class="reel-tabs" role="tablist" aria-label="Select clip">{tabs_html}</div>'
        media_block = f"""
    <div class="video-reel" id="media-player" data-video-reel>
      <div class="reel-bar">
        <strong data-reel-title>{e(first_vid['title'])}</strong>
        <span data-reel-meta>{e(first_vid['meta'])}</span>
      </div>
      <div class="reel-stage">
        <video data-reel-video controls playsinline preload="metadata" poster="../{e(first_vid['poster'])}" src="../{e(first_vid['src'])}"></video>
      </div>
      {tabs_block}
    </div>
"""
    elif p.get("image_style") == "typographic-plate" or not p.get("image"):
        media_block = f"""
    <div class="case-hero-media" id="media-player">
      {render_media_inner(p, prefix="../")}
      <div class="case-caption">{e(p['media_label'])} — {e(p['image_caption'])}</div>
    </div>
"""
    else:
        cls = "case-hero-media"
        if p.get("image_style") == "framed-ui":
            cls += " is-ui"
        elif p.get("image_style") == "framed-portrait":
            cls += " is-portrait"
        elif p.get("image_style") == "app-contain":
            cls += " is-app-contain"
        media_block = f"""
    <div class="{cls}" id="media-player">
      <img src="../{e(p['image'])}" alt="{e(p['name'])} — {e(p['short'])}">
      <div class="case-caption">{e(p['media_label'])} — {e(p['image_caption'])}</div>
    </div>
"""

    gallery_html = ""
    if p.get("gallery"):
        g_style = p.get("gallery_style")
        g_cls = "case-gallery is-ui-contain" if g_style == "ui-contain" else ("case-gallery is-app-contain" if g_style == "app-contain" else "case-gallery")
        g_cards = "".join(
            f'''<figure>
              <img src="../{e(g['src'])}" alt="{e(g['caption'])}" loading="lazy">
              <figcaption>{e(g['caption'])}</figcaption>
            </figure>'''
            for g in p["gallery"]
        )
        gallery_html = f"""
        <h2>{e(p.get('gallery_title', 'Visual Documentation'))}</h2>
        <p>{e(p.get('gallery_subtitle', ''))}</p>
        <div class="{g_cls}">{g_cards}</div>
"""

    limitations_html = ""
    if p.get("limitations_notice"):
        limitations_html = f"""
        <div class="notice-box">
          <span class="notice-box-title">Validation Scope &amp; Limitations</span>
          <p>{e(p['limitations_notice'])}</p>
        </div>
"""

    aside_btns_list = []
    if p.get("video_reel"):
        vid_lbl = "Watch Trailer Reel" if len(p["video_reel"]) > 1 else "Watch Product Demo"
        aside_btns_list.append(f'<a class="btn-primary" href="#media-player">{vid_lbl}</a>')
    for lnk in p.get("links", []):
        is_ext = lnk["url"].startswith("http")
        attrs = ' target="_blank" rel="noopener noreferrer"' if is_ext else ""
        arrow = "↗" if is_ext else "→"
        btn_cls = "btn-primary" if (lnk.get("primary") and not p.get("video_reel")) else "btn-link"
        aside_btns_list.append(f'<a class="{btn_cls}" href="{e(lnk["url"])}"{attrs}>{e(lnk["label"])} {arrow}</a>')
    if not aside_btns_list:
        aside_btns_list.append('<a class="btn-primary" href="../contact.html">Inquire About This Project →</a>')
    else:
        aside_btns_list.append('<a class="btn-link" href="../contact.html">Discuss Collaboration <span class="arrow">→</span></a>')

    case_body = f"""
<section class="band-obsidian page-header" style="padding-bottom:44px">
  <div class="container">
    <a class="btn-link" href="../work.html" style="margin-bottom:28px;color:var(--champagne)">← Back to Projects</a>
    <div class="eyebrow" style="display:flex">{e(p['index'])} — {e(p['tier_label'])} · {e(p['category_label'])}</div>
    <h1>{e(p['name'])}<em>.</em></h1>
    <p>{e(p['tagline'])}</p>
  </div>
</section>

<section class="band-obsidian" style="padding-bottom:clamp(52px,6vw,84px)">
  <div class="container">
    {media_block}
  </div>
</section>

<section class="band-ivory section">
  <div class="container">
    <div class="case-layout">
      <div class="case-prose">
        {limitations_html}

        <h2>Overview</h2>
        <p>{e(p['overview'])}</p>

        <h2>The Problem</h2>
        <p>{e(p['problem'])}</p>

        <h2>Product Concept</h2>
        <p>{e(p['concept'])}</p>

        <h2>Approach &amp; Implementation</h2>
        <p>{e(p['approach'])}</p>

        <h2>Key Features</h2>
        <ul class="editorial-list">
          {''.join(f'<li>{e(f)}</li>' for f in p['features'])}
        </ul>

        <h2>Challenges &amp; Decisions</h2>
        <p>{e(p['decisions'])}</p>

        <h2>Outcome &amp; Current Status</h2>
        <p>{e(p['outcome'])}</p>

        {gallery_html}
      </div>

      <aside class="case-aside" aria-label="Project metadata">
        <dl>
          <dt>Tier</dt>
          <dd>{e(p['tier_label'])}</dd>
          <dt>Status</dt>
          <dd>{e(p['stage'])}</dd>
          <dt>My Role</dt>
          <dd>{e(p['role'])}</dd>
          <dt>Year</dt>
          <dd>{e(p['year'])}</dd>
          <dt>Technology Stack</dt>
          <dd>{e(' · '.join(p['stack']))}</dd>
        </dl>
        <div class="case-aside-actions">
          {''.join(aside_btns_list)}
        </div>
      </aside>
    </div>

    <div class="case-nav">
      <a class="btn-link" href="{e(prev_p['slug'])}.html">← {e(prev_p['index'])} {e(prev_p['name'])}</a>
      <a class="btn-link" href="{e(next_p['slug'])}.html">{e(next_p['index'])} {e(next_p['name'])} →</a>
    </div>
  </div>
</section>
"""

    (ROOT / "projects" / f"{p['slug']}.html").write_text(
        page_shell(
            "work",
            f"{p['name']} — Case Study",
            p["tagline"],
            case_body,
            prefix="../",
            light_top=False,
            canonical_path=f"projects/{p['slug']}.html",
        ),
        encoding="utf-8",
    )


# =========================================================
# 7. FAVICON & README
# =========================================================
(ROOT / "assets" / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="4" fill="#10131A"/>'
    '<rect x="5" y="5" width="54" height="54" rx="2" fill="none" stroke="#C5A879" stroke-width="2"/>'
    '<text x="32" y="42" text-anchor="middle" font-family="Georgia,serif" font-size="27" fill="#F4F1EA" letter-spacing="1">HO</text>'
    '</svg>',
    encoding="utf-8",
)

(ROOT / "README.md").write_text(
    """# Henry Okechi — Physician & AI Systems Builder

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
""",
    encoding="utf-8",
)

print(f"Built Phase 1 Physician & AI Systems Builder portfolio: index, work, research, about, contact + {len(PROJECTS)} case studies ({len(RESEARCH)} Research Lab entries).")
