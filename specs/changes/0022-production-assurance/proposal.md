---
id: 0022-production-assurance
title: Production assurance: blocking diff coverage and an adversarial probe
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0022-production-assurance — Production assurance: blocking diff coverage and an adversarial probe
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

v2 roadmap item. The production assurance level promises more than SDD checks today. At production, branch coverage on the changed lines should block the results gate, and the Verifier should run an adversarial probe: 5 to 10 inputs or sequences that aren't in the spec, looking for failures the scenarios missed. Early draft: needs the proposal interview.

## Scope
- In:
  - Branch coverage on the diff, blocking at production and above.
  - The adversarial probe in verification, with its findings recorded.
- Out:
  - Mutation and property-based testing (critical, 0027).
  - Choosing tests by impact (0010).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
