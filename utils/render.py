"""HTML/CSS rendering for the portfolio. All custom HTML lives here.

Important: Streamlit's st.markdown treats any line indented 4+ spaces as a
fenced code block. We pipe every HTML payload through `_md`, which strips
leading whitespace from each line so triple-quoted f-strings render as HTML.
"""

from __future__ import annotations

import base64
from html import escape
from pathlib import Path
from typing import Any

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
CSS_PATH = ASSETS / "styles.css"


def _md(html_str: str) -> None:
    """Strip leading whitespace per line and render as HTML.

    Triple-quoted f-strings carry Python indentation that markdown interprets
    as code blocks — this normalizes them before rendering.
    """
    cleaned = "\n".join(line.lstrip() for line in html_str.strip().splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)


# --------------------------------------------------------------------
# Page chrome
# --------------------------------------------------------------------
def configure_page(title: str = "Jhanvi Aggarwal — Business Analyst & Process Automation") -> None:
    """Run once at the top of every page file."""
    st.set_page_config(
        page_title=title,
        page_icon="✦",
        layout="wide",
        initial_sidebar_state="expanded",
    )


def inject_css() -> None:
    """Inject the global stylesheet — once per page render."""
    if CSS_PATH.exists():
        css = CSS_PATH.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def _img_data_uri(path: Path) -> str | None:
    if not path.exists():
        return None
    suffix = path.suffix.lower().lstrip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "gif": "gif", "webp": "webp"}.get(suffix, "png")
    return f"data:image/{mime};base64,{base64.b64encode(path.read_bytes()).decode('ascii')}"


# --------------------------------------------------------------------
# Hero band
# --------------------------------------------------------------------
def hero_band(personal: dict[str, Any]) -> None:
    name = escape(personal.get("name", ""))
    tagline = escape(personal.get("tagline", ""))
    value_prop = escape(personal.get("value_prop", ""))
    monogram = escape(personal.get("monogram", "JA"))
    pills = personal.get("specialty_pills", [])

    photo_uri = _img_data_uri(ASSETS / "photo.jpg")
    if photo_uri:
        photo_inner = f'<img src="{photo_uri}" alt="{name}" />'
        # Show the JA monogram as a badge intersecting the photo's upper-right
        badge_html = f'<div class="hero-monogram-badge">{monogram}</div>'
    else:
        # Fallback: monogram fills the circle (no separate badge needed)
        photo_inner = f'<div class="hero-monogram">{monogram}</div>'
        badge_html = ''

    photo_html = (
        f'<div class="hero-photo">{photo_inner}</div>'
        f'{badge_html}'
    )

    pills_html = "".join(
        f'<span class="specialty-pill">{escape(p)}</span>' for p in pills
    )

    email = escape(personal.get("email", ""))
    linkedin = escape(personal.get("linkedin_url", ""))

    # Mini contact buttons sit beside the name in the hero header row
    contact_mini_html = (
        '<div class="brand-contact-mini">'
        f'<a class="cta-btn-mini" href="mailto:{email}">✉ Email</a>'
        f'<a class="cta-btn-mini" href="{linkedin}" target="_blank" rel="noopener">LinkedIn</a>'
        '</div>'
    )

    cta_html = (
        '<div class="cta-row">'
        '<a class="cta-btn" href="./Resume" target="_self">📄 Resume</a>'
        '<a class="cta-btn" href="./Case_Studies" target="_self">💼 Case Studies</a>'
        '<a class="cta-btn" href="./Dashboards" target="_self">📊 BI Dashboards</a>'
        '<a class="cta-btn" href="./Workflows" target="_self">⚡ Workflows</a>'
        '</div>'
    )

    html = (
        '<section class="hero-band">'
        '<div class="hero-content">'
        '<div class="hero-accent-line"></div>'
        '<div class="brand-header-row">'
        f'<h1 class="brand-name">{name}</h1>'
        f'{contact_mini_html}'
        '</div>'
        f'<p class="brand-tagline">{tagline}</p>'
        f'<p class="brand-prop">{value_prop}</p>'
        f'{cta_html}'
        '</div>'
        '<div class="hero-visual">'
        f'<div class="hero-photo-wrap">{photo_html}</div>'
        f'<div class="specialty-pills">{pills_html}</div>'
        '</div>'
        '</section>'
    )
    _md(html)


