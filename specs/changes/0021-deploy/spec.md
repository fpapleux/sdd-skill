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
