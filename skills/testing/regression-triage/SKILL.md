---
name: regression-triage
description: Triage a newly failing test or behaviour regression to find the introducing change and decide the safest fix or revert.
category: testing
version: 1.0.0
tags: [testing, regression, triage]
triggers: [this test started failing, find the regression, what broke this]
---

# Regression Triage

## When to use
Use when something that previously passed now fails, in continuous integration or after a release. The goal is to identify the introducing change and its blast radius before attempting a fix, so the response is proportionate to the risk.

## Inputs
- The failing test name, error output, and the last known passing run or commit
- Recent changes in the affected area, including dependency and configuration updates
- Whether the failure is deterministic, environment specific, or intermittent
- Release timeline and whether users are already affected

## Workflow
1. Reproduce the failure locally on the current commit and confirm the exact error.
2. Check out the last known good commit and confirm the same test passes there.
3. Bisect between good and bad commits, running only the failing test at each step.
4. Inspect the introducing diff for the mechanism: changed condition, data shape, timing, or default.
5. Decide whether the test or the code is wrong by checking the intended contract, not just the diff.
6. Assess blast radius by searching for other callers of the changed behaviour.
7. Recommend fix forward, revert, or feature flag rollback, with reasoning tied to user impact.
8. Add or restore a regression test that fails on the bad commit and passes after the fix.

## Output format
Deliver a triage report with: reproduction steps, introducing commit and mechanism, verdict on whether code or test is wrong, affected areas, recommended action with risk, and the regression test added to prevent recurrence.

## Quality checks
- The failure is reproduced before any fix is proposed
- The introducing change is identified by bisection or evidence, not by guessing from commit titles
- The fix addresses the mechanism, not only the symptom in the failing test
- Related callers and data already written by the bad code are considered
- A regression test exists that would have caught the change at introduction time

## Pitfalls
- Updating the test to match new behaviour without checking which behaviour users depend on
- Fixing forward under time pressure when a clean revert is safer
- Bisecting with a flaky test, which produces a confident but wrong culprit
- Ignoring configuration, seed data, or dependency changes as possible causes
- Closing the incident without a test, guaranteeing the same regression returns