# --------------------------------------------------------------------
# Section heading
# --------------------------------------------------------------------
def section_heading(text: str, eyebrow: str | None = None) -> None:
    parts = []
    if eyebrow:
        parts.append(f'<p class="eyebrow">{escape(eyebrow)}</p>')
    parts.append(f'<h2 class="section-heading">{escape(text)}</h2>')
    _md("".join(parts))


def divider() -> None:
    _md('<div class="section-divider"></div>')


# --------------------------------------------------------------------
# Service grid
# --------------------------------------------------------------------
def service_grid(services: list[dict[str, str]]) -> None:
    cards = []
    for s in services:
        cards.append(
            '<div class="service-card">'
            f'<div class="service-icon">{escape(s.get("icon", "◆"))}</div>'
            f'<h4>{escape(s.get("title", ""))}</h4>'
            f'<p>{escape(s.get("description", ""))}</p>'
            '</div>'
        )
    _md(f'<div class="service-grid">{"".join(cards)}</div>')


# --------------------------------------------------------------------
# Featured case study card (Home page)
# --------------------------------------------------------------------
def featured_case(meta: dict[str, Any]) -> None:
    title = escape(meta.get("title", ""))
    subtitle = escape(meta.get("subtitle", ""))
    slug = escape(meta.get("slug", ""))

    metrics_html = ""
    for m in meta.get("hero_metrics", []):
        v = escape(str(m.get("value", "")))
        c = escape(str(m.get("caption", "")))
        metrics_html += (
            '<div class="fm-item">'
            f'<span class="fm-value">{v}</span>'
            f'<span class="fm-caption">{c}</span>'
            '</div>'
        )

    html = (
        '<div class="featured-case">'
        '<p class="featured-eyebrow">Featured Work</p>'
        f'<h3>{title}</h3>'
        f'<p class="featured-sub">{subtitle}</p>'
        f'<div class="featured-metrics">{metrics_html}</div>'
        f'<a class="cta-btn" href="./Case_Studies?case={slug}" target="_self">Read the case study →</a>'
        '</div>'
    )
    _md(html)


# --------------------------------------------------------------------
# About — two column block
# --------------------------------------------------------------------
def two_col_about(now_text: str, next_text: str) -> None:
    html = (
        '<div class="two-col">'
        '<div class="two-col-block">'
        '<h4>Now</h4>'
        f'<p>{escape(now_text)}</p>'
        '</div>'
        '<div class="two-col-block">'
        '<h4>Learning Next</h4>'
        f'<p>{escape(next_text)}</p>'
        '</div>'
        '</div>'
    )
    _md(html)


# --------------------------------------------------------------------
# Skills cluster
# --------------------------------------------------------------------
def skill_clusters(clusters: list[dict[str, Any]]) -> None:
    sections = []
    for c in clusters:
        chips = "".join(
            f'<span class="skill-chip">{escape(s)}</span>' for s in c.get("skills", [])
        )
        sections.append(
            '<div class="skill-cluster">'
            f'<p class="skill-cluster-label">{escape(c.get("label", ""))}</p>'
            f'<div class="skill-chips">{chips}</div>'
            '</div>'
        )
    _md("".join(sections))


# --------------------------------------------------------------------
# Case study card (index page)
# --------------------------------------------------------------------
def case_card(meta: dict[str, Any]) -> None:
    title = escape(meta.get("title", ""))
    subtitle = escape(meta.get("subtitle", ""))
    slug = escape(meta.get("slug", ""))
    role = escape(meta.get("role", ""))
    timeline = escape(meta.get("timeline", ""))

    metrics_html = ""
    for m in meta.get("hero_metrics", []):
        v = escape(str(m.get("value", "")))
        c = escape(str(m.get("caption", "")))
        metrics_html += (
            '<div class="cc-metric">'
            f'<span class="cc-mv">{v}</span>'
            f'<span class="cc-mc">{c}</span>'
            '</div>'
        )

    tags = meta.get("tags", [])
    tags_html = "".join(f'<span class="tag-pill">{escape(t)}</span>' for t in tags[:4])

    # Use a div + stretched-link pattern. The <a> tag cannot wrap block-level
    # content reliably through Streamlit's markdown pipeline (it auto-splits at
    # each block boundary, turning every child into its own card).
    html = (
        '<div class="case-card">'
        f'<a class="case-card-link" href="./Case_Studies?case={slug}" target="_self" aria-label="{title}"></a>'
        '<p class="cc-eyebrow">Case Study</p>'
        f'<h3>{title}</h3>'
        f'<p class="cc-sub">{subtitle}</p>'
        f'<p class="cc-meta">{role} · {timeline}</p>'
        f'<div class="cc-metric-row">{metrics_html}</div>'
        f'<div class="tag-row">{tags_html}</div>'
        '<span class="cc-read-more">Read the case study →</span>'
        '</div>'
    )
    _md(html)


