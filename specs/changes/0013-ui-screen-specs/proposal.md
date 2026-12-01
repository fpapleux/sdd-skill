---
id: 0013-ui-screen-specs
title: Screen specs checked against the UI catalog
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0013-ui-screen-specs — Screen specs checked against the UI catalog

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012. With the UI standard in place, the person using SDD
should describe each screen only by what goes where: which page template,
which components in which region, and the texts for empty and error states.
SDD checks that every name in a screen description exists in the project's
catalog, so a screen can't be specified with components that don't exist.

## Scope
- In:
  - A screen format in the spec: template, regions, components, states.
  - A check that every template and component named exists in the catalog
    (the shipped standard plus the project's design profile).
  - A screen that names a component the catalog lacks is reported as a kit
    gap, resolved by a design change in the project.
- Out:
  - Generating screens from the description.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
