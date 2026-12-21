"""Demo: browse, search, and get recommendations from the real library.

Run from the repository root:

    PYTHONPATH=src python3 examples/demo.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from skills_library import load_catalog, validate_library  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"

SAMPLE_TASKS = [
    "write unit tests for a Python module and check the coverage",
    "design a clean Flutter screen for a mobile app",
]


def main() -> int:
    if not SKILLS_DIR.is_dir() or not any(SKILLS_DIR.glob("*/*/SKILL.md")):
        print(
            f"No skills found under {SKILLS_DIR}.\n"
            "Expected skills/<category>/<skill-name>/SKILL.md files. "
            "Add skills first, then run this demo again."
        )
        return 1

    catalog = load_catalog(SKILLS_DIR)

    print(f"Agent Skills Library: {len(catalog)} skills\n")
    print("Skills by category:")
    for category, count in catalog.categories().items():
        print(f"  {category:<16} {count}")

    print("\nSearch: 'testing'")
    for skill in catalog.search("testing")[:5]:
        print(f"  {skill.name} [{skill.category}]")

    for task in SAMPLE_TASKS:
        print(f"\nRecommendations for: {task!r}")
        results = catalog.recommend(task, limit=3)
        if not results:
            print("  (no match)")
        for rank, result in enumerate(results, start=1):
            print(
                f"  {rank}. {result.skill.name} "
                f"[{result.skill.category}] score={result.score:g}"
            )

    issues = validate_library(SKILLS_DIR)
    errors = [i for i in issues if i.severity == "error"]
    print(
        f"\nValidation: {len(errors)} error(s), "
        f"{len(issues) - len(errors)} warning(s)."
    )
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
