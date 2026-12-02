---
id: 0034-continuous-learning
title: SDD learns from its findings: per project, per operator and for the shared skill
type: feature
size: mini
assurance: production
status: draft
capabilities: 
created: 2026-12-02
---

# 0034-continuous-learning — SDD learns from its findings: per project, per operator and for the shared skill

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

From a team discussion (2026-12-02): verification findings should stop the same implementation errors from coming back. Three levels of learning: local (adapt to the current project), operator (improve how SDD works with one developer), and shared (improve the central skill for every user). Shared improvements must update the central skill; who approves them and how a local lesson becomes a shared one are open. Early draft: needs the proposal interview.

## Scope
- In:
  - Capturing lessons from verification findings and defects.
  - Applying them at the project, operator and shared-skill levels.
  - How a local lesson is proposed for the shared skill, and who approves it.
- Out:
  - Changing the gates or approvals themselves.

## Requirements
<!-- Spec Author: one block per requirement. Grammar: method/format.md.

### REQ-CHK-001 Guest can pay without an account
When a visitor without a session submits a valid cart and email address,
the checkout service shall create a paid order and queue a confirmation email.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a cart with 2 in-stock items, no session | the visitor pays with "a@b.c" | an order is "paid" · an email is queued to "a@b.c" |
| N1 | validation | a valid cart, no session | the visitor submits email "abc" | error "invalid email" · no order · no charge |

- N/A access: guest flow has no identity; abuse is covered by REQ-SEC-002

Get the next free ID with `sdd.py next-req <PREFIX>`. -->

## Known gaps
<!-- Behavior this change deliberately does not handle, one line each.
Required at `prototype` (write "- None" if there are none). Optional otherwise. -->

## Design notes
<!-- Planner: just enough "how" for a small change: modules touched, approach,
test strategy. Keep the test command line; "Test one" runs a single test
for sdd replay and sdd mutate, e.g. `python3 -m unittest {name}`. "Test
component" runs the tests of one capability at a checkpoint; `{prefix}` stands
for its requirement prefix, e.g. `python3 -m unittest -k REQ_{prefix}_`. "Test
report" is the JUnit XML file the runner writes, git-ignored, e.g.
`build/junit.xml`. -->
- Test command:
- Test one:
- Test component:
- Test report:

## Tasks
<!-- Planner: one task per scenario; schedule each negative next to its happy path.

- [ ] T1 REQ-CHK-001.S1 Guest pays for a cart
  - tier: mid
  - test:
  - red:
  - green:

Implementer: fill test/red/green while working, then tick the box.
When the constitution asks for a mutation check, add a "## Mutations"
section after the tasks (format: method/format.md). -->

## Verification
<!-- Verifier: commands run, results, coverage, findings, verdict. -->

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Clarifications
<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the gate at production and above. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
