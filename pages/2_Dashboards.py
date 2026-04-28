"""Dashboards — index view OR detail view based on ?dashboard=<slug> query param."""

import streamlit as st

from utils import content, render

render.configure_page("Dashboards — Jhanvi Aggarwal")
render.inject_css()

personal = content.load_personal()

# Resolve slug from query params
slug = st.query_params.get("dashboard", "")
if isinstance(slug, list):
    slug = slug[0] if slug else ""


# ====================================================================
# Detail view — when ?dashboard=<slug> is in the URL
# ====================================================================
if slug:
    dashboard = content.load_dashboard(slug)

    if not dashboard:
        render.section_heading("Dashboard not found", eyebrow="404")
        st.markdown(
            '<p class="body-text">The dashboard you\'re looking for hasn\'t been published yet, '
            'or the link may have a typo. <a href="./Dashboards">Browse all dashboards →</a></p>',
            unsafe_allow_html=True,
        )
        render.footer(personal)
        st.stop()

    meta = dashboard["frontmatter"]

    # Back link (top)
    st.markdown(
        '<a href="./Dashboards" target="_self" style="color: #6B7280; '
        'font-family: Inter, sans-serif; font-size: 0.88rem; text-decoration: none;">'
        '← Back to all dashboards</a>',
        unsafe_allow_html=True,
    )

    # Hero
    render.dashboard_hero(meta)

    # Tech pills
    render.tech_pills(meta.get("tech", []))

    # Confidential notice
    render.confidential_notice()

    # What it tracks
    render.dashboard_features(meta.get("features", []))

    # Narrative
    render.dashboard_narrative(meta.get("narrative", ""))

    # Gallery
    render.dashboard_gallery(meta.get("images", []))

    # Back link (bottom)
    st.markdown(
        '<div style="text-align: center; margin-top: 3rem;">'
        '<a href="./Dashboards" target="_self" style="color: #1F3A5F; '
        'font-family: Inter, sans-serif; font-weight: 500; font-size: 0.95rem; text-decoration: none;">'
        '← Back to all dashboards</a>'
        '</div>',
        unsafe_allow_html=True,
    )

    render.footer(personal)
    st.stop()


# ====================================================================
# Index view — list all dashboards as a 2x2 grid
# ====================================================================
items = content.list_dashboards()

render.section_heading("Operational Dashboards", eyebrow="BI & Reporting")

st.markdown(
    '<p class="lede" style="max-width: 60ch;">Built in Bitrix24\'s BI Builder with custom SQL queries — '
    'the reporting layer behind day-to-day decisions across Finance, Sales, and Operations at GAA Advisory.</p>',
    unsafe_allow_html=True,
)

render.confidential_notice()

if not items:
    render.dashboard_card_coming_soon("Dashboards coming soon — first batch in progress.")
else:
    render.dashboard_grid(items)

render.footer(personal)
