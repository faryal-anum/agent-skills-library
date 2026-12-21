---
name: experiment-design
description: Designs a controlled experiment with defined variables, baselines, metrics, and analysis plan fixed before data collection.
category: research
version: 1.0.0
tags: [experiment-design, methodology, statistics, evaluation]
triggers: [design an experiment, plan the evaluation, experimental setup]
---

# Experiment Design

## When to use
Use before running any study or benchmark whose result will support a claim. Designing after seeing data invites bias that no analysis can remove.

## Inputs
- The claim or hypothesis stated in a form that evidence could refute
- Variables you will manipulate, measure, and hold constant
- Available data, participants, or compute, and their known limitations
- The decision the result will inform, which sets the required strength of evidence

## Workflow
1. State the hypothesis and the primary metric that will judge it; one primary metric, chosen in advance.
2. Choose baselines that a sceptical reader would demand, including the strongest simple alternative, not only weak ones.
3. Define controls: what stays identical across conditions, how randomisation or ordering effects are handled, and what is logged.
4. Estimate required sample size or repetitions from expected variance; underpowered designs waste the whole run.
5. Write the analysis plan before collecting data: tests, comparisons, handling of outliers and missing values.
6. Pilot the full pipeline on a small slice to catch instrumentation bugs while they are still cheap.
7. Freeze the protocol, then run; log every deviation from the plan with its reason as it happens.

## Output format
An experiment protocol containing: hypothesis and primary metric, conditions and baselines with justification, controls and randomisation, sample size rationale, step-by-step procedure, pre-registered analysis plan, and threats to validity with mitigations.

## Quality checks
- The primary metric and analysis were fixed before data collection
- Baselines are strong enough that beating them is meaningful
- Repetitions are sufficient to distinguish signal from run-to-run variance
- Every deviation during execution is logged, not silently absorbed

## Pitfalls
- Selecting the metric that looks best after seeing results
- Comparing against a deliberately or accidentally weakened baseline
- Changing conditions mid-run and pooling the data anyway
- Reporting averages without variance, hiding instability behind a single number
- Running conditions at different times under different conditions and comparing them directly
- Leaving data collection scripts unversioned, so the run cannot be repeated
