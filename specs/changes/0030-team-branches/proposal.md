---
id: 0030-team-branches
title: Several developers on branches without clashing changes
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0030-team-branches — Several developers on branches without clashing changes
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

Team-based development, proposed but not scheduled. SDD works for one developer per codebase. Several developers on branches need change numbers that can't clash, each branch writing only its own change folder, and one step on main that merges each change into the living spec. Open: how to repair a clash in requirement IDs, and whether that step runs in CI. An earlier attempt (per-branch folders, change 0011's first design) was backed out as too heavy, so keep it lean. A team discussion (2026-12-02) widened it: single-machine agent orchestration already works in Claude and Codex, but agents on different developers' machines need to coordinate work on a shared codebase, within the organization's security controls; outside agent frameworks are to be looked at. Early draft: needs the proposal interview.

## Scope
- In:
  - Change numbers that don't clash between branches.
  - Merging each change into the living spec on main.
  - Agents on different developers' machines coordinating work on one codebase, within the organization's security controls.
- Out:
  - The CI recipe itself (0024).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
