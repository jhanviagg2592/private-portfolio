"""Case studies — index view OR detail view based on ?case=<slug> query param."""

import streamlit as st

from utils import content, render

render.configure_page("Case Studies — Jhanvi Aggarwal")
render.inject_css()

personal = content.load_personal()

# Resolve slug from query params
slug = st.query_params.get("case", "")
if isinstance(slug, list):
    slug = slug[0] if slug else ""


# ====================================================================
# Detail view — when ?case=<slug> is in the URL
# ====================================================================
if slug:
    case = content.load_case_study(slug)

    if not case:
        render.section_heading("Case study not found", eyebrow="404")
        st.markdown(
            '<p class="body-text">The case study you\'re looking for hasn\'t been published yet, '
            'or the link may have a typo. <a href="./Case_Studies">Browse all case studies →</a></p>',
            unsafe_allow_html=True,
        )
        render.footer(personal)
        st.stop()

    meta = case["frontmatter"]
    body_html = case["body_html"]

    # Back link (top)
    st.markdown(
        '<a href="./Case_Studies" target="_self" style="color: #6B7280; '
        'font-family: Inter, sans-serif; font-size: 0.88rem; text-decoration: none;">'
        '← Back to all case studies</a>',
        unsafe_allow_html=True,
    )

    # Hero, hero metrics, meta strip
    render.case_hero(meta)
    hero_metrics = meta.get("hero_metrics", [])
    if hero_metrics:
        render.metric_row(hero_metrics, note=meta.get("metrics_note"))
    render.meta_strip(meta)

    # Body (TL;DR auto-extracted into a callout)
    render.case_body(body_html)

    # Tags
    tags = meta.get("tags", [])
    if tags:
        render.section_heading("Tags")
        render.tag_row(tags)

    # Back link (bottom)
    st.markdown(
        '<div style="text-align: center; margin-top: 3rem;">'
        '<a href="./Case_Studies" target="_self" style="color: #1F3A5F; '
        'font-family: Inter, sans-serif; font-weight: 500; font-size: 0.95rem; text-decoration: none;">'
        '← Back to all case studies</a>'
        '</div>',
        unsafe_allow_html=True,
    )

    render.footer(personal)
    st.stop()


# ====================================================================
# Index view — list all case studies as cards
# ====================================================================
items = content.list_case_studies()

render.section_heading("Selected Work", eyebrow="Portfolio")

if not items:
    render.case_card_coming_soon("Case studies coming soon — first one in progress.")
else:
    for meta in items:
        render.case_card(meta)

# Coming-soon placeholders (until case studies 2 & 3 are added)
remaining = max(0, 3 - len(items))
for i in range(remaining):
    render.case_card_coming_soon(f"Workflow 0{len(items) + i + 1} — coming soon")

render.footer(personal)
