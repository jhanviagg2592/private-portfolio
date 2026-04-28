"""Resume page — download button + structured display."""

from pathlib import Path

import streamlit as st

from utils import content, render

render.configure_page("Resume — Jhanvi Aggarwal")
render.inject_css()

personal = content.load_personal()
experience = content.load_experience()
education = content.load_education()
skills = content.load_skills()

ROOT = Path(__file__).resolve().parent.parent
RESUME_PDF = ROOT / "assets" / "resume.pdf"

# --- Header ---
render.section_heading("Resume", eyebrow="Download or scroll")

# --- Download button ---
if RESUME_PDF.exists():
    with RESUME_PDF.open("rb") as f:
        st.download_button(
            label="📄  Download Resume (PDF)",
            data=f.read(),
            file_name="Jhanvi_Aggarwal_Resume.pdf",
            mime="application/pdf",
        )
else:
    st.info("Resume PDF not yet available. Reach out via email or LinkedIn for a copy.")

st.markdown("<br/>", unsafe_allow_html=True)

# --- Summary ---
render.section_heading("Summary")
render.resume_summary(experience.get("summary", ""))

# --- Experience ---
render.section_heading("Experience")
render.resume_jobs(experience.get("positions", []))

# --- Education ---
render.section_heading("Education")
render.education_block(education.get("items", []))
render.in_progress_block(education.get("in_progress", []))

# --- Skills ---
render.section_heading("Skills")
render.skill_clusters(skills.get("clusters", []))

# --- Footer ---
render.footer(personal)
