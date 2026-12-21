---
name: flaky-test-diagnosis
description: Diagnose an intermittently failing test to find its nondeterminism source and make it reliable without weakening its assertions.
category: testing
version: 1.0.0
tags: [testing, flaky-tests, reliability]
triggers: [this test is flaky, intermittent test failure, test passes locally fails in CI]
---

# Flaky Test Diagnosis

## When to use
Use when a test passes and fails on the same code without changes. Flaky tests erode trust in the whole suite, so treat the nondeterminism as a defect in the test or the code, never as noise to retry away permanently.

## Inputs
- Failure history: frequency, environments, error messages, and whether failures cluster
- The test source, its fixtures, and any shared state it touches
- Parallelism settings, test ordering, and resource limits in the failing environment
- Recent changes to timing, concurrency, or external services the test depends on

## Workflow
1. Capture several failure outputs and compare them; different errors suggest different causes.
2. Classify the likely source: timing, ordering, shared state, randomness, network, or resource contention.
3. Reproduce by running the test repeatedly, in parallel, and in shuffled order locally.
4. Isolate by running the test alone; passing alone but failing in suite points to pollution or ordering.
5. Instrument the suspect area: log timestamps, seeds, and the state other tests leave behind.
6. Fix the root cause: inject a fake clock, seed randomness, await conditions instead of sleeping, or isolate state.
7. Verify with many consecutive runs in the original failing configuration before declaring it fixed.

## Output format
Deliver a diagnosis naming the nondeterminism source with evidence, the fix applied, before and after run counts, and any quarantine decision with an owner and expiry if the fix must wait.

## Quality checks
- The fix removes the source of nondeterminism rather than adding retries or longer sleeps
- Assertions remain as strong as before; no expectation was loosened to pass
- Verification includes repeated and parallel runs, not a single green run
- Shared fixtures are reset or scoped so neighbouring tests cannot interfere
- If quarantined, the test is tracked with an owner and a removal date

## Pitfalls
- Adding automatic retries, which hides real race conditions in production code
- Sleeping for a fixed duration instead of waiting for an observable condition
- Assuming local passes mean the test is fine when CI has fewer resources
- Deleting the test instead of fixing it, losing the coverage it provided
- Fixing one flaky test while the shared fixture keeps breaking others
