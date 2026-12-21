"""Command line interface for the Agent Skills Library.

Exit codes: 0 success, 1 validation errors or not found, 2 bad input
(argparse also exits with 2 on malformed arguments).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .catalog import load_catalog
from .validator import validate_library


def default_skills_dir() -> Path:
    """Resolve the skills directory when --skills-dir is not given.

    Prefers ``./skills`` relative to the current working directory,
    then ``skills/`` at the repository root relative to this package
    (``src/skills_library/cli.py`` -> repo root is two levels up).
    """
    cwd_skills = Path.cwd() / "skills"
    if cwd_skills.is_dir():
        return cwd_skills
    repo_skills = Path(__file__).resolve().parents[2] / "skills"
    if repo_skills.is_dir():
        return repo_skills
    return cwd_skills


def _add_skills_dir(parser: argparse.ArgumentParser, suppress_default=False) -> None:
    parser.add_argument(
        "--skills-dir",
        # SUPPRESS on subparsers so a value given before the subcommand
        # is not overwritten by the subparser default.
        default=argparse.SUPPRESS if suppress_default else None,
        help="path to the skills/ directory (default: ./skills or repo skills/)",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skills-library",
        description="Browse, search, validate, and get recommendations "
        "from a library of reusable agent skills.",
    )
    _add_skills_dir(parser)
    sub = parser.add_subparsers(dest="command")

    common = argparse.ArgumentParser(add_help=False)
    _add_skills_dir(common, suppress_default=True)

    p_list = sub.add_parser("list", parents=[common], help="list skills")
    p_list.add_argument("--category", default=None, help="only this category")

    p_search = sub.add_parser(
        "search", parents=[common], help="search name, description, tags, triggers"
    )
    p_search.add_argument("query", nargs="+", help="search terms")

    p_show = sub.add_parser("show", parents=[common], help="show one skill in full")
    p_show.add_argument("name", help="skill name, e.g. unit-test-generation")

    sub.add_parser("validate", parents=[common], help="validate the whole library")

    p_rec = sub.add_parser(
        "recommend", parents=[common], help="recommend skills for a task"
    )
    p_rec.add_argument("task", nargs="+", help="task description in plain words")
    p_rec.add_argument("--limit", type=int, default=5, help="max results (default 5)")

    p_build = sub.add_parser(
        "build-catalog", parents=[common], help="write catalog.json"
    )
    p_build.add_argument(
        "--output",
        default=None,
        help="output path (default: catalog.json next to skills/)",
    )
    return parser


def _resolve_skills_dir(args) -> Path:
    # --skills-dir may appear before or after the subcommand; the
    # subcommand-level value wins when both are present. argparse
    # stores both under the same dest, with the subparser default of
    # None overwriting the top-level value, so merge defensively via
    # the raw attribute only when set.
    value = getattr(args, "skills_dir", None)
    return Path(value) if value else default_skills_dir()


def _print_skill_line(skill) -> None:
    print(f"{skill.name:<36} [{skill.category}]  {skill.description}")


def _load_or_report(skills_dir: Path):
    catalog = load_catalog(skills_dir)
    if len(catalog) == 0:
        print(
            f"No skills found under {skills_dir} "
            "(expected <category>/<skill-name>/SKILL.md).",
            file=sys.stderr,
        )
        return None
    return catalog


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help(sys.stderr)
        return 2

    skills_dir = _resolve_skills_dir(args)

    if args.command == "validate":
        issues = validate_library(skills_dir)
        errors = [i for i in issues if i.severity == "error"]
        warnings = [i for i in issues if i.severity == "warning"]
        for issue in issues:
            print(issue)
        if errors:
            print(
                f"Validation failed: {len(errors)} error(s), "
                f"{len(warnings)} warning(s)."
            )
            return 1
        catalog = load_catalog(skills_dir)
        print(
            f"Validation passed: {len(catalog)} skill(s), "
            f"{len(warnings)} warning(s)."
        )
        return 0

    catalog = _load_or_report(skills_dir)
    if catalog is None:
        return 1

    if args.command == "list":
        skills = (
            catalog.by_category(args.category) if args.category else catalog.all()
        )
        if not skills:
            print(f"No skills in category {args.category!r}.", file=sys.stderr)
            return 1
        current = None
        for skill in skills:
            if skill.category != current:
                current = skill.category
                print(f"\n{current} ({len(catalog.by_category(current))})")
            _print_skill_line(skill)
        print(f"\n{len(skills)} skill(s) shown, {len(catalog)} total.")
        return 0

    if args.command == "search":
        query = " ".join(args.query).strip()
        if not query:
            print("Search query must not be empty.", file=sys.stderr)
            return 2
        results = catalog.search(query)
        if not results:
            print(f"No skills matched {query!r}.", file=sys.stderr)
            return 1
        for skill in results:
            _print_skill_line(skill)
        print(f"\n{len(results)} match(es) for {query!r}.")
        return 0

    if args.command == "show":
        skill = catalog.get(args.name)
        if skill is None:
            print(f"Skill not found: {args.name}", file=sys.stderr)
            print(
                "Run 'skills-library list' to see available skills.",
                file=sys.stderr,
            )
            return 1
        print(f"# {skill.name}  (v{skill.version})")
        print(f"Category: {skill.category}")
        print(f"Description: {skill.description}")
        print(f"Tags: {', '.join(skill.tags)}")
        print(f"Triggers: {', '.join(skill.triggers)}")
        for heading, content in skill.sections.items():
            print(f"\n## {heading}\n{content}")
        return 0

    if args.command == "recommend":
        task = " ".join(args.task).strip()
        if not task:
            print("Task text must not be empty.", file=sys.stderr)
            return 2
        if args.limit < 1:
            print("--limit must be at least 1.", file=sys.stderr)
            return 2
        results = catalog.recommend(task, limit=args.limit)
        if not results:
            print(f"No skill matched task {task!r}.", file=sys.stderr)
            return 1
        print(f"Recommended skills for: {task}\n")
        for rank, result in enumerate(results, start=1):
            skill = result.skill
            matched = ", ".join(result.matched_terms) or "-"
            print(
                f"{rank}. {skill.name} [{skill.category}] "
                f"score={result.score:g} matched: {matched}"
            )
            print(f"   {skill.description}")
        return 0

    if args.command == "build-catalog":
        if args.output:
            output = Path(args.output)
        elif skills_dir.name == "skills":
            output = skills_dir.parent / "catalog.json"
        else:
            output = Path.cwd() / "catalog.json"
        written = catalog.write_catalog_json(output)
        print(f"Wrote {written} ({len(catalog)} skills).")
        return 0

    parser.print_help(sys.stderr)  # pragma: no cover - unreachable
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
