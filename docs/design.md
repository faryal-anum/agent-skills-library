# Design notes

How the Agent Skills Library format and tooling work, why they are shaped
this way, and where they deliberately stop.

## Format rationale

A skill is one Markdown file at `skills/<category>/<skill-name>/SKILL.md`
with a small frontmatter block and six fixed sections.

- **Markdown first.** Skills must be readable by humans in a pull request,
  diffable in git, and loadable by an agent without a build step. Markdown
  is the only format that satisfies all three with zero tooling.
- **Frontmatter is metadata, body is the playbook.** `name`, `category`,
  and `version` identify the skill; `description`, `tags`, and `triggers`
  exist for discovery (search and recommendation). Everything an agent
  needs to *execute* the skill lives in the body.
- **Triggers are user phrases, tags are topics.** A tag says what a skill
  is about (`pytest`); a trigger says what someone would ask for when they
  need it (`write unit tests`). Recommendation weighs both, but triggers
  are what make plain-language task matching work.
- **Six fixed sections.** *When to use* prevents misapplication, *Inputs*
  makes missing context explicit, *Workflow* is the ordered procedure,
  *Output format* makes results predictable, *Quality checks* gives the
  agent self-verification steps, and *Pitfalls* records failure modes that
  prose tutorials usually omit. A fixed skeleton also makes skills
  comparable and mechanically validatable.
- **A YAML subset, parsed by hand.** Skills only need scalars and inline
  lists (`[a, b]`). A ~100-line parser for that subset keeps the package
  dependency-free and installable anywhere Python runs, at the cost of not
  supporting full YAML (anchors, nested maps, multiline strings). Block
  lists and quoted scalars are supported as a courtesy; anything richer
  belongs in the body, not the frontmatter.
- **Explicit cross-references.** References use `` `skill:name` `` or
  `[[name]]`. Plain backticked words are everywhere in technical writing
  (`` `pytest` ``, `` `coverage` ``), so treating them as references would
  flood validation with false positives. The explicit prefix makes the
  check exact.

## Validation rules

`validate_library()` returns `Issue(severity, path, message)` objects.
Errors block; warnings advise. The CLI exits `1` if any error exists.

| Rule | Severity | Why |
| --- | --- | --- |
| Skills directory exists and contains `*/*/SKILL.md` files | error | An empty library is a setup mistake, not a valid state |
| Required fields present and non-empty (`name`, `description`, `category`, `version`, `tags`, `triggers`) | error | Discovery and identity break without them |
| `name` is kebab-case | error | Names double as folder names, CLI arguments, and reference targets |
| `name` matches its folder | error | Prevents drift between the filesystem and the catalog |
| `category` matches the parent folder | error | One source of truth for grouping |
| `version` is semver-like (`X.Y.Z`, optional suffix) | error | Skills evolve; consumers need a comparable version |
| `tags` and `triggers` non-empty | error | A skill nobody can find might as well not exist |
| All six sections present and non-empty | error | The fixed skeleton is the contract |
| No duplicate skill names | error | Names are unique identifiers for `show` and references |
| Cross-references resolve to real skills | error | Broken pointers mislead agents mid-task |
| Category is one of the eight known categories | warning | New categories are allowed, but should be a deliberate choice |
| Description at least 20 characters | warning | One-line descriptions carry search and listing quality |

Validation is structural, not semantic: it can prove a skill is well-formed
and discoverable, not that its advice is good. Content quality is a review
responsibility (see CONTRIBUTING.md).

## Recommendation scoring

`Catalog.recommend(task_text, limit=5)` ranks skills by weighted token
overlap between the task and each skill's discovery fields:

1. The task is tokenised (lowercase alphanumeric tokens, small stopword
   list removed: *the, write, please, …*).
2. Each field contributes `weight × matched tokens`:

   | Field | Weight | Rationale |
   | --- | ---: | --- |
   | name | 5 | The strongest identity signal |
   | tags | 4 | Author-chosen topic labels |
   | triggers | 4 | Author-chosen user phrasing |
   | category | 3 | Broad area match |
   | description | 1 | Useful, but incidental words are common |

3. Exact phrase bonuses reward full matches: a trigger or name phrase
   appearing verbatim in the task adds 8, a tag phrase adds 6. This is what
   lets "design a flutter screen" rank the matching skill decisively above
   skills that merely mention screens.
4. Only skills scoring above zero are returned, best first, ties broken by
   category then name so results are deterministic. Each result carries
   its score and matched terms, so the ranking is explainable rather than
   a black box.

`search()` is the stricter sibling: every query term must appear as a
substring of name, description, tags, triggers, or category, ranked by the
same field weights.

## Limitations, honestly

- **No semantics.** Token overlap cannot know that "flaky" relates to
  "intermittent" unless a trigger or tag says so. Synonym handling is on
  the roadmap; today, good triggers are the mitigation, which is why the
  validator insists they exist.
- **English-only tokenisation.** Tokens are `[a-z0-9]+`; other scripts are
  dropped. Skills and tasks in other languages will under-match.
- **Frontmatter subset.** Nested YAML, anchors, and multiline scalars are
  unsupported by design. A skill needing structured data should put a table
  or code block in its body.
- **Validation is structural.** It catches malformed, undiscoverable, and
  mislinked skills. It cannot judge whether a workflow is correct, current,
  or safe — that stays with reviewers.
- **Scores are relative, not calibrated.** A score of 20 is not "twice as
  relevant" as 10 in any measured sense; weights are hand-tuned heuristics,
  chosen so deliberate author signals (name, tags, triggers) beat incidental
  description words.
- **Catalog is a snapshot.** `catalog.json` is generated on demand and can
  go stale if skills change without regenerating it; CI validates the
  skills themselves, not the snapshot's freshness.
