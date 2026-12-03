---
id: {{id}}
title: {{title}}
type: {{type}}
size: mini
assurance: {{assurance}}
status: draft
capabilities: {{capabilities}}
created: {{date}}
---

# {{id}} — {{title}}

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

{{defect}}## Scope
- In:
- Out:

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | | |
| outcome | | |
| users | | |
| today | | |
| scope | | |
| priority | | |
| must-never | | |
| unknowns | | |
| stakeholders | | |

<!-- Terms: when the change uses or defines domain terms, add a `## Terms`
section here holding this table, one row per term:
    | Term | Meaning | Source |
    | --- | --- | --- |
Each meaning comes from the domain sources named in the constitution, never
from general knowledge; Source names where it came from. Archive merges the
rows into specs/lexicon.md. Format: method/format.md. -->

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
<!-- Written by sdd.py approve. Gates: intent (optional, after the interview;
locks Intent, Defect, Scope, Topics, Terms) → plan (locks the spec) → verified
with sdd.py advance verified. In ultra the plan row reads "plan (ultra)", and
the operator's results approval (sdd.py approve results) replaces advance verified. -->
| Gate | Date | Evidence |
| --- | --- | --- |
