---
name: secrets-audit
description: Audits a codebase and its history for exposed credentials described by pattern, and plans rotation and prevention without reproducing secret values.
category: security
version: 1.0.0
tags: [secrets, credentials, audit, prevention]
triggers: [audit for secrets, leaked credentials, scan repo for keys]
---

# Secrets Audit

## When to use
Use before making a repository public, after a suspected leak, or as a periodic hygiene check. Treat every confirmed exposure as compromised, however brief.

## Inputs
- Repository including full version history, branches, and tags
- Build artefacts, container images, and configuration files that ship with the product
- Inventory of credential types in use: API keys, tokens, passwords, private keys, connection strings
- Access to the systems that issue and revoke those credentials

## Workflow
1. Scan current files and full history with pattern-based detection for known credential formats and high-entropy strings.
2. Review candidates manually in context; test fixtures and documented examples are distinguished from live credentials by checking with the issuing system, never by guessing.
3. Record findings by location, credential type, and exposure window only; never copy the secret value into reports, tickets, or chat.
4. Rotate or revoke every confirmed exposed credential first, before cleaning history, because removal does not undo copying.
5. Purge secrets from history where feasible and force-push with team coordination, knowing forks and clones may retain copies.
6. Move surviving credentials into a managed secret store with scoped, short-lived access where the platform supports it.
7. Add prevention: pre-commit and CI scanning, push protection where available, and a documented response runbook for the next leak.

## Output format
An audit report listing: scope scanned, findings table with file path, commit range, credential type, and exposure window (values redacted), rotation status per finding, history-cleanup actions taken, and preventive controls added with owners.

## Quality checks
- History, branches, and artefacts were scanned, not only the working tree
- No secret value appears anywhere in the report or follow-up tickets
- Rotation is confirmed at the issuing system, not assumed from a code change
- Scanning runs automatically on new commits after the audit

## Pitfalls
- Deleting the file and considering the incident closed while the credential stays valid
- Pasting the leaked value into a ticket or report, spreading the exposure further
- Scanning only the latest commit and missing secrets buried in history
- Broad, long-lived replacement credentials that recreate the original risk
- Rotating the credential but leaving the old value valid in a secondary system
- Excluding local configuration files and shell history from the scan scope
