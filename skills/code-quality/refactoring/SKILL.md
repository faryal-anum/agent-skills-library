---
name: refactoring
description: Refactor existing code to improve structure without changing behaviour when complexity is slowing down safe changes.
category: code-quality
version: 1.0.0
tags: [refactoring, maintainability, clean-code]
triggers: [refactor this, clean up this code, simplify this function]
---

# Refactoring

## When to use
Use when code works but resists change: long functions, duplicated logic, tangled conditionals, or names that mislead. Refactoring preserves observable behaviour; if behaviour must change, separate that into its own step with its own tests.

## Inputs
- The code to improve and the specific pain it causes, not a general wish for tidiness
- Existing tests covering the area, or a plan to add characterisation tests first
- Callers and public interfaces that must remain stable
- Constraints: performance sensitive paths, frozen APIs, or pending merges in the same files

## Workflow
1. Pin current behaviour with tests at the level users observe, including awkward edge cases.
2. Name the smell precisely: duplication, long method, feature envy, primitive obsession, or similar.
3. Choose the smallest transformation that addresses it, such as extract function or rename.
4. Apply one transformation at a time and run tests after each step.
5. Keep the diff reviewable; commit mechanical renames separately from logic moves.
6. Stop when the original pain is relieved, even if further polish is possible.
7. Re-run the full relevant suite and compare behaviour against the pinned tests.

## Output format
Deliver the refactored code with a summary listing each transformation, why it was chosen, confirmation that behaviour is unchanged, and test results before and after. Flag any behaviour difference discovered along the way instead of silently fixing it.

## Quality checks
- Tests pass before and after with no assertion weakened to fit the new structure
- Public interfaces and error behaviour remain identical unless explicitly agreed
- Each step is small enough to revert independently if something breaks
- New names describe intent in the domain language of the codebase
- No unrelated cleanup rides along to inflate the diff

## Pitfalls
- Refactoring without tests, turning a cleanup into a rewrite with hidden regressions
- Mixing behaviour changes into the same commit, making review and rollback hard
- Abstracting after the first duplication, creating indirection nobody needs yet
- Chasing style preferences while the structural problem remains untouched
- Renaming widely used symbols without updating documentation and callers
