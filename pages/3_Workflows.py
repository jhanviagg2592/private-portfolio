"""Workflows — categorical view of the 50+ workflows built in Bitrix24."""

from utils import content, render

render.configure_page("Workflows — Jhanvi Aggarwal")
render.inject_css()

personal = content.load_personal()
workflows = content.load_workflows()

# --- Header ---
render.section_heading("Workflows", eyebrow="Built in Bitrix24")

# --- Summary headline (50+) ---
render.workflow_summary_band(workflows.get("summary", {}))

# --- Category grid (Deal full-width, then Lead/Invoice/HR/Empanelment/Expense) ---
render.workflow_grid(workflows.get("categories", []))

# --- Techniques applied ---
render.workflow_techniques(workflows.get("techniques", []))

# --- Proof collage (workflow-designer thumbnails) ---
render.section_heading("Bitrix workflow designer")
render.workflow_screenshots(workflows.get("screenshots", []))

# --- Footer ---
render.footer(personal)
