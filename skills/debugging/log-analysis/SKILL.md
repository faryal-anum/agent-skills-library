---
name: log-analysis
description: Analyse application logs to reconstruct an incident timeline and locate errors when behaviour in production is unclear.
category: debugging
version: 1.0.0
tags: [debugging, logs, observability]
triggers: [analyse these logs, check the logs, what do the logs show]
---

# Log Analysis

## When to use
Use when production behaviour must be reconstructed from recorded events: errors, latency spikes, failed jobs, or a user report with a timestamp. Logs reward structured questioning; reading them top to bottom rarely works at volume.

## Inputs
- Log source, time window, timezone, and which services or hosts are included
- Identifiers to follow: request id, user id, job id, or trace id
- Known symptom time and what normal traffic looked like before it
- Log format details: levels, structured fields, and sampling or retention limits

## Workflow
1. Fix the time window around the symptom and convert all timestamps to one timezone.
2. Count events by level and error type to see whether the problem is new or chronic.
3. Find the first occurrence of the key error; later entries are often consequences.
4. Follow one affected request end to end using its correlation identifier.
5. Compare with a similar successful request to isolate where paths diverge.
6. Check surrounding signals: restarts, deploys, dependency errors, and resource warnings.
7. Quantify impact: how many requests, users, or jobs, and over what duration.
8. Note gaps where missing log lines limit conclusions, and suggest instrumentation to add.

## Output format
Deliver a timeline of key events with timestamps, error counts before and during the incident, the traced request path, estimated impact, the most supported explanation, and explicit unknowns where logs are silent.

## Quality checks
- Timestamps are normalised and the timezone is stated in the report
- Counts are compared against a baseline period, not presented in isolation
- First occurrence is distinguished from the loudest or most frequent error
- Conclusions cite specific log lines or aggregates that support them
- Sensitive data found in logs is flagged and not copied into the report

## Pitfalls
- Grepping for "error" and missing failures logged at warning level or without the word
- Assuming log order equals event order across hosts with skewed clocks
- Treating a downstream timeout as the cause when it is the visible symptom
- Ignoring sampling, which can hide the very requests that failed
- Reporting a cause the logs merely allow rather than one they actually support
