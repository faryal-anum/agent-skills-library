---
name: release-checklist
description: Runs a structured pre-release checklist covering verification, rollout, monitoring, and rollback readiness for a software release.
category: devops
version: 1.0.0
tags: [release, deployment, checklist, rollout]
triggers: [release checklist, ready to ship, pre-release checks]
---

# Release Checklist

## When to use
Use before any production release where a bad deploy has user impact. Scale the ceremony to risk: a copy change and a database migration do not deserve the same process.

## Inputs
- The release scope: changes included, migrations, feature flags, and config updates
- Test evidence: CI status, manual verification, and known defects being shipped
- Rollout plan: audience, staging steps, and timing relative to peak usage
- Rollback procedure and the person authorised to call it

## Workflow
1. Freeze scope and confirm the exact artefact being released is the one that was tested, identified by version or digest.
2. Verify migrations and config changes are backward compatible with the currently running version during rollout.
3. Confirm monitoring is in place before release: dashboards, alerts on error rate and latency, and log access for the on-call.
4. Walk the rollback path mentally end to end; if rollback requires a restore or manual data repair, say so before shipping.
5. Release in stages where possible, watching the agreed health signals at each stage before widening exposure.
6. Communicate status at defined points: starting, rolled out, and any rollback decision, to the people who need it.
7. After release, watch through at least one peak period and record issues found, however minor, for the next release.

## Output format
A completed checklist document with each item marked done, not applicable with reason, or blocking; the artefact identifier; rollout stages and health signals watched; rollback trigger conditions; and a post-release note with observations and follow-ups.

## Quality checks
- The tested artefact and the released artefact are provably identical
- Rollback has been rehearsed or at least walked through, not merely assumed
- Alerts fire on user-visible symptoms, not only infrastructure metrics
- A named person owns the release and the rollback decision

## Pitfalls
- Releasing untested last-minute changes bundled in after verification
- Discovering during an incident that rollback cannot undo a migration
- Shipping at peak traffic or just before a weekend without staffing to respond
- Treating a quiet first hour as proof when peak load has not yet arrived
- Skipping the checklist under time pressure, exactly when risk is highest
- Forgetting downstream consumers who depend on the changed behaviour
