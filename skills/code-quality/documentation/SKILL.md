---
name: documentation
description: Write or improve technical documentation such as READMEs and API references when users or maintainers need accurate guidance.
category: code-quality
version: 1.0.0
tags: [documentation, readme, api-docs]
triggers: [write documentation, update the readme, document this api]
---

# Documentation

## When to use
Use when people must install, use, extend, or operate something and the current material is missing, stale, or scattered. Good documentation answers the reader's next question at the moment they ask it, in the order they will ask.

## Inputs
- The audience and their goal: first run, integration, contribution, or troubleshooting
- Source of truth: code, configuration, and tests, not memory of how it once worked
- Existing docs, their structure, and where readers currently get stuck
- Examples that can be run verbatim to prove they work

## Workflow
1. Identify the reader's task and write the shortest path to completing it first.
2. Verify every command, flag, and default against the current code before writing it down.
3. Structure with task based headings, keeping reference detail separate from tutorials.
4. Show a minimal working example early, then layer options and edge cases.
5. Document failure modes: common errors, their causes, and how to recover.
6. Run every example exactly as written in a clean environment.
7. Link related pages instead of duplicating content that will drift apart.

## Output format
Deliver the documentation file in the project's existing format and location, with a summary of sections added or corrected, examples verified, and any behaviour that could not be confirmed and needs an owner's answer.

## Quality checks
- Every command and code sample runs as written, with expected output shown
- Prerequisites, versions, and permissions are stated before they are needed
- Headings describe reader tasks, not internal module names alone
- Warnings appear before the step that can cause data loss or lockout
- No claim contradicts the code; stale statements found are corrected or removed

## Pitfalls
- Documenting intentions instead of actual behaviour, including unshipped features
- Burying the quick start under architecture history nobody asked for
- Copying examples from old versions that no longer compile or run
- Writing for the author instead of the reader, skipping steps that feel obvious
- Duplicating the same instructions in several places that then disagree
