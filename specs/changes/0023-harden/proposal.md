---
id: 0023-harden
title: Raise one capability's assurance level after the fact (harden)
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0023-harden — Raise one capability's assurance level after the fact (harden)
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

v2 roadmap item. The known gaps of a capability are its hardening backlog. `sdd harden <capability> --to <level>` should raise one capability's assurance level after the fact: the Critic builds coverage matrices from its known gaps, and the work runs as a standard change of type hardening, through the normal gates. Early draft: needs the proposal interview.

## Scope
- In:
  - The harden command and the hardening change it starts.
  - Building the coverage work from the capability's known gaps.
  - Recording the capability's new level.
- Out:
  - Lowering a level (needs an operator waiver, as today).
  - Retiring resolved gaps in general (0009).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
