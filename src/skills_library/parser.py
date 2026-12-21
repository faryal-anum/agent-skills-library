"""Dependency-free parsing of SKILL.md files.

A skill file is Markdown with a small YAML-style frontmatter block:

    ---
    name: unit-test-generation
    description: Generate focused unit tests for a module.
    category: testing
    version: 1.0.0
    tags: [testing, pytest]
    triggers: [write unit tests, add test coverage]
    ---

    ## When to use
    ...

Only the subset of YAML used by this project is supported: scalar
``key: value`` pairs, inline lists (``[a, b]``), quoted scalars, and
simple block lists (``- item`` lines under a key). That keeps the
package dependency-free while covering every skill in the library.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Union

PathLike = Union[str, Path]

REQUIRED_SECTIONS = (
    "When to use",
    "Inputs",
    "Workflow",
    "Output format",
    "Quality checks",
    "Pitfalls",
)

REQUIRED_FIELDS = ("name", "description", "category", "version", "tags", "triggers")

_HEADING_RE = re.compile(r"^##\s+(.+?)\s*$")
_KEY_VALUE_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$")


@dataclass
class Skill:
    """One parsed skill."""

    name: str = ""
    description: str = ""
    category: str = ""
    version: str = ""
    tags: list = field(default_factory=list)
    triggers: list = field(default_factory=list)
    sections: dict = field(default_factory=dict)
    path: object = None  # pathlib.Path or None for in-memory skills
    body: str = ""
    frontmatter: dict = field(default_factory=dict)

    def section(self, heading: str) -> str:
        """Return a section body by heading, case-insensitively."""
        wanted = heading.strip().lower()
        for key, value in self.sections.items():
            if key.strip().lower() == wanted:
                return value
        return ""

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "description": self.description,
            "category": self.category,
            "version": self.version,
            "tags": list(self.tags),
            "triggers": list(self.triggers),
            "sections": sorted(self.sections.keys()),
            "path": str(self.path) if self.path is not None else None,
        }


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1].strip()
    return value


def _parse_inline_list(value: str) -> list:
    """Parse ``[a, b, "c d"]`` into a list of strings."""
    inner = value.strip()[1:-1].strip()
    if not inner:
        return []
    items, current, quote = [], [], None
    for char in inner:
        if quote:
            if char == quote:
                quote = None
            else:
                current.append(char)
        elif char in ("'", '"'):
            quote = char
        elif char == ",":
            items.append("".join(current).strip())
            current = []
        else:
            current.append(char)
    items.append("".join(current).strip())
    return [item for item in items if item]


def parse_frontmatter(text: str):
    """Split *text* into (frontmatter dict, body).

    Returns an empty dict and the original text when there is no
    frontmatter block, so callers (especially the validator) can
    report the missing fields instead of crashing.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text

    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text

    data: dict = {}
    current_key = None
    for raw in lines[1:end]:
        line = raw.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        stripped = line.strip()
        # Block list item belonging to the previous key.
        if stripped.startswith("- ") and current_key is not None:
            existing = data.get(current_key)
            if not isinstance(existing, list):
                existing = [] if existing in ("", None) else [existing]
                data[current_key] = existing
            existing.append(_strip_quotes(stripped[2:]))
            continue
        match = _KEY_VALUE_RE.match(line)
        if not match:
            continue
        key, value = match.group(1).strip(), match.group(2).strip()
        current_key = key
        if value.startswith("[") and value.endswith("]"):
            data[key] = _parse_inline_list(value)
        elif value == "":
            data[key] = ""
        else:
            data[key] = _strip_quotes(value)

    body = "\n".join(lines[end + 1 :]).strip("\n")
    return data, body


def extract_sections(body: str) -> dict:
    """Extract ``## Heading`` sections into an ordered dict."""
    sections: dict = {}
    current = None
    buffer: list = []

    def flush():
        if current is not None:
            sections[current] = "\n".join(buffer).strip()

    for line in body.splitlines():
        match = _HEADING_RE.match(line)
        if match:
            flush()
            current = match.group(1).strip()
            buffer = []
        elif current is not None:
            buffer.append(line)
    flush()
    return sections


def _as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    text = str(value).strip()
    if text.startswith("[") and text.endswith("]"):
        return _parse_inline_list(text)
    return [text] if text else []


def parse_skill_text(text: str, path=None) -> Skill:
    """Parse skill Markdown from a string."""
    frontmatter, body = parse_frontmatter(text)
    return Skill(
        name=str(frontmatter.get("name", "") or "").strip(),
        description=str(frontmatter.get("description", "") or "").strip(),
        category=str(frontmatter.get("category", "") or "").strip(),
        version=str(frontmatter.get("version", "") or "").strip(),
        tags=_as_list(frontmatter.get("tags")),
        triggers=_as_list(frontmatter.get("triggers")),
        sections=extract_sections(body),
        path=Path(path) if path is not None else None,
        body=body,
        frontmatter=frontmatter,
    )


def parse_skill_file(path: PathLike) -> Skill:
    """Parse a SKILL.md file from disk.

    Raises FileNotFoundError if the file does not exist. Malformed or
    missing frontmatter yields a Skill with empty fields so the
    validator can report precise issues.
    """
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")
    return parse_skill_text(text, path=file_path)
