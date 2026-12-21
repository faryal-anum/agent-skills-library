"""Catalog loading, search, and task-based recommendation."""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from .parser import Skill, parse_skill_file

_TOKEN_RE = re.compile(r"[a-z0-9]+")

STOPWORDS = frozenset(
    """
    a an and are as at be by for from how i in into is it me my of on or
    please that the this to use using want we with write
    """.split()
)

# Field weights for recommendation scoring. Name, tag, and trigger hits
# are deliberate signals chosen by the skill author, so they outweigh
# incidental description matches.
WEIGHTS = {"name": 5, "tags": 4, "triggers": 4, "category": 3, "description": 1}
PHRASE_BONUSES = {"name": 8, "tags": 6, "triggers": 8}


def tokenize(text: str) -> list:
    """Lowercase alphanumeric tokens, minus stopwords."""
    return [t for t in _TOKEN_RE.findall((text or "").lower()) if t not in STOPWORDS]


@dataclass
class ScoredSkill:
    """A skill plus its recommendation score and matched terms."""

    skill: Skill
    score: float
    matched_terms: list = field(default_factory=list)

    @property
    def name(self) -> str:
        return self.skill.name


class Catalog:
    """An in-memory collection of skills."""

    def __init__(self, skills=None, skills_dir=None):
        self._skills = sorted(
            list(skills or []), key=lambda s: (s.category, s.name)
        )
        self.skills_dir = Path(skills_dir) if skills_dir is not None else None

    def __len__(self) -> int:
        return len(self._skills)

    def __iter__(self):
        return iter(self._skills)

    def all(self) -> list:
        return list(self._skills)

    def get(self, name: str):
        """Return the skill with exactly this name, or None."""
        wanted = (name or "").strip().lower()
        for skill in self._skills:
            if skill.name.lower() == wanted:
                return skill
        return None

    def categories(self) -> dict:
        """Category name -> count, sorted by category name."""
        return dict(sorted(Counter(s.category for s in self._skills).items()))

    def by_category(self, category: str) -> list:
        wanted = (category or "").strip().lower()
        return [s for s in self._skills if s.category.lower() == wanted]

    def by_tag(self, tag: str) -> list:
        wanted = (tag or "").strip().lower()
        return [
            s for s in self._skills if wanted in [t.lower() for t in s.tags]
        ]

    def search(self, keyword: str) -> list:
        """Substring search over name, description, tags, and triggers.

        Every whitespace-separated term must appear somewhere in those
        fields. Results are ranked by weighted field hits, then name.
        """
        terms = [t.lower() for t in (keyword or "").split() if t.strip()]
        if not terms:
            return []
        results = []
        for skill in self._skills:
            fields = {
                "name": skill.name.lower(),
                "tags": " ".join(skill.tags).lower(),
                "triggers": " ".join(skill.triggers).lower(),
                "category": skill.category.lower(),
                "description": skill.description.lower(),
            }
            combined = " ".join(fields.values())
            if not all(term in combined for term in terms):
                continue
            score = sum(
                WEIGHTS[field_name]
                for term in terms
                for field_name, text in fields.items()
                if term in text
            )
            results.append((score, skill))
        results.sort(key=lambda pair: (-pair[0], pair[1].category, pair[1].name))
        return [skill for _, skill in results]

    def recommend(self, task_text: str, limit: int = 5) -> list:
        """Rank skills for a free-text task description.

        Scoring is token overlap between the task and each skill's
        fields, weighted per field (see WEIGHTS), plus a bonus when a
        full trigger/tag/name phrase appears in the task text.
        Returns ScoredSkill objects, best first, score > 0 only.
        """
        task = (task_text or "").lower()
        task_tokens = set(tokenize(task_text))
        if not task_tokens or limit <= 0:
            return []
        scored = []
        for skill in self._skills:
            field_tokens = {
                "name": set(tokenize(skill.name.replace("-", " "))),
                "tags": set(tokenize(" ".join(skill.tags))),
                "triggers": set(tokenize(" ".join(skill.triggers))),
                "category": set(tokenize(skill.category.replace("-", " "))),
                "description": set(tokenize(skill.description)),
            }
            score = 0.0
            matched = set()
            for field_name, tokens in field_tokens.items():
                hits = task_tokens & tokens
                if hits:
                    score += WEIGHTS[field_name] * len(hits)
                    matched |= hits
            # Exact phrase bonuses.
            phrases = {
                "name": [skill.name.replace("-", " ")],
                "tags": [t.lower() for t in skill.tags],
                "triggers": [t.lower() for t in skill.triggers],
            }
            for field_name, values in phrases.items():
                for phrase in values:
                    if len(phrase) > 2 and phrase in task:
                        score += PHRASE_BONUSES[field_name]
            if score > 0:
                scored.append(
                    ScoredSkill(
                        skill=skill,
                        score=score,
                        matched_terms=sorted(matched),
                    )
                )
        scored.sort(
            key=lambda r: (-r.score, r.skill.category, r.skill.name)
        )
        return scored[:limit]

    def build_catalog_dict(self) -> dict:
        """A JSON-serialisable snapshot of the whole library."""
        skills = []
        for skill in self._skills:
            entry = skill.to_dict()
            if skill.path is not None and self.skills_dir is not None:
                try:
                    entry["path"] = str(
                        Path(skill.path).relative_to(self.skills_dir.parent)
                    )
                except ValueError:
                    entry["path"] = str(skill.path)
            skills.append(entry)
        return {
            "name": "agent-skills-library",
            "version": "1.0.0",
            "total_skills": len(skills),
            "categories": self.categories(),
            "skills": skills,
        }

    def write_catalog_json(self, path) -> Path:
        """Write build_catalog_dict() as pretty JSON; returns the path."""
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(self.build_catalog_dict(), indent=2) + "\n",
            encoding="utf-8",
        )
        return target


def find_skill_files(skills_dir) -> list:
    """All skills/<category>/<skill-name>/SKILL.md files, sorted."""
    root = Path(skills_dir)
    if not root.is_dir():
        return []
    return sorted(root.glob("*/*/SKILL.md"))


def load_catalog(skills_dir) -> Catalog:
    """Load every skill under *skills_dir* into a Catalog."""
    root = Path(skills_dir)
    skills = [parse_skill_file(path) for path in find_skill_files(root)]
    return Catalog(skills, skills_dir=root)
