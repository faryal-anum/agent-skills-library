---
name: root-cause-analysis
description: Find the root cause of a bug or incident through hypothesis driven investigation when symptoms alone do not reveal the fix.
category: debugging
version: 1.0.0
tags: [debugging, root-cause, incidents]
triggers: [find the root cause, why is this happening, debug this bug]
---

# Root Cause Analysis

## When to use
Use when a defect or incident needs explanation, not just a patch: repeated failures, unclear triggers, or fixes that keep moving the symptom. The discipline is to prove a mechanism before changing code, so the fix lands where the fault lives.

## Inputs
- Precise symptom: error text, affected users or requests, start time, and frequency
- Recent changes to code, configuration, data, and dependencies near the onset
- Logs, metrics, and traces covering both failing and succeeding cases
- A way to reproduce, or the closest available approximation with its limits noted

## Workflow
1. State the symptom in measurable terms and separate observation from interpretation.
2. Build a timeline aligning onset with changes, traffic shifts, and external events.
3. List competing hypotheses and what evidence would confirm or refute each one.
4. Test the cheapest discriminating check first, such as comparing failing and passing inputs.
5. Narrow the fault by bisecting inputs, time range, or code path until one mechanism remains.
6. Reproduce the failure with the smallest case that still triggers it.
7. Fix the mechanism, then verify the reproduction passes and neighbouring cases still behave.
8. Record contributing factors and a guard, such as a test or alert, that catches recurrence early.

## Output format
Deliver an analysis with: symptom summary, timeline, hypotheses considered and evidence against each rejected one, confirmed root cause with proof, fix applied, and follow up guards with owners.

## Quality checks
- The claimed cause explains all observed symptoms, including timing and scope
- Removing or reverting the cause makes the reproduction stop failing
- Correlation with a recent change is supported by a mechanism, not timing alone
- The fix is verified against the original reproduction, not a substitute case
- Contributing factors are distinguished from the triggering cause

## Pitfalls
- Jumping to the first plausible explanation and searching only for confirming evidence
- Fixing the symptom in one caller while other paths keep hitting the fault
- Changing several variables at once, leaving no idea which one mattered
- Treating absence of logs as absence of the event
- Closing without a regression test or monitor, so the same fault returns silently
