---
id: 0035-task-clarity
title: Task references explained in plain words, and core behavior built before edge cases
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-02
---

# 0035-task-clarity — Task references explained in plain words, and core behavior built before edge cases
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

From a team discussion (2026-12-02): task references (REQ and scenario IDs) carry too little explanation, some questions need several readings, and the work sometimes goes to edge cases before core functionality. Developers need to see what each task is and how important it is. Outcome: each task and question reads clearly on its own, and core behavior is built and shown working before secondary cases. Early draft: needs the proposal interview.

## Scope
- In:
  - A plain description with every task and scenario reference.
  - Questions to the operator that read clearly the first time, with an example.
  - Ordering work so core behavior comes before edge cases, and showing each task's importance.
- Out:
  - Dropping coverage of failure cases: they stay required, only their order changes.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
