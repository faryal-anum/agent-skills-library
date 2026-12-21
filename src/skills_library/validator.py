"""Structural validation for the skills library."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .catalog import find_skill_files
from .parser import REQUIRED_FIELDS, REQUIRED_SECTIONS, parse_skill_file

KNOWN_CATEGORIES = (
    "testing",
    "code-quality",
    "debugging",
    "ai-engineering",
    "mobile-ui",
    "research",
    "devops",
    "security",
)

_KEBAB_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
_SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
# Cross-references must be explicit so ordinary prose and code spans
# never produce false positives: `skill:some-name` or [[some-name]].
_SKILL_REF_RE = re.compile(r"skill:([a-z0-9]+(?:-[a-z0-9]+)*)")
_WIKI_REF_RE = re.compile(r"\[\[([a-z0-9]+(?:-[a-z0-9]+)*)\]\]")


@dataclass
class Issue:
    severity: str  # "error" or "warning"
    path: object  # pathlib.Path
    message: str

    def __str__(self) -> str:
        return f"{self.severity.upper()}: {self.path}: {self.message}"


def _check_skill(skill, issues: list) -> None:
    path = skill.path

    for field_name in REQUIRED_FIELDS:
        value = getattr(skill, field_name)
        if value is None or value == "" or value == []:
            issues.append(
                Issue("error", path, f"missing or empty frontmatter field: {field_name}")
            )

    if skill.name:
        if not _KEBAB_RE.match(skill.name):
            issues.append(
                Issue("error", path, f"name is not kebab-case: {skill.name!r}")
            )
        if path is not None and skill.name != Path(path).parent.name:
            issues.append(
                Issue(
                    "error",
                    path,
                    f"name {skill.name!r} does not match folder "
                    f"{Path(path).parent.name!r}",
                )
            )

    if skill.category and path is not None:
        parent_category = Path(path).parent.parent.name
        if skill.category != parent_category:
            issues.append(
                Issue(
                    "error",
                    path,
                    f"category {skill.category!r} does not match parent "
                    f"folder {parent_category!r}",
                )
            )
        if skill.category not in KNOWN_CATEGORIES:
            issues.append(
                Issue("warning", path, f"unknown category: {skill.category!r}")
            )

    if skill.version and not _SEMVER_RE.match(skill.version):
        issues.append(
            Issue(
                "error",
                path,
                f"version is not semver-like (expected X.Y.Z): {skill.version!r}",
            )
        )

    if skill.description and len(skill.description) < 20:
        issues.append(
            Issue("warning", path, "description is very short (< 20 characters)")
        )

    for heading in REQUIRED_SECTIONS:
        content = skill.section(heading)
        if not content:
            issues.append(
                Issue("error", path, f"missing or empty required section: ## {heading}")
            )


def validate_library(skills_dir) -> list:
    """Validate every skill under *skills_dir*; returns Issue objects.

    An empty list means the library is valid. Errors are structural
    problems that should block a merge; warnings are advisory.
    """
    root = Path(skills_dir)
    issues: list = []
    if not root.is_dir():
        return [Issue("error", root, "skills directory does not exist")]

    files = find_skill_files(root)
    if not files:
        return [
            Issue(
                "error",
                root,
                "no skill files found (expected <category>/<skill-name>/SKILL.md)",
            )
        ]

    skills = []
    for file_path in files:
        try:
            skills.append(parse_skill_file(file_path))
        except (OSError, UnicodeDecodeError) as exc:
            issues.append(Issue("error", file_path, f"could not read file: {exc}"))

    for skill in skills:
        _check_skill(skill, issues)

    # Duplicate names.
    seen: dict = {}
    for skill in skills:
        if not skill.name:
            continue
        if skill.name in seen:
            issues.append(
                Issue(
                    "error",
                    skill.path,
                    f"duplicate skill name {skill.name!r} "
                    f"(also in {seen[skill.name]})",
                )
            )
        else:
            seen[skill.name] = skill.path

    # Broken cross-references.
    known_names = set(seen)
    for skill in skills:
        text = "\n".join([skill.description, skill.body])
        refs = set(_SKILL_REF_RE.findall(text)) | set(_WIKI_REF_RE.findall(text))
        for ref in sorted(refs):
            if ref not in known_names:
                issues.append(
                    Issue(
                        "error",
                        skill.path,
                        f"broken cross-reference to unknown skill: {ref!r}",
                    )
                )

    return sorted(issues, key=lambda i: (str(i.path), i.severity, i.message))
