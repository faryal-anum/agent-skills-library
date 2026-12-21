---
name: prompt-evaluation
description: Evaluates prompt variants against a fixed test set with scored criteria to pick the version that is measurably better, not just better sounding.
category: ai-engineering
version: 1.0.0
tags: [prompting, evaluation, llm, testing]
triggers: [evaluate this prompt, compare prompt versions, prompt regression]
---

# Prompt Evaluation

## When to use
Use when changing a production prompt, choosing between prompt variants, or checking whether a model upgrade broke existing behaviour. Skip it for one-off drafting where output quality is judged by eye.

## Inputs
- Current prompt and each candidate variant, versioned as plain text
- A frozen test set of representative inputs, including edge and adversarial cases
- Scoring rubric: correctness, format compliance, tone, and refusal behaviour
- Model name, temperature, and any system instructions held constant across runs

## Workflow
1. Freeze the test set before looking at candidate outputs, so cases are not cherry-picked to favour a variant.
2. Define pass criteria per case in advance: exact checks where possible (JSON validity, required fields), rubric scores where judgement is needed.
3. Run every variant on every case with identical model settings; record raw outputs, latency, and token counts.
4. Score blind where feasible: shuffle outputs so the scorer does not know which variant produced each one.
5. Compare aggregate pass rates and per-category breakdowns, not just the overall average; a variant that wins on easy cases but fails safety cases loses.
6. Inspect the largest regressions case by case and classify the cause: instruction ambiguity, format drift, or model capability limit.
7. Ship the winner only if it beats the baseline on the categories that matter; otherwise keep the baseline and iterate on the failing category.

## Output format
A short report containing: the test set size and composition, a results table with one row per variant and one column per scoring category, the three most instructive failure examples with quoted output, and a clear recommendation naming the variant to ship or the next change to try.

## Quality checks
- Test set covers happy path, boundary inputs, malformed inputs, and attempts to override instructions
- Every score is traceable to a stored raw output, not a summary from memory
- Settings other than the prompt are identical across variants
- The recommendation states the margin of difference, not just the winner

## Pitfalls
- Tuning the prompt against the same cases used to judge it, which inflates scores
- Averaging away a severe failure category with many easy passes
- Changing model and prompt at the same time, making the cause of any shift unknowable
- Scoring with the same model family that generated the output without human spot checks
- Reporting only mean scores while hiding worst-case behaviour on critical inputs
- Letting the test set go stale as real user inputs drift away from it
