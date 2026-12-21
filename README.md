# Agent Skills Library

[![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-25-818cf8.svg)](skills/)
[![Tests](https://img.shields.io/badge/tests-unittest-22d3ee.svg)](tests/)

![Agent Skills Library catalog board](assets/catalog-board.svg)

A curated library of **25 reusable skills for AI coding agents**, plus a
dependency-free Python package to browse, search, validate, and recommend
them. Each skill is a plain Markdown file with structured frontmatter and a
consistent six-section body, so both humans and agents can read, diff, and
reuse it without special tooling.

Reusable agent skills are trending for a practical reason: a good prompt
written once in a chat disappears, while a skill file captures the workflow,
inputs, output shape, quality checks, and known pitfalls in a form that can
be versioned, reviewed, tested, and loaded again on the next task. As agents
take on longer, more specialised work, teams increasingly want that know-how
in small, composable, inspectable units rather than buried in one-off
conversations — this repository is a working example of that pattern, with
the tooling to keep the collection honest as it grows.

## Categories

| Category | Skills | Focus |
| --- | ---: | --- |
| testing | 4 | Test generation, coverage, and test-suite health |
| code-quality | 4 | Reviews, refactoring, and maintainability |
| debugging | 3 | Reproducing, isolating, and fixing defects |
| ai-engineering | 4 | Building and verifying AI-powered features |
| mobile-ui | 3 | Mobile screen design and interface polish |
| research | 3 | Reading, comparing, and synthesising sources |
| devops | 2 | Delivery pipelines and operational checks |
| security | 2 | Threat-aware design and review |
| **Total** | **25** | |

## Featured skills

| Skill | Category | What it does |
| --- | --- | --- |
| `unit-test-generation` | testing | Generate focused unit tests with real assertions, not filler |
| `llm-output-verification` | ai-engineering | Verify model output against checks before it ships |
| `flutter-screen-design` | mobile-ui | Design clean, consistent Flutter screens |
| `agent-guardrails-design` | ai-engineering | Design boundaries and guardrails an agent can actually follow |

## Quickstart

No dependencies. Python 3.11 or newer.

```bash
git clone <this-repo>
cd agent-skills-library

# Browse everything, grouped by category
PYTHONPATH=src python3 -m skills_library.cli list

# One category only
PYTHONPATH=src python3 -m skills_library.cli list --category testing

# Search name, description, tags, and triggers
PYTHONPATH=src python3 -m skills_library.cli search flutter

# Read a skill in full
PYTHONPATH=src python3 -m skills_library.cli show unit-test-generation

# Recommend skills for a task described in plain words
PYTHONPATH=src python3 -m skills_library.cli recommend "write unit tests for my module"

# Validate every skill file
PYTHONPATH=src python3 -m skills_library.cli validate

# Export catalog.json
PYTHONPATH=src python3 -m skills_library.cli build-catalog
```

Prefer an installed command? `pip install .` provides the same CLI as
`skills-library`:

```bash
skills-library recommend "design a clean Flutter screen"
```

Or use the Python API:

```python
from skills_library import load_catalog

catalog = load_catalog("skills")
print(catalog.categories())
for result in catalog.recommend("verify the model output before release"):
    print(result.skill.name, result.score, result.matched_terms)
```

`examples/demo.py` runs the same flow end to end against the real library.

## Skill format

Every skill lives at `skills/<category>/<skill-name>/SKILL.md`:

```markdown
---
name: unit-test-generation
description: Generate focused unit tests for a module, with real assertions.
category: testing
version: 1.0.0
tags: [testing, pytest, coverage]
triggers: [write unit tests, add test coverage]
---

## When to use
...

## Inputs
...

## Workflow
...

## Output format
...

## Quality checks
...

## Pitfalls
...
```

The six sections are always the same, in the same order. `tags` and
`triggers` drive search and recommendation: triggers are the phrases a user
might actually say when they need the skill. Cross-references to other
skills use the explicit form `` `skill:other-name` `` or `[[other-name]]`
so the validator can check them without guessing.

## How to add a skill

1. Pick a category folder under `skills/` (or propose a new one).
2. Create `skills/<category>/<kebab-case-name>/SKILL.md` using the format
   above. The `name` must match the folder and `category` must match the
   parent folder.
3. Write all six sections with concrete, checkable content — real inputs,
   an ordered workflow, an explicit output shape, quality checks an agent
   can self-verify, and pitfalls from practice.
4. Run the validator and the tests:

   ```bash
   PYTHONPATH=src python3 -m skills_library.cli validate
   PYTHONPATH=src python3 -m unittest discover -s tests
   ```

5. Regenerate the catalog with `build-catalog` and open a pull request.
   See [CONTRIBUTING.md](CONTRIBUTING.md) for the full checklist.

## Architecture

```mermaid
flowchart LR
    A["skills/&lt;category&gt;/&lt;name&gt;/SKILL.md"] --> B["parser.py<br/>frontmatter + sections"]
    B --> C["catalog.py<br/>search · filter · recommend"]
    B --> D["validator.py<br/>structural checks"]
    C --> E["cli.py<br/>list · search · show<br/>recommend · build-catalog"]
    D --> E
    C --> F["catalog.json"]
    E --> G["terminal output"]
```

The package is intentionally small and dependency-free: a hand-written
frontmatter parser for the exact YAML subset skills use, a catalog with
weighted token-overlap recommendation, a structural validator, and an
`argparse` CLI. Design choices and their limits are documented in
[docs/design.md](docs/design.md).

## Validation

`skills-library validate` checks every skill file for:

- all required frontmatter fields (`name`, `description`, `category`,
  `version`, `tags`, `triggers`) present and non-empty;
- `name` in kebab-case and matching its folder, `category` matching the
  parent folder, and a semver-like `version`;
- all six required sections present and non-empty;
- no duplicate skill names;
- no broken cross-references (`` `skill:name` `` or `[[name]]` pointing at
  a skill that does not exist).

Exit code is `0` when the library is valid and `1` when there are errors,
so it drops straight into CI — the included GitHub Actions workflow runs
the test suite on Python 3.11 and 3.12 and then validates the library.

## Roadmap

- [ ] Richer recommendation: synonym expansion for common trigger phrases
- [ ] `skills-library new` scaffolding command for contributors
- [ ] Per-skill examples folder convention, checked by the validator
- [ ] Optional JSON schema export for editor tooling
- [ ] More skills in devops and security to balance the catalog

## License

MIT — see [LICENSE](LICENSE). Use the skills, fork the format, and adapt
the tooling freely.
