"""Landing page — single-scroll hero, services, featured work, about, skills."""

from utils import content, render

render.configure_page("Jhanvi Aggarwal — Business Analyst & Process Automation")
render.inject_css()

personal = content.load_personal()
skills = content.load_skills()
featured = content.featured_case_study()

# --- Hero ---
render.hero_band(personal)

# --- What I do ---
render.section_heading("What I do", eyebrow="Services")
render.service_grid(personal.get("services", []))

# --- Featured Case Study ---
if featured:
    render.section_heading("Featured Work", eyebrow="Case Study")
    render.featured_case(featured)

# --- BI Dashboards teaser ---
dashboards = content.list_dashboards()
if dashboards:
    render.section_heading("Dashboards", eyebrow="BI & Reporting")
    render.home_dashboard_teaser(dashboards[:4])

# --- Workflows teaser ---
workflows = content.load_workflows()
if workflows.get("summary"):
    render.section_heading("Workflows", eyebrow="Operational scale")
    render.home_workflow_teaser(workflows["summary"])

# --- About ---
render.section_heading("About", eyebrow="A little context")
render.two_col_about(
    personal.get("about_now", ""),
    personal.get("about_next", ""),
)

# --- Skills ---
render.section_heading("Skills", eyebrow="What I work with")
render.skill_clusters(skills.get("clusters", []))

# --- Footer ---
render.footer(personal)
