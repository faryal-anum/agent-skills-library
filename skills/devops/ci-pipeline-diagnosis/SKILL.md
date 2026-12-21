---
name: ci-pipeline-diagnosis
description: Diagnoses a failing CI pipeline by isolating whether the cause is code, configuration, environment, or flakiness.
category: devops
version: 1.0.0
tags: [ci, pipelines, debugging, automation]
triggers: [ci is failing, pipeline broken, debug the build]
---

# CI Pipeline Diagnosis

## When to use
Use when a pipeline fails and the cause is not obvious from the first error line, or when failures are intermittent and eroding trust in the signal.

## Inputs
- The failing run logs with timestamps, plus the last passing run for comparison
- Recent changes: commits, dependency updates, pipeline configuration edits
- Pipeline definition and runner environment details
- History of the same job: failure rate and pattern over recent weeks

## Workflow
1. Read the first real error, not the cascade after it; most pipelines fail at one point and complain many times.
2. Diff against the last green run: code, dependencies, configuration, and runner image changes since then.
3. Reproduce locally or in a clean environment with the same commands and versions the pipeline uses.
4. Classify the failure: deterministic code or config error, environment drift, external service outage, or flaky test.
5. For flakiness, rerun the isolated failing test repeatedly and check for order dependence, shared state, timing, and network reliance.
6. Fix the root cause, not the symptom; pinning versions, isolating tests, or repairing configuration beats adding retries.
7. Verify with consecutive green runs and monitor the job failure rate afterwards to confirm the fix held.

## Output format
A diagnosis note containing: the failing stage and first error, classification of the cause with evidence, what changed since the last green run, the fix applied or recommended, and how it was verified.

## Quality checks
- The identified cause explains the observed failure pattern, including intermittency if present
- The fix was verified by repeated runs, not a single lucky pass
- Retries, if added, are scoped and logged rather than masking the failure silently
- Environment versions in CI are pinned or explicitly tracked after the incident

## Pitfalls
- Re-running until green and closing the ticket without a cause
- Blaming flakiness without reproducing the failure in isolation
- Fixing the last error in the log instead of the first
- Letting local and CI environments drift until local success proves nothing
- Adding blanket retries that convert real failures into slow, silent passes
- Leaving the pipeline so slow that engineers stop waiting for its verdict
