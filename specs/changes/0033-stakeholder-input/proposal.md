---
id: 0033-stakeholder-input
title: Stakeholders contribute to a change's intent through one interview file
type: feature
size: standard
assurance: production
status: draft
capabilities: 
created: 2026-12-01
---

# 0033-stakeholder-input — Stakeholders contribute to a change's intent through one interview file

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

After the product owner's intent is captured (change 0032), people who are
not in the session should be able to add their input. The operator: package
the intent with the interviewing skill "into a single MD file that a
stakeholder can drop into Claude or Codex on their machine, go through the
interview to gather their input, package their input into a return MD
file, and then collect those different md files here, merge, resolve any
possible conflict and finalize the intent, before we go to specs."
Stakeholders don't necessarily have specific roles or topics: the interview
stays generic, and it is one file for all of them.

## Scope
- In:
  - One interview file for every stakeholder: the intent so far and the
    generic interview, runnable in Claude or Codex.
  - The return file each stakeholder produces.
  - Collecting the returns, merging them, resolving conflicts with the
    operator, and finalizing the intent before specify.
- Out:
  - The proposal interview itself and capturing the stakeholder list.
    Change 0032.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
