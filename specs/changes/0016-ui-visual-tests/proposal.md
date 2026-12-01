---
id: 0016-ui-visual-tests
title: Visual tests of screens built with the UI standard
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0016-ui-visual-tests — Visual tests of screens built with the UI standard

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012, which checks UIs by lint and the drift check but
never looks at a rendered screen. A screen can follow every rule and still
look wrong. Visual tests would compare rendered screens against approved
images, so a visual regression is caught before the operator sees it.

## Scope
- In:
  - Rendering the gallery and the project's screens, and comparing them with
    the last approved images.
  - A difference is reported and blocks like other failed tests.
- Out:
  - Judging design quality automatically.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
