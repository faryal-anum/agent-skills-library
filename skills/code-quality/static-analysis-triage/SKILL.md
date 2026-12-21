---
name: static-analysis-triage
description: Triage static analysis and linter findings to fix real defects first and suppress false positives with documented justification.
category: code-quality
version: 1.0.0
tags: [static-analysis, linting, code-quality]
triggers: [triage linter warnings, static analysis findings, fix these warnings]
---

# Static Analysis Triage

## When to use
Use when a linter, type checker, or security scanner reports findings, especially after enabling a new tool on an existing codebase. The aim is a signal developers trust: real defects fixed, noise tuned away with reasons recorded.

## Inputs
- The full findings list with rule names, locations, and severity levels
- Tool configuration and which rules the team has already agreed to enforce
- Code context for each finding: reachability, data sensitivity, and existing guards
- Release pressure and whether findings block merging or only advise

## Workflow
1. Group findings by rule and count them; a flood from one rule usually signals a config choice.
2. Sample each group and classify: true defect, false positive, or style preference.
3. Rank true defects by impact: security and data loss first, then correctness, then maintainability.
4. Fix defects in small batches by rule so each change is easy to review and revert.
5. For false positives, suppress at the narrowest scope with a comment explaining why it is safe.
6. Tune configuration where a rule fights an established, deliberate codebase pattern.
7. Re-run the tool and confirm the count dropped for the right reasons, then wire it into continuous integration.

## Output format
Deliver a triage table per rule with counts and classification, the fixes applied, each suppression with its justification, configuration changes proposed, and the remaining backlog ordered by risk.

## Quality checks
- No blanket suppression of a whole file or rule without a recorded reason
- Security findings are verified in context rather than dismissed by severity label alone
- Fixes do not change behaviour beyond removing the reported defect
- Suppression comments state why the code is safe, not merely that the tool complained
- The tool runs in continuous integration so fixed findings cannot quietly return

## Pitfalls
- Fixing hundreds of style warnings while a handful of real defects wait
- Disabling a rule globally because fixing its findings felt tedious
- Suppressing with no comment, leaving the next reader unable to judge safety
- Trusting severity scores without checking whether the code path is reachable
- Reformatting entire files to satisfy a linter, burying the meaningful changes
