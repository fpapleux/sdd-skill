---
id: 0021-deploy
title: Deploy a release to an environment with its own approval, receipt and rollback
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0021-deploy — Deploy a release to an environment with its own approval, receipt and rollback
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

v2 roadmap item, after releases (0020). The same approved package moves from one environment to the next. Each deployment needs its own approval for that package and that environment's configuration, leaves a receipt, and has a planned rollback. Delivery profiles and install options are offered as a choice, not imposed. Early draft: needs the proposal interview.

## Scope
- In:
  - Environments and the order a package moves through them.
  - An approval per deployment, bound to the target and the package fingerprint.
  - A receipt for every deployment.
  - A planned rollback.
  - Delivery profiles and install options offered as a choice.
- Out:
  - Building the package (0020).
  - Running a deployment platform: SDD records and checks, the project's tools deploy.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
