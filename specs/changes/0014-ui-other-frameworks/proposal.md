---
id: 0014-ui-other-frameworks
title: The UI standard for frameworks other than Next.js
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0014-ui-other-frameworks — The UI standard for frameworks other than Next.js

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012, which ships the UI standard for Next.js only. Some
projects use another framework. The same standard, rules and design profile
should work there, so a UI looks and is built the same way whatever the
framework.

## Scope
- In:
  - The frameworks to add, chosen by the operator when this change is
    specified.
  - The same catalog, rules, lint and drift check for each.
- Out:
  - Mixing frameworks inside one project.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
