---
name: results-interpretation
description: Interprets experimental results honestly, separating what the data shows from speculation and naming limitations and alternative explanations.
category: research
version: 1.0.0
tags: [interpretation, analysis, reporting, statistics]
triggers: [interpret these results, what do the results mean, write up findings]
---

# Results Interpretation

## When to use
Use when results are in and must become conclusions for a paper, report, or decision. Especially important when results are negative, mixed, or surprising.

## Inputs
- The pre-registered hypothesis, primary metric, and analysis plan
- Full results including variance, sample sizes, and failed or excluded runs
- Baseline results collected under identical conditions
- Known limitations of the data, instruments, and setting

## Workflow
1. Restate what was predicted before looking at outcomes, then place the observed result beside the prediction.
2. Report effect sizes with uncertainty intervals, not only significance verdicts; a tiny significant effect may not matter.
3. Check whether the result survives reasonable alternative analyses and outlier handling; fragile findings are labelled fragile.
4. Actively construct alternative explanations: confounds, measurement artefacts, selection effects, and chance.
5. Separate findings into three tiers: directly supported, suggestive, and speculative; write each tier in matching language.
6. State limitations concretely: what population, setting, or scale the conclusion does not cover.
7. End with what would change your mind: the follow-up evidence that would strengthen or overturn the interpretation.

## Output format
An interpretation section containing: prediction versus outcome summary, headline findings with effect sizes and intervals, alternative explanations considered and why they do or do not hold, limitations, and implications stated at the strength the evidence supports.

## Quality checks
- Every claim in the conclusion traces to a reported result
- Negative and null results are reported with the same prominence as positive ones
- Uncertainty is quantified wherever a number is compared
- Speculation is explicitly marked and never phrased as a finding

## Pitfalls
- Upgrading correlation to causation because the story is appealing
- Cherry-picking the subgroup or metric that worked and burying the rest
- Treating absence of significance as proof of no effect in an underpowered study
- Writing limitations as boilerplate instead of the specific threats that apply
- Generalising from a narrow sample to settings the study never touched
- Letting a preferred narrative decide which results get discussed
