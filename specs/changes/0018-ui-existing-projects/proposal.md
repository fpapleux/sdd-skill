---
id: 0018-ui-existing-projects
title: Find and upgrade the UI of an existing project
type: feature
size: standard
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-11-30
---

# 0018-ui-existing-projects — Find and upgrade the UI of an existing project

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Split out of change 0012, which sets up the UI standard when a project is
started with SDD. An existing project may already have a UI built another
way. When SDD onboards such a project, it should find that a UI is there
and help upgrade it to the standard, so it ends up built and checked like a
new one.

## Scope
- In:
  - Finding that an existing project has a UI.
  - Upgrading that UI to the standard and its first design approval.
- Out:
  - Onboarding existing code in general (`baseline`, not built yet).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
