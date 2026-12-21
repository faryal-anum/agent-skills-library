---
name: boundary-value-testing
description: Design boundary and equivalence tests for inputs with ranges, limits, or thresholds when off by one and edge defects are likely.
category: testing
version: 1.0.0
tags: [testing, boundaries, equivalence-partitioning]
triggers: [test the boundaries, check edge cases, off by one testing]
---

# Boundary Value Testing

## When to use
Use whenever behaviour changes at a limit: numeric ranges, string lengths, collection sizes, dates, pagination, quotas, or tiered pricing. Defects cluster where a condition flips, so probe just inside, exactly on, and just outside each boundary.

## Inputs
- The specification for each constrained input, including whether limits are inclusive
- Valid and invalid ranges, units, and precision or rounding rules
- Interactions between inputs, such as start before end or total across line items
- Existing tests, to avoid duplicating cases already covered

## Workflow
1. Extract every constraint into a table with lower bound, upper bound, and inclusivity.
2. Partition each input into equivalence classes that should behave identically.
3. For each boundary pick three values: one step below, the boundary itself, one step above.
4. Define the step from the domain: one unit, one cent, one second, or one character.
5. Combine boundaries only where inputs interact; otherwise vary one input at a time from a valid baseline.
6. Add degenerate cases: empty, single element, maximum size, and values that overflow the storage type.
7. Encode cases as a parameterised table so each row names the boundary it probes.

## Output format
Deliver a boundary table mapping each constraint to its test values and expected outcomes, the parameterised tests implementing it, and a note on any boundary the specification leaves ambiguous and the assumption taken.

## Quality checks
- Every stated limit has a below, at, and above case with an explicit expectation
- Inclusive versus exclusive behaviour is asserted, not assumed from the code
- Floating point cases use tolerance or decimal types where money or measurement is involved
- Date and time cases cover month ends, leap days, and timezone transitions when relevant
- Ambiguous limits are flagged for clarification rather than silently encoded

## Pitfalls
- Testing only the exact limit and missing the neighbouring values where defects hide
- Using unrealistic steps, such as whole units for a field stored to two decimal places
- Combining all extremes at once, making failures impossible to attribute
- Forgetting empty and single element collections, which are boundaries too
- Treating a passing boundary test as proof the whole range is correct
