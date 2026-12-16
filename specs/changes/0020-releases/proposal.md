---
id: 0020-releases
title: Build a release once and bind its approval to the package fingerprint
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0020-releases — Build a release once and bind its approval to the package fingerprint
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

v2 roadmap item. Today a change ends at a merge; what gets installed is whatever the checkout holds. A release should be built once, its package fingerprinted, and the operator's approval bound to that fingerprint, so what was approved is exactly what ships. Precedes deploy (0021). Early draft: needs the proposal interview.

## Scope
- In:
  - Building a release package once and recording its fingerprint.
  - Approving a release, bound to that fingerprint.
  - Refusing to ship a package whose fingerprint differs from the approved one.
- Out:
  - Deploying to environments (0021).
  - Versioning and tagging rules (0019, folded into the next change).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
