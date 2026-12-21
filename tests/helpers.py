"""Shared fixture builders: write synthetic SKILL.md files in temp dirs."""

from pathlib import Path

SECTIONS = (
    "When to use",
    "Inputs",
    "Workflow",
    "Output format",
    "Quality checks",
    "Pitfalls",
)


def skill_text(
    name="unit-test-generation",
    description="Generate focused unit tests for a Python module.",
    category="testing",
    version="1.0.0",
    tags=("testing", "pytest"),
    triggers=("write unit tests", "add test coverage"),
    sections=None,
    omit_fields=(),
    extra_body="",
):
    fields = [
        ("name", name),
        ("description", description),
        ("category", category),
        ("version", version),
        ("tags", "[" + ", ".join(tags) + "]"),
        ("triggers", "[" + ", ".join(triggers) + "]"),
    ]
    lines = ["---"]
    for key, value in fields:
        if key not in omit_fields:
            lines.append(f"{key}: {value}")
    lines.append("---")
    lines.append("")
    body_sections = sections
    if body_sections is None:
        body_sections = {h: f"Content for {h.lower()}." for h in SECTIONS}
    for heading, content in body_sections.items():
        lines.append(f"## {heading}")
        lines.append(content)
        lines.append("")
    if extra_body:
        lines.append(extra_body)
    return "\n".join(lines)


def write_skill(skills_dir, folder_category, folder_name, **kwargs):
    """Write skills/<category>/<name>/SKILL.md and return its path.

    Frontmatter ``name``/``category`` default to the folder names but
    can be overridden via kwargs to seed validator errors.
    """
    kwargs.setdefault("name", folder_name)
    kwargs.setdefault("category", folder_category)
    folder = Path(skills_dir) / folder_category / folder_name
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "SKILL.md"
    path.write_text(skill_text(**kwargs), encoding="utf-8")
    return path


def write_sample_library(skills_dir):
    """A small three-skill library across two categories."""
    write_skill(skills_dir, "testing", "unit-test-generation")
    write_skill(
        skills_dir,
        "testing",
        "flaky-test-triage",
        description="Diagnose intermittent test failures and stabilise them.",
        tags=("testing", "flaky", "ci"),
        triggers=("flaky test", "intermittent failure"),
    )
    write_skill(
        skills_dir,
        "mobile-ui",
        "flutter-screen-design",
        description="Design clean Flutter screens with consistent spacing.",
        tags=("flutter", "ui", "mobile"),
        triggers=("design a flutter screen", "mobile layout"),
    )
    return Path(skills_dir)
