---
id: 0019-release-versioning
title: Raise BUILD on every build and push, tag each MINOR on GitHub
type: feature
size: standard
assurance: production
status: draft
capabilities: orchestration=ORC
created: 2026-12-01
---

# 0019-release-versioning — Raise BUILD on every build and push, tag each MINOR on GitHub

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Small: to be folded into whichever change comes next (operator, 2026-12-01). The operator: "a minor is a small
functional change. a build is just a build." A small functional change
raises MINOR and resets BUILD to 0. Every build raises BUILD, whether it is
pushed or not, and every push raises it at least once, so the same build is
never pushed twice. Each MINOR should be tagged on GitHub. Constitution
rule 9 was amended to this on 2026-12-01; the SDD process doesn't follow it
yet.

## Scope
- In:
  - The versioning process in the method and README: when MINOR and BUILD
    are raised, and a check that a push never carries a version already
    pushed.
  - Tagging each MINOR on GitHub (`v<MAJOR>.<MINOR>.0`), and how the tag
    relates to the version in `SKILL.md`, the release notes and the UI
    standard's manifest (which today carries the full version).
- Out:
  - Releases and deploys bound to a package fingerprint (planned for v2).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
