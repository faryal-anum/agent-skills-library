# Contributing

Thanks for helping grow the Agent Skills Library. Contributions are new
skills, improvements to existing skills, and fixes or features in the
Python tooling.

## Adding or improving a skill

1. **Check for overlap first.** Run
   `PYTHONPATH=src python3 -m skills_library.cli search <topic>` and
   `recommend "<your task>"`. If a skill nearly covers it, improve that
   skill instead of adding a near-duplicate.
2. **Create the file** at `skills/<category>/<kebab-case-name>/SKILL.md`
   with the standard frontmatter (`name`, `description`, `category`,
   `version`, `tags`, `triggers`) and all six sections: *When to use*,
   *Inputs*, *Workflow*, *Output format*, *Quality checks*, *Pitfalls*.
   See the format example in the README.
3. **Write for execution, not inspiration.** Concrete inputs, an ordered
   workflow, an explicit output shape, quality checks an agent can
   self-verify, and pitfalls that come from real failure modes. Prefer
   "run X and check Y" over "be careful".
4. **Choose triggers like a user.** Triggers are phrases someone would
   actually type when they need this skill (`write unit tests`), not topic
   labels — those belong in `tags`.
5. **Cross-reference explicitly** with `` `skill:other-name` `` or
   `[[other-name]]` when another skill is genuinely relevant.
6. **Bump the version** when you change an existing skill's behaviour:
   patch for wording, minor for added steps, major for a changed output
   contract.
7. **Validate and regenerate the catalog:**

   ```bash
   PYTHONPATH=src python3 -m skills_library.cli validate
   PYTHONPATH=src python3 -m skills_library.cli build-catalog
   ```

## Working on the tooling

- Python 3.11+, standard library only. New dependencies need a strong
  justification — dependency-free is a feature of this project.
- Run the tests before opening a pull request:

  ```bash
  PYTHONPATH=src python3 -m unittest discover -s tests
  ```

- New behaviour needs new tests. Tests must use temporary fixture skills,
  never the real `skills/` content, so the suite stays fast and stable as
  the catalog changes.
- Keep the CLI contract stable: exit `0` on success, `1` on validation
  errors or not-found, `2` on bad input.

## Pull requests

- One skill (or one tooling change) per pull request keeps review honest.
- Describe what task the skill serves and how you tested that an agent
  following it produces the promised output.
- CI must pass: unit tests on Python 3.11 and 3.12, plus library
  validation.

## Code of conduct

Be kind, be specific, and review the work rather than the person.