def case_card_coming_soon(label: str) -> None:
    _md(f'<div class="case-card-coming-soon">{escape(label)}</div>')


# --------------------------------------------------------------------
# Case study detail builders
# --------------------------------------------------------------------
def case_hero(meta: dict[str, Any]) -> None:
    title = escape(meta.get("title", ""))
    subtitle = escape(meta.get("subtitle", ""))
    html = (
        '<p class="eyebrow">Case Study</p>'
        f'<h1 class="brand-name" style="font-size: clamp(2rem, 4.5vw, 3.2rem); margin-bottom: 0.5rem;">{title}</h1>'
        f'<p class="brand-prop" style="max-width: 60ch;">{subtitle}</p>'
    )
    _md(html)


def metric_row(metrics: list[dict[str, str]], note: str | None = None) -> None:
    items = []
    for m in metrics:
        v = escape(str(m.get("value", "")))
        c = escape(str(m.get("caption", "")))
        items.append(
            '<div class="metric-callout">'
            f'<div class="mc-value">{v}</div>'
            f'<div class="mc-caption">{c}</div>'
            '</div>'
        )
    html = f'<div class="metric-row">{"".join(items)}</div>'
    if note:
        html += f'<p class="fine-print">{escape(note)}</p>'
    _md(html)


def meta_strip(meta: dict[str, Any]) -> None:
    items = []
    for label, key in [("Role", "role"), ("Timeline", "timeline"), ("Tools", "tools"), ("Domain", "domain")]:
        value = meta.get(key)
        if value:
            items.append(
                '<span>'
                f'<span class="meta-label">{escape(label)}</span>'
                f'<span class="meta-value">{escape(str(value))}</span>'
                '</span>'
            )
    _md(f'<div class="meta-strip">{"".join(items)}</div>')


