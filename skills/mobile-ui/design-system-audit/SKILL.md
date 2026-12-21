---
name: design-system-audit
description: Audits a product interface against its design system to find token drift, component duplication, and inconsistent patterns.
category: mobile-ui
version: 1.0.0
tags: [design-system, audit, consistency, tokens]
triggers: [audit the design system, check ui consistency, find design drift]
---

# Design System Audit

## When to use
Use when screens feel inconsistent, a rebrand is planned, or the component library has grown without governance. The audit turns vague inconsistency into a fixable inventory.

## Inputs
- The design system source: tokens, component library, and usage guidelines
- The product surfaces in scope, ideally production builds or live screens
- Codebase access to search for hard-coded values and one-off components
- Known pain points from designers and engineers who use the system daily

## Workflow
1. Inventory the system itself: list tokens and components, and note which have documented usage guidance.
2. Sample representative screens across the product, weighted toward high-traffic flows rather than edge cases.
3. Check token compliance: search code and inspect screens for raw colour, spacing, and type values bypassing tokens.
4. Find component duplication: near-identical buttons, cards, and inputs implemented separately in different features.
5. Compare pattern usage for recurring jobs (empty states, errors, confirmations) and record where behaviour diverges.
6. Rate each finding by user impact and fix effort, separating cosmetic drift from functional inconsistency.
7. Recommend consolidation order: fix the highest-traffic duplicates first and deprecate losers with a migration path.

## Output format
An audit report containing: system inventory summary, findings grouped by tokens, components, and patterns with screen-level evidence, severity and effort per finding, and a prioritised remediation plan with owners and deprecation steps.

## Quality checks
- Findings cite specific screens or files, not general impressions
- Duplicates are confirmed by comparing behaviour and states, not just appearance
- Severity reflects user impact, so a broken error pattern outranks a spacing variance
- Recommendations include how existing usage migrates, not only the target state

## Pitfalls
- Auditing only the component library and never the shipped product
- Counting every minor variance equally, burying the harmful inconsistencies
- Proposing new components where adopting an existing one would do
- Reporting drift without checking whether the system lacked the needed token or variant
- Auditing once and never re-checking, so drift quietly returns within a quarter
- Enforcing compliance without giving teams a channel to request missing variants
