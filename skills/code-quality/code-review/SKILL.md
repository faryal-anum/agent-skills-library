---
name: code-review
description: Review a diff for correctness, security, and maintainability when a change needs a thorough check before merging.
category: code-quality
version: 1.0.0
tags: [code-review, quality, pull-requests]
triggers: [review this code, review my pull request, check this diff]
---

# Code Review

## When to use
Use before merging any non trivial change, especially where correctness, security, data integrity, or public interfaces are involved. A good review catches defects the author is blind to and leaves the codebase easier to change than it was found.

## Inputs
- The diff plus the issue or specification describing intended behaviour
- Surrounding code: callers, tests, and similar patterns already in the codebase
- Risk context: data sensitivity, traffic level, migration or rollback constraints
- The team's conventions for style, error handling, and logging

## Workflow
1. Read the specification first and summarise what the change should do in one sentence.
2. Walk the diff file by file, checking each hunk against that intent.
3. Trace data flow for new inputs: validation, authorisation, encoding, and storage.
4. Look for failure modes: partial writes, retries, timeouts, empty results, and concurrent access.
5. Check tests actually cover the new behaviour and would fail without the change.
6. Assess naming, cohesion, and duplication; suggest extraction only where it reduces real complexity.
7. Separate blocking findings from suggestions, and explain the consequence of each blocking item.
8. Verify fixes by re-reading the updated diff rather than trusting the reply thread.

## Output format
Deliver findings grouped as blocking, should fix, and optional, each with file and line reference, the problem, why it matters, and a concrete suggested change. End with an overall verdict and any areas that could not be verified.

## Quality checks
- Every blocking comment names a concrete failure scenario, not a preference
- Security checks cover authorisation and input handling, not only syntax
- Suggestions respect existing codebase patterns instead of importing foreign style
- Test gaps are called out specifically, with the missing case named
- Praise for genuinely good decisions is included where earned, briefly

## Pitfalls
- Nitpicking formatting that an automated formatter should own
- Approving based on the description without reading the actual diff
- Requesting large refactors inside an urgent fix, expanding its risk
- Vague comments such as "this looks wrong" with no scenario or alternative
- Missing the deleted code, where removed validation often hides