def tldr_callout(text_html: str) -> None:
    """text_html may contain HTML (e.g., from markdown rendering).

    We render via raw st.markdown (not _md) because text_html may legitimately
    have newlines/structure — we only need a stripped wrapper.
    """
    html = (
        '<div class="tldr-callout">'
        '<span class="tldr-label">TL;DR</span>'
        f'{text_html}'
        '</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def case_body(body_html: str) -> None:
    """Render the markdown-converted HTML inside a styled wrapper.

    If a leading `## TL;DR` section is present, lift it into a TL;DR callout.
    """
    import re

    tldr_html = None
    rest_html = body_html
    pattern = re.compile(
        r"<h2[^>]*>\s*TL;?DR\s*</h2>\s*(?P<tldr>.*?)(?=<h2|\Z)",
        re.IGNORECASE | re.DOTALL,
    )
    m = pattern.search(body_html)
    if m:
        tldr_html = m.group("tldr").strip()
        rest_html = body_html[: m.start()] + body_html[m.end():]

    if tldr_html:
        tldr_callout(tldr_html)

    st.markdown(f'<div class="case-body">{rest_html}</div>', unsafe_allow_html=True)


def tag_row(tags: list[str]) -> None:
    html = '<div class="tag-row">' + "".join(
        f'<span class="tag-pill">{escape(t)}</span>' for t in tags
    ) + "</div>"
    _md(html)


# --------------------------------------------------------------------
# Resume page
# --------------------------------------------------------------------
def resume_summary(text: str) -> None:
    _md(f'<p class="lede">{escape(text)}</p>')


def resume_jobs(positions: list[dict[str, Any]]) -> None:
    blocks = []
    for p in positions:
        groups_html = ""
        for g in p.get("groups", []):
            bullets = "".join(f"<li>{escape(b)}</li>" for b in g.get("bullets", []))
            groups_html += (
                f'<h3 class="subsection-heading">{escape(g.get("label", ""))}</h3>'
                f'<ul>{bullets}</ul>'
            )
        blocks.append(
            '<div class="resume-job">'
            '<div class="rj-header">'
            f'<h3 class="rj-title">{escape(p.get("title", ""))}</h3>'
            f'<span class="rj-meta">{escape(p.get("start", ""))} — {escape(p.get("end", ""))}</span>'
            '</div>'
            f'<p class="rj-company">{escape(p.get("company", ""))} · {escape(p.get("location", ""))}</p>'
            f'<p class="body-text">{escape(p.get("summary", ""))}</p>'
            f'{groups_html}'
            '</div>'
        )
    _md(f'<div class="resume-section">{"".join(blocks)}</div>')


def education_block(items: list[dict[str, Any]]) -> None:
    blocks = []
    for ed in items:
        blocks.append(
            '<div class="resume-job">'
            '<div class="rj-header">'
            f'<h3 class="rj-title">{escape(ed.get("degree", ""))}</h3>'
            f'<span class="rj-meta">{escape(ed.get("start", ""))} — {escape(ed.get("end", ""))}</span>'
            '</div>'
            f'<p class="rj-company">{escape(ed.get("institution", ""))} · {escape(ed.get("location", ""))}</p>'
            '</div>'
        )
    _md(f'<div class="resume-section">{"".join(blocks)}</div>')


def in_progress_block(items: list[dict[str, Any]]) -> None:
    if not items:
        return
    rows = "".join(
        f'<li><strong>{escape(c.get("name", ""))}</strong> — {escape(c.get("provider", ""))} · <em>{escape(c.get("status", ""))}</em></li>'
        for c in items
    )
    html = (
        '<div class="resume-section">'
        '<h3 class="subsection-heading">Currently Pursuing</h3>'
        f'<ul>{rows}</ul>'
        '</div>'
    )
    _md(html)


# --------------------------------------------------------------------
# Dashboards (Phase 2)
# --------------------------------------------------------------------
def _dashboard_img_uri(filename: str) -> str | None:
    return _img_data_uri(ASSETS / "dashboards" / filename)


def confidential_notice() -> None:
    html = (
        '<div class="confidential-notice">'
        '<span class="cn-icon">ⓘ</span>'
        '<span class="cn-text">'
        '<strong>Confidential information has been redacted</strong> from these screenshots — '
        'client names, deal IDs, employee names, and financial figures have been blurred. '
        'Dashboard layout, metrics, and structure shown as built.'
        '</span>'
        '</div>'
    )
    _md(html)


def tech_pills(tech: list[str]) -> None:
    if not tech:
        return
    chips = "".join(f'<span class="tech-pill">{escape(t)}</span>' for t in tech)
    _md(f'<div class="tech-pill-row">{chips}</div>')


def _dashboard_card_html(meta: dict[str, Any]) -> str:
    """Build a single dashboard card as an HTML string (no Streamlit emit)."""
    title = escape(meta.get("title", ""))
    subtitle = escape(meta.get("subtitle", ""))
    slug = escape(meta.get("slug", ""))
    thumb = meta.get("thumbnail", "")
    thumb_uri = _dashboard_img_uri(thumb) if thumb else None
    tech = meta.get("tech", [])

    if thumb_uri:
        thumb_html = (
            f'<div class="dashboard-thumb" style="background-image: url(\'{thumb_uri}\');">'
            '<div class="dashboard-thumb-overlay"></div>'
            '</div>'
        )
    else:
        thumb_html = '<div class="dashboard-thumb dashboard-thumb-fallback"><span>📊</span></div>'

    pills = "".join(f'<span class="tech-pill">{escape(t)}</span>' for t in tech)

    return (
        '<div class="dashboard-card">'
        f'<a class="dashboard-card-link" href="./Dashboards?dashboard={slug}" target="_self" aria-label="{title}"></a>'
        f'{thumb_html}'
        '<div class="dashboard-card-body">'
        '<p class="cc-eyebrow">Dashboard</p>'
        f'<h3>{title}</h3>'
        f'<p class="cc-sub">{subtitle}</p>'
        f'<div class="tech-pill-row">{pills}</div>'
        '<span class="cc-read-more">Open dashboard →</span>'
        '</div>'
        '</div>'
    )


def dashboard_grid(items: list[dict[str, Any]]) -> None:
    """Render all dashboards as a single grid (must be one st.markdown call so
    Streamlit doesn't wrap each card in its own container, breaking CSS grid)."""
    if not items:
        return
    cards = "".join(_dashboard_card_html(meta) for meta in items)
    _md(f'<div class="dashboard-grid">{cards}</div>')


def dashboard_card_coming_soon(label: str) -> None:
    _md(f'<div class="case-card-coming-soon">{escape(label)}</div>')


def dashboard_hero(meta: dict[str, Any]) -> None:
    title = escape(meta.get("title", ""))
    subtitle = escape(meta.get("subtitle", ""))
    html = (
        '<p class="eyebrow">Dashboard</p>'
        f'<h1 class="brand-name" style="font-size: clamp(2rem, 4.5vw, 3.2rem); margin-bottom: 0.5rem;">{title}</h1>'
        f'<p class="brand-prop" style="max-width: 60ch;">{subtitle}</p>'
    )
    _md(html)


def dashboard_features(features: list[str]) -> None:
    if not features:
        return
    bullets = "".join(f'<li>{escape(f)}</li>' for f in features)
    html = (
        '<div class="dashboard-features">'
        '<p class="eyebrow">What it tracks</p>'
        f'<ul>{bullets}</ul>'
        '</div>'
    )
    _md(html)


def dashboard_narrative(text: str) -> None:
    if not text:
        return
    # Strip leading/trailing whitespace; preserve interior paragraphs
    paragraphs = [p.strip() for p in text.strip().split("\n\n") if p.strip()]
    body = "".join(f'<p class="dashboard-narrative-p">{escape(p)}</p>' for p in paragraphs)
    html = (
        '<div class="dashboard-narrative">'
        '<p class="eyebrow">Why it matters</p>'
        f'{body}'
        '</div>'
    )
    _md(html)


def dashboard_gallery(images: list[dict[str, str]]) -> None:
    if not images:
        return
    blocks = []
    for img in images:
        filename = img.get("file", "")
        caption = img.get("caption", "")
        uri = _dashboard_img_uri(filename)
        if not uri:
            continue
        cap_html = f'<p class="dashboard-img-caption">{escape(caption)}</p>' if caption else ""
        blocks.append(
            '<figure class="dashboard-figure">'
            f'<img class="dashboard-detail-img" src="{uri}" alt="{escape(caption or filename)}" />'
            f'{cap_html}'
            '</figure>'
        )
    _md(f'<div class="dashboard-gallery">{"".join(blocks)}</div>')


def home_dashboard_teaser(items: list[dict[str, Any]]) -> None:
    """Compact horizontal preview row on the Home page."""
    if not items:
        return
    cards = []
    for meta in items[:4]:
        title = escape(meta.get("title", ""))
        slug = escape(meta.get("slug", ""))
        thumb = meta.get("thumbnail", "")
        uri = _dashboard_img_uri(thumb) if thumb else None
        thumb_style = f'style="background-image: url(\'{uri}\');"' if uri else ''
        cards.append(
            '<div class="home-dashboard-card">'
            f'<a class="dashboard-card-link" href="./Dashboards?dashboard={slug}" target="_self" aria-label="{title}"></a>'
            f'<div class="home-dashboard-thumb" {thumb_style}></div>'
            f'<div class="home-dashboard-title">{title}</div>'
            '</div>'
        )
    grid = f'<div class="home-dashboard-teaser">{"".join(cards)}</div>'
    cta = (
        '<div class="home-dashboard-cta">'
        '<a class="cta-btn cta-secondary" href="./Dashboards" target="_self">See all dashboards →</a>'
        '</div>'
    )
    _md(grid + cta)


# --------------------------------------------------------------------
# Workflows section
# --------------------------------------------------------------------
def workflow_summary_band(summary: dict[str, Any]) -> None:
    headline = escape(summary.get("headline", ""))
    caption = escape(summary.get("headline_caption", ""))
    intro = escape(summary.get("intro", ""))
    html = (
        '<div class="workflow-summary-band">'
        '<div>'
        f'<div class="workflow-summary-headline">{headline}</div>'
        f'<div class="workflow-summary-caption">{caption}</div>'
        '</div>'
        f'<div class="workflow-summary-intro">{intro}</div>'
        '</div>'
    )
    _md(html)


def _wf_blocks_html(items: list[str], variant: str = "", max_visible: int | None = None) -> str:
    """Render workflow names as clean inline-block tiles. NOT a flow.

    If max_visible is set and len(items) exceeds it, show the first
    (max_visible - 1) items plus a "+ N more" italic dashed block."""
    if not items:
        return ""
    base_cls = "wf-block"
    if variant:
        base_cls = f"{base_cls} {variant}"

    if max_visible is not None and len(items) > max_visible:
        visible = items[: max_visible - 1]
        remaining = len(items) - len(visible)
        blocks = [f'<span class="{base_cls}">{escape(it)}</span>' for it in visible]
        blocks.append(
            f'<span class="wf-block wf-block-more">+ {remaining} more</span>'
        )
    else:
        blocks = [f'<span class="{base_cls}">{escape(it)}</span>' for it in items]

    return f'<div class="wf-blocks">{"".join(blocks)}</div>'


def _wf_phase_block_html(
    name: str,
    items: list[str],
    variant: str = "",
    max_visible: int | None = None,
) -> str:
    """A header (with count) plus a row of clean blocks below it."""
    if not items:
        return ""
    return (
        '<div class="wf-phase">'
        '<div class="wf-phase-header">'
        f'<span>{escape(name)}</span>'
        f'<span class="wf-phase-count">· {len(items)}</span>'
        '</div>'
        f'{_wf_blocks_html(items, variant, max_visible)}'
        '</div>'
    )


def _case_link_html(link: dict[str, str]) -> str:
    slug = escape(link.get("slug", ""))
    label = escape(link.get("label", "See the case study →"))
    blurb = escape(link.get("blurb", ""))
    return (
        f'<a class="workflow-case-link" href="./Case_Studies?case={slug}" target="_self">'
        f'<span class="workflow-case-link-text"><strong>Linked case study:</strong> {blurb}</span>'
        f'<span class="workflow-case-link-cta">{label}</span>'
        '</a>'
    )


def _category_card_html(cat: dict[str, Any]) -> str:
    """Build one workflow-category card — clean inventory layout, no flow arrows."""
    icon = escape(cat.get("icon", "◆"))
    title = escape(cat.get("title", ""))
    subtitle = escape(cat.get("subtitle", ""))
    is_large = cat.get("size") == "large"
    count_main = cat.get("count_main", 0)
    count_extra = cat.get("count_extra_label", "")

    card_class = "workflow-card"
    if is_large:
        card_class += " workflow-card-large"

    # Header with count badge
    extra_html = (
        f'<span class="wf-count-label-extra">{escape(count_extra)}</span>'
        if count_extra else ""
    )
    header_html = (
        '<div class="wf-card-header">'
        '<div class="wf-card-icon-title">'
        f'<span class="wf-icon">{icon}</span>'
        f'<h3>{title}</h3>'
        '</div>'
        '<div class="wf-count-badge">'
        f'<span class="wf-count-num">{count_main}</span>'
        '<span class="wf-count-label">workflow' + ('' if count_main == 1 else 's') + '</span>'
        f'{extra_html}'
        '</div>'
        '</div>'
        f'<p class="wf-subtitle">{subtitle}</p>'
    )

    body_parts: list[str] = []

    # Phases (Onboarding / Execution / Closure for Deal; "Pipeline Stages" for others)
    for ph in cat.get("phases", []):
        body_parts.append(
            _wf_phase_block_html(ph.get("name", ""), ph.get("workflows", []))
        )

    # Drop reasons (Lead)
    drops = cat.get("drop_reasons", [])
    if drops:
        body_parts.append(
            _wf_phase_block_html(
                cat.get("drop_reasons_label", "Drop Reasons"),
                drops,
                variant="wf-list-drop",
            )
        )

    # Aging follow-ups (Invoice)
    aging = cat.get("aging", [])
    if aging:
        body_parts.append(
            _wf_phase_block_html(
                cat.get("aging_label", "Aging Follow-ups"),
                aging,
                variant="wf-list-aging",
            )
        )

    # Follow-up sub-workflows (Deal) — same block treatment
    follow_ups = cat.get("follow_ups", [])
    if follow_ups:
        body_parts.append(
            _wf_phase_block_html(
                cat.get("follow_ups_label", "Follow-up sub-workflows"),
                follow_ups,
            )
        )

    # Service types (Deal) — block treatment with the "service" variant + truncate at 8
    services = cat.get("service_types", [])
    if services:
        body_parts.append(
            _wf_phase_block_html(
                cat.get("service_types_label", f"Adapted per {len(services)} service types"),
                services,
                variant="wf-block-service",
                max_visible=8,
            )
        )

    # Linked case study
    link = cat.get("linked_case_study")
    if link:
        body_parts.append(_case_link_html(link))

    return (
        f'<div class="{card_class}">'
        f'{header_html}'
        f'{"".join(body_parts)}'
        '</div>'
    )


def workflow_grid(categories: list[dict[str, Any]]) -> None:
    """Render all workflow categories in a single grid (one st.markdown call so
    Streamlit doesn't break the CSS grid by wrapping each card)."""
    if not categories:
        return
    cards = "".join(_category_card_html(c) for c in categories)
    _md(f'<div class="workflow-grid">{cards}</div>')


def workflow_techniques(items: list[str]) -> None:
    if not items:
        return
    bullets = "".join(f"<li>{escape(it)}</li>" for it in items)
    html = (
        '<div class="workflow-techniques">'
        '<div class="workflow-techniques-label">Techniques applied across the 50+ workflows</div>'
        f'<ul>{bullets}</ul>'
        '</div>'
    )
    _md(html)


def _workflow_img_uri(filename: str) -> str | None:
    return _img_data_uri(ASSETS / "workflows" / filename)


def workflow_screenshots(items: list[dict[str, str]]) -> None:
    """Compact 3-up collage of workflow-designer thumbnails. No captions."""
    if not items:
        return
    blocks = []
    for img in items:
        filename = img.get("file", "")
        # alt text from caption (for screen readers + a11y), but no visible caption
        alt = img.get("caption", filename) or filename
        uri = _workflow_img_uri(filename)
        if not uri:
            continue
        blocks.append(
            '<figure class="workflow-screenshot-figure">'
            f'<img class="workflow-screenshot-img" src="{uri}" alt="{escape(alt)}" />'
            '</figure>'
        )
    _md(f'<div class="workflow-screenshots">{"".join(blocks)}</div>')


def home_workflow_teaser(summary: dict[str, Any]) -> None:
    headline = escape(summary.get("headline", ""))
    caption = escape(summary.get("headline_caption", ""))
    html = (
        '<div class="home-workflow-teaser">'
        f'<div class="home-workflow-headline">{headline}</div>'
        '<div class="home-workflow-text">'
        f'<strong>{caption}</strong> — across deals, leads, invoicing, HR, expenses, and empanelment. '
        'Conditional branching, parallel execution, stage-driven automation rules.'
        '</div>'
        '<a class="cta-btn cta-secondary" href="./Workflows" target="_self" style="white-space: nowrap;">'
        'See all workflows →</a>'
        '</div>'
    )
    _md(html)


# --------------------------------------------------------------------
# Footer
# --------------------------------------------------------------------
def footer(personal: dict[str, Any]) -> None:
    email = escape(personal.get("email", ""))
    linkedin = escape(personal.get("linkedin_url", ""))
    name = escape(personal.get("name", ""))
    note = escape(personal.get("footer_note", ""))
    html = (
        '<div class="site-footer">'
        '<p>'
        f'<a href="mailto:{email}">{email}</a>'
        '&nbsp;·&nbsp;'
        f'<a href="{linkedin}" target="_blank" rel="noopener">LinkedIn</a>'
        '</p>'
        f'<p>© 2026 {name} · {note}</p>'
        '</div>'
    )
    _md(html)
