---
id: 0015-ui-template-packs
title: Optional domain template packs for the UI standard
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0015-ui-template-packs — Optional domain template packs for the UI standard

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012. Some kinds of projects need page templates the
standard doesn't ship, for example an online store's collection grid,
product page and cart. Today each project adds them to its own design
profile. Commonly needed sets could ship as optional packs a project turns on.

## Scope
- In:
  - Optional template packs, starting with commerce.
  - Turning a pack on in a project, and its templates joining the catalog.
- Out:
  - Packs maintained outside SDD.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
