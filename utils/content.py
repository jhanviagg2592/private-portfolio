"""Content loading: JSON config and markdown case studies."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import frontmatter
import markdown as md_lib

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CASES = DATA / "case_studies"
DASHBOARDS = DATA / "dashboards"


def _load_json(filename: str) -> dict[str, Any]:
    path = DATA / filename
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_personal() -> dict[str, Any]:
    return _load_json("personal.json")


def load_experience() -> dict[str, Any]:
    return _load_json("experience.json")


def load_education() -> dict[str, Any]:
    return _load_json("education.json")


def load_skills() -> dict[str, Any]:
    return _load_json("skills.json")


def load_workflows() -> dict[str, Any]:
    return _load_json("workflows.json")


def list_case_studies() -> list[dict[str, Any]]:
    """Return all case studies as dicts (frontmatter only), sorted by `order`."""
    items: list[dict[str, Any]] = []
    if not CASES.exists():
        return items

    for path in sorted(CASES.glob("*.md")):
        post = frontmatter.load(path)
        meta = dict(post.metadata)
        meta.setdefault("slug", path.stem)
        meta.setdefault("order", 999)
        items.append(meta)

    items.sort(key=lambda x: x.get("order", 999))
    return items


def load_case_study(slug: str) -> dict[str, Any] | None:
    """Load a single case study; return frontmatter + body_html, or None."""
    path = CASES / f"{slug}.md"
    if not path.exists():
        # Allow alternate filenames matching slug
        for p in CASES.glob("*.md"):
            post = frontmatter.load(p)
            if post.metadata.get("slug") == slug:
                path = p
                break
        else:
            return None

    post = frontmatter.load(path)
    body_html = md_lib.markdown(
        post.content,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
    )
    return {
        "frontmatter": dict(post.metadata),
        "body_html": body_html,
        "slug": post.metadata.get("slug", path.stem),
    }


def featured_case_study() -> dict[str, Any] | None:
    """Return the case study marked featured: true (or the first by order)."""
    items = list_case_studies()
    if not items:
        return None
    for item in items:
        if item.get("featured"):
            return item
    return items[0]


# --------------------------------------------------------------------
# Dashboards (mirror the case-study loader pattern)
# --------------------------------------------------------------------
def list_dashboards() -> list[dict[str, Any]]:
    """Return all dashboards as dicts (frontmatter only), sorted by `order`."""
    items: list[dict[str, Any]] = []
    if not DASHBOARDS.exists():
        return items

    for path in sorted(DASHBOARDS.glob("*.md")):
        post = frontmatter.load(path)
        meta = dict(post.metadata)
        meta.setdefault("slug", path.stem)
        meta.setdefault("order", 999)
        items.append(meta)

    items.sort(key=lambda x: x.get("order", 999))
    return items


def load_dashboard(slug: str) -> dict[str, Any] | None:
    """Load a single dashboard; return frontmatter + body_html, or None."""
    path = DASHBOARDS / f"{slug}.md"
    if not path.exists():
        for p in DASHBOARDS.glob("*.md"):
            post = frontmatter.load(p)
            if post.metadata.get("slug") == slug:
                path = p
                break
        else:
            return None

    post = frontmatter.load(path)
    body_html = md_lib.markdown(
        post.content,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
    )
    return {
        "frontmatter": dict(post.metadata),
        "body_html": body_html,
        "slug": post.metadata.get("slug", path.stem),
    }
