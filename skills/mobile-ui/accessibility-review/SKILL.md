---
name: accessibility-review
description: Reviews an interface for accessibility barriers across visual, motor, auditory, and cognitive needs, with fixes ranked by impact.
category: mobile-ui
version: 1.0.0
tags: [accessibility, a11y, inclusive-design, wcag]
triggers: [accessibility review, check a11y, is this screen accessible]
---

# Accessibility Review

## When to use
Use before release, after a redesign, or when a user reports a barrier. Automated checks catch a fraction of issues; this review covers what tools miss.

## Inputs
- The interface in a runnable form, not only static mockups
- Target standard and level, typically WCAG 2.2 AA
- Assistive technology available for testing: screen reader, keyboard, switch control
- Core user journeys that must be completable end to end

## Workflow
1. Run automated checks first for contrast ratios, missing labels, and structural errors; record results as a baseline, not a verdict.
2. Navigate the full journey by keyboard or switch alone, confirming visible focus, logical order, and no traps.
3. Complete the journey with a screen reader, checking that names, roles, states, and updates are announced correctly.
4. Test at large text sizes and with reduced motion enabled; confirm nothing clips, overlaps, or animates against the setting.
5. Check colour independence: errors, status, and required fields must be identifiable without colour alone.
6. Review cognitive load: plain language, consistent placement of actions, forgiving forms with clear error recovery.
7. Rank findings by whether they block task completion, then by frequency of the affected journey.

## Output format
A findings list where each item states: the barrier, who it affects, the standard criterion it relates to, evidence from testing, and a concrete fix. Close with the journeys verified end to end and any assistive technology combinations not tested.

## Quality checks
- At least one full journey completed with keyboard only and one with a screen reader
- Contrast measured on real rendered colours, including text over images and disabled states
- Focus order follows visual order and focus is always visible
- Fixes are specific enough for an engineer to implement without guessing

## Pitfalls
- Treating a clean automated scan as proof of accessibility
- Adding aria labels that duplicate visible text and create double announcements
- Testing with a screen reader visually, without listening to actual output
- Fixing labels on controls while leaving the underlying journey impossible to complete
- Relying on colour contrast alone while focus visibility goes untested
- Writing findings so vaguely that fixes cannot be verified afterwards
