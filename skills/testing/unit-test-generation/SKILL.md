---
name: unit-test-generation
description: Generate focused unit tests for a function or module when new code needs coverage or existing tests miss important behaviour.
category: testing
version: 1.0.0
tags: [testing, unit-tests, coverage]
triggers: [write unit tests, add tests for this function, improve test coverage]
---

# Unit Test Generation

## When to use
Use when a unit has a clear contract and needs fast, isolated verification. Prefer this over integration tests when collaborators can be substituted and the logic under test is local: parsing, validation, calculation, state transitions, or error handling.

## Inputs
- Source file and the public contract: inputs, outputs, side effects, and errors
- Existing test framework, naming conventions, and fixture style in the repository
- Known edge cases, business rules, and any bug report the tests should pin down
- Dependencies that must be faked, and which of them are safe to use for real

## Workflow
1. Read the implementation and its callers to separate intended behaviour from incidental detail.
2. List behaviours as a table: happy path, empty or null input, invalid input, boundary, and failure of a dependency.
3. Choose the smallest test double for each collaborator; fake clocks, randomness, network, and filesystem access.
4. Write one test per behaviour with a name that states condition and expected result.
5. Structure each test as arrange, act, assert, with a single logical assertion group.
6. Run the new tests, then deliberately break the implementation once to confirm at least one test fails.
7. Run the surrounding suite to check for order dependence, shared state, or slow tests.

## Output format
Deliver the test file in the repository's existing location and style, plus a short summary listing each behaviour covered, any behaviour intentionally left untested and why, and the exact command used to run the tests with its result.

## Quality checks
- Every test fails when the behaviour it names is removed or inverted
- No test depends on wall clock time, network, execution order, or leftover state
- Assertions check observable results, not private internals or mock call counts alone
- Test names read as specifications a new maintainer can scan quickly
- Runtime stays in milliseconds per test; slow cases are moved to a higher level

## Pitfalls
- Mirroring the implementation line by line, which locks in bugs instead of catching them
- Over mocking until the test only verifies that mocks were configured correctly
- One giant test covering many behaviours, so the first failure hides the rest
- Asserting on exact error message text when only the error type is contractual
- Adding tests for trivial getters while risky branching logic stays uncovered
