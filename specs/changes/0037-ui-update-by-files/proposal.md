---
id: 0037-ui-update-by-files
title: ui update compares the shipped files, so a new BUILD needs no design re-approval
type: feature
size: mini
assurance: production
status: draft
capabilities: ui=UIK
created: 2026-12-02
---

# 0037-ui-update-by-files — ui update compares the shipped files, so a new BUILD needs no design re-approval
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

Under the amended rule 9, every push raises BUILD. `ui update` treats any newer version as an update, so a project moving from 1.2.0 to 1.2.1 with the same UI standard files has its UI record rewritten and must approve its design again for nothing. The operator decided (2026-12-02) that `ui update` compares the shipped files, not the version number: the same files means "already up to date", nothing written. Moved out of change 0032 to keep it smaller. Early draft: needs the proposal interview.

## Scope
- In:
  - `ui update` decides from the shipped files, not the version number (REQ-UIK-005 modified).
- Out:
  - The release process for raising versions (change 0032).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
