---
id: 0025-baseline
title: Draft specs from existing code (baseline)
type: feature
size: standard
assurance: production
status: archived
capabilities: baseline=BSL, approvals=APR
created: 2026-12-01
intent_hash: 1f6866ca2a3c
spec_hash: fefe56fb66fe
---

# 0025-baseline — Draft specs from existing code (baseline)

## Intent
SDD starts on projects with no specs and has no way to bring an existing
system in. Done as an ordinary change, a baseline takes number 0001, runs
far over the size cap and stops at the spec approval, so its requirements
never reach the living spec. A baseline draws a line at where the project
is: it records the current behavior as the living spec and touches nothing.
Every gap found on the way, missing tests included, is documented, and the
operator is told of the test coverage gap and decides whether new work
waits until the tests catch up. A project that changed outside SDD is
brought up to date the same way, from its last recorded change.

## Scope
- In: an initial baseline of a project that has never archived an SDD change: it is change 0000 (the next number only when a 0000 folder already exists).
- In: a catch-up baseline of a project whose files or logic changed outside SDD: it takes the next change number and covers the difference between the last recorded change and the current state.
- In: the baseline is drafted from the existing code, tests and documents; it records behavior as observed, as is, not as approved by the application's owners.
- In: one change, exempt from the size cap, reviewed capability by capability.
- In: the baseline ends at the spec approval: approved, it goes straight into the living spec, with no design, tasks, implementation or verification.
- In: every gap found is documented: doubtful behavior (a likely bug or unapproved change) flagged as a known gap, never written down as intended, and behavior with no test today, with a findings report for the developers.
- In: the operator is told of the test coverage gap at the baseline approval and decides: hold new work until the tests catch up, or proceed; "hold" is enforced on later changes until the gap is closed or the operator lifts it; "proceed" leaves the gap listed as known gaps.
- Out: any change to production code, tests or data.
- In: before the baseline approval, the operator gets the material to decide whether to link existing tests within the baseline: how many tests exist, how many recorded scenarios the analysis found an existing test for, and the rough effort; when they choose to, each such scenario is linked to its existing test in a record kept with the baseline, no test renamed or changed, and a linked scenario counts as tested.
- Out: writing the missing tests.
- Out: finding and upgrading an existing UI (0018).
- Changes existing behavior: a project with no SDD change started its numbering at 0001 → an initial baseline is change 0000.

## Topics
| Topic | Answer | Source |
| --- | --- | --- |
| why | Teams bring existing systems to SDD; recorded as an ordinary change, a baseline becomes change 1 (ideally change 0) and never reaches the living spec | product owner |
| outcome | "Baselining, to me, draws a line to where we ARE; nothing is touched." Every gap found is documented, missing tests and all, and the operator is notified of the test coverage gap | product owner |
| users | Operators bringing an existing system into SDD, and operators whose project drifted outside SDD | product owner (suggested by agent, confirmed) |
| today | No baseline phase: a baseline can only be run by hand as an ordinary standard change; it takes number 0001, goes far over the size cap, and stops at spec-approved because nothing is built, so the living spec stays empty | product owner |
| scope | Initial baseline as 0000; catch-up baseline as the next change covering the difference since the last recorded change; one change with no size cap; spec approval then straight to the living spec; gaps and missing tests documented; the operator decides on holding new work and, with the analysis data, on linking existing tests in a record that touches no test. Out: code, test or data changes, writing tests | product owner |
| priority | Next | product owner |
| must-never | The baseline changes code, tests or data; a doubtful behavior is written down as intended without being flagged; a gap is left undocumented | product owner (suggested by agent, confirmed) |
| unknowns | How a catch-up baseline finds what changed since the last recorded change | product owner (suggested by agent, confirmed) |
| stakeholders | N/A: the operator's own call, no other team | product owner |
| impact | A new project's first change was 0001; an initial baseline becomes 0000. Later changes may be held while the operator's "hold" decision is open | product owner |
| quality | Holding new work until tests reach the baseline is the operator's decision, recorded and enforced when they choose to hold | product owner |

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->
- How does a catch-up baseline find what changed since the last recorded change? → A: git; sdd.py records the commit that archived the last change and lists the files changed since, outside specs/; without that history, the agent compares the whole code with the living spec (operator, 2026-12-14)
- When is the test coverage gap closed? → A: the hold closes automatically once every recorded scenario has a test naming it; the operator can lift it earlier (operator, 2026-12-14)
- Which changes does a hold stop? → A: feature changes only; defect and hardening changes go through (operator, 2026-12-14)

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->
- A1 2026-12-14: Critic round 1 Q1 and the operator's answer on test linking ("offer the operator the option to bring the linking into scope based on the data available at the time") → Scope: an initial baseline is 0000 for any project with no archived change; linking existing tests moves from Out to an operator option at the baseline approval, as a record with the baseline that touches no test
- A2 2026-12-14: Critic round 2 F11 and F12, and the operator's instruction that the proposal stick to the baselining capability with no mention of any project → Intent and the why, today and priority topics describe the problem in general terms only; the scope topic row matches A1 (test linking is an operator option, not Out)
- A3 2026-12-15: Verifier F1 and F2, Givens that did not yield their Thens → REQ-BSL-011.B2's Given also names test_REQ_SES_001_N1; REQ-BSL-011.N2 starts from the N1 baseline

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-14 | operator in chat: "Approve intent" (2026-12-14) |
| amend | 2026-12-14 | operator in chat: "Approve amendment" (A1, 2026-12-14) |
| amend | 2026-12-14 | operator in chat: "Approve A2" (2026-12-14) |
| spec | 2026-12-14 | operator in chat: "Approve the spec" (2026-12-14) |
| plan | 2026-12-14 | operator in chat: "Approve the plan" (2026-12-14) |
| amend | 2026-12-15 | operator in chat: "Approve A3" (A3, 2026-12-15) |
| results | 2026-12-15 | operator in chat: "Otherwise, approved." (results, 2026-12-15; release 1.8.3) |
