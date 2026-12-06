---
id: 0033-stakeholder-input
title: Stakeholders contribute to a change's intent through one interview file
type: feature
size: standard
assurance: production
status: archived
capabilities: stakeholders=STK, approvals=APR, proposal=PRP
created: 2026-12-01
intent_hash: 51aceeff1f59
spec_hash: d1d2a415942f
---

# 0033-stakeholder-input — Stakeholders contribute to a change's intent through one interview file

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

The product owner needs a way to "integrate input and feedback from other
stakeholders": people who are not in the session. After the product owner's
live interview, the agent creates one file with the product details and the
interview instructions. The product owner emails it to the stakeholders,
each of them drops it into their own Claude chat, and Claude interviews them
and produces a return file with their input. The product owner loads all the
returns back into the session for reconciliation: conflicting inputs are
flagged for resolution, inputs that drift from the original ask are captured
as proposed changes to be evaluated, and everything else is merged. A final
intent is created and approved, and the change then moves to specifications.
Stakeholders don't necessarily have specific roles or topics: the interview
stays generic, and it is one file for all of them.

## Scope
- In:
  - The stakeholder interview file: the intent so far (product details) and
    the interview instructions, in one file the product owner can email.
  - The interview a stakeholder runs by dropping that file into their Claude
    chat, ending with a return file of their input.
  - Reconciliation of all the return files in the session: conflicts flagged
    for the product owner to resolve, drift captured as proposed changes to
    evaluate, everything else merged.
  - When the change has a stakeholder round: an updated intent the agent
    proposes from the combined input, shown with each stakeholder's input,
    and approved by the product owner, the final decision maker, before
    `specify`. A change with no stakeholder round goes to `specify` as today.
  - Drift captured as new draft change records, one per item.
  - Each stakeholder's return file preserved with the change.
  - The product owner's cut-off: when they say every return is in, the
    round is closed and the reconciliation starts; a return that comes after
    it is refused (its input can only start a new draft change).
  - Moving on without every return; the final intent records who did not
    reply.
- Out:
  - The proposal interview itself, the topic set and the stakeholder list.
    Change 0032.
  - Sending or receiving email. The product owner does it.
  - Specifications and later phases: unchanged.

## Topics
| Topic | Answer | Source |
| --- | --- | --- |
| why | To integrate input and feedback from other stakeholders, people who are not in the session | product owner |
| outcome | The agent creates a file with the product details and the interview instructions; the product owner can email it; a stakeholder drops it in their Claude chat and Claude runs the interview; Claude produces a return file with the stakeholder's input; the product owner loads all returns for reconciliation; conflicting inputs are flagged for resolution; inputs that drift from the original ask are captured as proposed changes to be evaluated; everything else is merged; a final intent is created and approved; the system then moves to specifications | product owner |
| users | The product owner, who runs the live interview, sends the file, reconciles the returns and approves the final intent; stakeholders, who run the interview in their own Claude chat; no roles or topics per stakeholder, one file for all | product owner |
| today | We have meetings, capture notes and then hopefully integrate them into Jira tickets, but it is largely irrelevant to this | product owner |
| scope | See Scope: the interview file, the stakeholder interview and return file, reconciliation, and the approved final intent; email and specs are out | product owner |
| priority | Hoped to be completed by Monday (2026-12-07) | product owner |
| must-never | A stakeholder point silently dropped in the merge; a conflict merged without the product owner deciding; the intent changed before the product owner approves the final version; the emailed file carrying private details that should stay in the repo (code, paths, other people's details) | product owner |
| unknowns | Whether the final intent is a new approval gate or the spec gate covers it; whether drift becomes new draft change records or a list inside the change; whether the product owner can move on when some returns never come back; whether return files are kept in the change folder or dropped once merged | product owner |
| stakeholders | N/A: nobody else has a say on this change | product owner |
| systems | The stakeholder's Claude chat on their own machine (Claude or Codex, said for 0032); email between the product owner and the stakeholders | product owner |
| impact | Today the intent goes from the product owner's interview straight to specify; with this change it can go through a stakeholder round and a final approval first | product owner |

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->
- Is the final intent approval a new gate, or does the spec gate cover it? → A new intent approval, but only when the change has a stakeholder round: not every change or project has several stakeholders. With several, the agent combines the input and proposes an updated intent, presenting the various stakeholder inputs, and the product owner reviews and approves it: "at the end of the day, the product owner is the final decision maker" (operator, 2026-12-02)
- Does input that drifts from the ask become new draft change records, or a list inside the change? → New draft change records, one per drift item, to be evaluated (operator, 2026-12-02)
- Can the product owner move on when some stakeholders never send their return file? → Yes; the final intent records who did not reply (operator, 2026-12-02)
- Are return files kept in the change folder, or dropped once merged? → "Their individual input files must be preserved." (operator, 2026-12-02)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->
- A1 2026-12-04: F3, the stakeholder returns cut-off (operator ruling) → Scope names the cut-off; new REQ-STK-007 (`stakeholders close --evidence`, a "returns closed" Approvals row; S1, S2, N1-N3, B1); after the close `stakeholders return` refuses every file (REQ-STK-003.N20, N21) and `stakeholders interview` refuses (REQ-STK-001.N11); `approve intent` refuses an open round (REQ-STK-005 restated, N6-N8; REQ-APR-008 text); removed the late-return path (REQ-STK-003.S3, REQ-APR-009.S4, the Known gaps line on a return after the spec gate); Givens that approve the intent after a round now close it first (REQ-STK-004.N10, REQ-STK-005.N1-N5, B1, B2, REQ-STK-006.S1, REQ-APR-008.N9, REQ-APR-009.N10, N11, REQ-PRP-002.S4, N2)

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-04 | operator in chat, 2026-12-04: "Approve intent" (0033, ultra run) |
| spec (ultra) | 2026-12-04 | ultra: operator's intent approval, in chat, 2026-12-04: "Approve intent" (0033, ultra run) |
| plan (ultra) | 2026-12-04 | ultra: operator's intent approval, in chat, 2026-12-04: "Approve intent" (0033, ultra run) |
| amend | 2026-12-06 | Approve amendment (operator, chat, 2026-12-06, amendment A1: the stakeholder returns cut-off) |
| results | 2026-12-06 | Approve results (operator, chat, 2026-12-06, 0033 verify round 3 PASS; F3 closed by A1, F7 accepted) |
