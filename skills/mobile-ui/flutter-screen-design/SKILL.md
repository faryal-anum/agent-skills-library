---
name: flutter-screen-design
description: Designs a Flutter screen from requirements to widget structure, covering layout, states, theming, and responsive behaviour.
category: mobile-ui
version: 1.0.0
tags: [flutter, ui-design, mobile, widgets]
triggers: [design a flutter screen, flutter layout, build this screen in flutter]
---

# Flutter Screen Design

## When to use
Use when turning a feature requirement or mockup into a production Flutter screen. It covers structure and states, not just the happy-path visual.

## Inputs
- Screen purpose, primary action, and the data it displays with realistic volumes
- Existing theme, typography scale, spacing tokens, and component library
- Target platforms and smallest and largest screen sizes to support
- Navigation context: entry points, exit paths, and deep-link behaviour

## Workflow
1. Define the information hierarchy first: one primary action, supporting content ranked below it, nothing competing at equal weight.
2. Sketch the widget tree on paper or in comments before coding; name reusable components and extract them early.
3. Build with theme tokens for colour, type, and spacing; hard-coded values only where the design system has no token.
4. Design every state explicitly: loading skeleton, empty, error with retry, partial data, and success.
5. Handle text scaling and long content: test at large font settings and with the longest plausible strings.
6. Make layout adaptive with constraints and breakpoints rather than fixed sizes tuned to one device.
7. Wire semantics for screen readers as you build: labels on icon buttons, headings in reading order, live regions for updates.
8. Verify on a small device, a large device, and in dark mode before calling the screen done.

## Output format
Deliver the screen code plus a brief design note covering: widget tree outline, states implemented and how each is triggered, tokens and components reused versus created, responsive behaviour at each breakpoint, and accessibility provisions made.

## Quality checks
- No overflow errors at smallest width or largest text scale
- Every state is reachable and visually distinct, including error and empty
- Tap targets meet minimum size guidance and have pressed feedback
- Colours and type come from the theme, so dark mode works without extra code

## Pitfalls
- Designing only the loaded state and improvising empty and error states later
- Nesting scrollable widgets without constraints, causing layout exceptions
- Fixed heights that clip text when users increase font size
- Rebuilding the whole screen on every state change instead of scoping rebuilds
- Ignoring keyboard behaviour, so inputs hide behind the keyboard on small devices
- Shipping animations that ignore the reduced-motion accessibility setting
