---
id: 0017-ui-design-import
title: Import a project's design from a design tool
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0017-ui-design-import — Import a project's design from a design tool

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012, where the agent turns the operator's design inputs
(colors, fonts, logo, screenshots) into a project's theme by hand, guided by
the method. An operator with a design in a design tool should be able to
import it into the theme directly.

## Scope
- In:
  - Importing colors, fonts and the other theme values from a design tool
    the operator chooses when this change is specified.
  - The import goes through the design gate like any other design change.
- Out:
  - Importing whole screens or components.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
