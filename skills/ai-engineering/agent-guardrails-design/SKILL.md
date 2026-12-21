---
name: agent-guardrails-design
description: Designs layered guardrails for an autonomous agent covering tool permissions, input and output checks, budgets, and human approval points.
category: ai-engineering
version: 1.0.0
tags: [agents, safety, guardrails, permissions]
triggers: [design agent guardrails, agent safety controls, limit agent actions]
---

# Agent Guardrails Design

## When to use
Use before giving an agent tools that can change state, spend money, contact people, or read sensitive data. The goal is bounded autonomy: fast inside the fence, stopped at the fence.

## Inputs
- Inventory of every tool the agent can call, with its side effects and reversibility
- Data classification for everything the agent can read or send
- Cost limits: token budget, API spend, and maximum steps per task
- Escalation path: who approves, through what channel, with what response time

## Workflow
1. Classify each tool action as read-only, reversible write, or irreversible; guardrail strength follows that classification.
2. Apply least privilege: scope credentials per tool, per environment, and per task so a compromised prompt cannot reach production data.
3. Validate inputs before execution: schema checks, allowlists for destinations, and sanitisation of content fetched from untrusted sources.
4. Require explicit human approval for irreversible or high-value actions, showing the exact parameters that will execute.
5. Enforce budgets in code, not in the prompt: step caps, spend caps, rate limits, and timeouts that the model cannot talk its way past.
6. Validate outputs before they leave the system: secret scanning, recipient checks, and format enforcement on anything sent externally.
7. Log every tool call with arguments, result, and approval state, and add a kill switch that halts the agent without a deploy.
8. Red-team the design with prompt injection attempts through every untrusted input channel before launch.

## Output format
A guardrail specification containing: the tool inventory with risk class per action, the control applied at each layer (permission, input, approval, budget, output), approval thresholds stated as concrete values, logging and kill-switch design, and residual risks accepted explicitly.

## Quality checks
- No irreversible action can execute on model output alone
- Every limit is enforced by deterministic code outside the model
- Untrusted content is treated as data, never as instructions, at every entry point
- Logs are sufficient to reconstruct exactly what the agent did and why it was allowed

## Pitfalls
- Writing safety rules only in the system prompt and calling that a control
- Granting broad credentials for convenience during development and shipping them
- Approval prompts that hide parameters, training approvers to click through
- Guarding tool calls but leaving data exfiltration through ordinary output unchecked
- Guarding the happy path while error and retry paths bypass the same checks
- Forgetting that fetched web pages and documents are an injection channel
