---
id: 0024-git-ci-checks
title: An optional pre-commit check and a CI recipe for the SDD checks
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0024-git-ci-checks — An optional pre-commit check and a CI recipe for the SDD checks
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

v2 roadmap item. SDD's checks run only when an agent or the operator calls them. An optional git pre-commit check and a CI recipe would run them on every commit and every pull request, so a change that skips a gate is caught by people and agents alike. Early draft: needs the proposal interview.

## Scope
- In:
  - An opt-in pre-commit check, offered at init.
  - A CI recipe that runs the SDD checks on every pull request.
- Out:
  - A specific CI provider beyond the recipe.
  - Team merge rules for change numbers (0030).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
