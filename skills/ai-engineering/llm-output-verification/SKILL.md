---
name: llm-output-verification
description: Verifies LLM output for factual accuracy, format compliance, and internal consistency before it reaches users or downstream systems.
category: ai-engineering
version: 1.0.0
tags: [verification, hallucination, validation, llm]
triggers: [verify this output, check for hallucinations, validate llm response]
---

# LLM Output Verification

## When to use
Use when model output feeds a user-facing answer, a database, an API call, or any step where an undetected error is expensive. Scale the depth to the cost of being wrong.

## Inputs
- The raw model output and the prompt or source material it was derived from
- The expected schema or format, if the output is structured
- Ground truth sources: documents, records, or APIs the claims can be checked against
- A severity policy defining which errors block release and which only warn

## Workflow
1. Validate structure first: parse the output, check required fields, types, ranges, and allowed values; reject early on schema failure.
2. Extract atomic claims from free text: names, numbers, dates, citations, and causal statements each become a checkable unit.
3. Check each claim against its source; mark it supported, contradicted, or unverifiable rather than forcing a binary verdict.
4. Test internal consistency: totals against line items, dates against each other, and conclusions against the evidence the output itself cites.
5. Verify citations actually exist and say what the output claims they say; fabricated references are a hard failure.
6. Apply the severity policy: block on contradicted or fabricated material, flag unverifiable claims for human review.
7. Log verdicts with the output so failure patterns can be measured over time instead of rediscovered.

## Output format
A verification report listing: schema pass or fail with specific violations, a claim table with verdict and source for each atomic claim, consistency findings, and a final disposition of accept, accept with flags, or reject with the blocking reasons named.

## Quality checks
- Every number and proper name in the output appears in the claim table
- Unverifiable is reported honestly instead of being rounded up to supported
- Citation checks confirm existence and content, not just plausible formatting
- The disposition follows the severity policy even when the output reads well

## Pitfalls
- Treating fluent, confident prose as evidence of correctness
- Asking the generating model to grade its own output without external sources
- Checking only the claims that are easy to verify and skipping the consequential ones
- Verifying against a summary of the source rather than the source itself
- Verifying a sample and presenting it as if the whole output was checked
- Blocking on trivia while waving through a consequential unverified claim
