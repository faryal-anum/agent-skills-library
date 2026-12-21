---
name: performance-profiling
description: Profile a slow application to find the real bottleneck and verify improvements when latency or resource use is unacceptable.
category: debugging
version: 1.0.0
tags: [debugging, performance, profiling]
triggers: [this is slow, profile the performance, find the bottleneck]
---

# Performance Profiling

## When to use
Use when latency, throughput, memory, or CPU use misses its target and the cause is not obvious. Measure before optimising: intuition about hot spots is wrong often enough that profiling must lead and code changes follow.

## Inputs
- The performance target: percentile latency, throughput, or resource ceiling, and current values
- A representative workload or trace that reproduces the slowness
- Environment details: hardware, data volume, concurrency, and cache state
- Recent changes that may have introduced the regression

## Workflow
1. Define the metric precisely, including percentile and measurement window.
2. Reproduce the slowness under controlled load and record a baseline.
3. Profile with the appropriate tool for the stack: sampling profiler, query analyser, or tracing.
4. Rank hot spots by share of total time, separating own code from waiting on I/O or locks.
5. Form one hypothesis per hot spot and estimate the gain from fixing it.
6. Apply the smallest change addressing the largest share, then re-measure the same workload.
7. Check for regressions in correctness, memory, and tail latency, not only the average.
8. Repeat until the target is met or remaining gains are not worth the complexity.

## Output format
Deliver a profiling report with baseline and target metrics, ranked hot spots with their share of time, changes made, before and after measurements under identical workload, and remaining bottlenecks with estimated headroom.

## Quality checks
- Measurements use a representative workload and data volume, stated explicitly
- Before and after numbers come from the same environment and method
- Tail latency is reported alongside averages, since users feel the tail
- Optimisations keep correctness tests green and do not trade away safety silently
- Caching gains are measured with realistic hit rates, not a warmed ideal case

## Pitfalls
- Optimising the most visible function instead of the one consuming the most time
- Benchmarking on tiny data where the real cost, such as a missing index, never appears
- Reporting average latency while the slowest requests keep getting worse
- Adding a cache without an invalidation story, exchanging slowness for stale data
- Micro optimising code while the bottleneck is a chatty network or database pattern
