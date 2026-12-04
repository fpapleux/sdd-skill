---
id: 0041-ui-standard-by-default
title: The shadcn UI standard is the default for every screen
type: feature
size: standard
assurance: production
status: archived
capabilities: ui=UIK
created: 2026-12-04
intent_hash: d59acac99e95
spec_hash: 035d61d62e2e
---

# 0041-ui-standard-by-default — The shadcn UI standard is the default for every screen

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: intent (optional, after the interview; locks Intent, Defect, Scope, Topics, Terms)
→ spec (locks Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms) → plan → results.
In ultra the spec and plan rows read "spec (ultra)" and "plan (ultra)". -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Testing SDD on a separate project, the operator saw that "even following the
SDD the agent had started by designing a page on his own without using the
shadcn components. I had to stop and make him do it." The operator: "How do
we prevent this in the future? the shadcn system should be the default go-to
system always."

## Scope
- In:
  - The UI standard is the default for every change that adds or changes a
    screen: when the project doesn't have it yet, it is set up first. The
    operator opts out only explicitly, recorded in the constitution.
- Out:
  - Proposed by the agent and not chosen by the operator (2026-12-04): the
    interview's `ui` topic blocking the spec and plan approvals until
    `sdd ui setup` has run; the UI lint in the verify check; a report of UI
    files outside the UI app folder.
  - The UI standard's own contents (components, theme, rules): change 0012.
  - Other UI frameworks: change 0014.
  - Kept out after the agent pointed out that the first must-never is then
    not enforced by sdd.py (operator, 2026-12-04: "Keep the default only").

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | An agent following SDD designed a page on its own without the shadcn components, and the operator had to stop it; "the shadcn system should be the default go-to system always" | product owner |
| outcome | "the shadcn system should be the default go-to system always": every screen is built from the shadcn UI standard unless the operator has recorded an opt-out | product owner |
| users | The operator, who should not have to catch it; the agents that build screens | product owner |
| today | Set-up is optional and left to the agent ("ask whether the project should have a UI" when it judges a change adds screens); the UI lint runs only when someone runs npm run lint; files outside the UI folder are not seen | agent (from the method and code) |
| scope | The UI standard is the default for every screen, set up first; the only opt-out is one the operator records in the constitution. The gate block, the lint at verify and the outside-folder report are out | product owner |
| priority | Before 0033 (stakeholder input) | product owner |
| must-never | A screen not built from the shadcn components reaches the results approval unnoticed; the agent decides on its own that a project needs no UI standard; a project with no screens (a CLI, a library) is refused or nagged; setup changes the approved theme or components without a design approval | product owner |
| unknowns | Whether the UI standard had been set up in the operator's test project before the agent built its page (operator: not sure) | product owner |
| stakeholders | N/A: nobody else has a say on this change | product owner |

<!-- Terms: when the change uses or defines domain terms, add a `## Terms`
section here holding this table, one row per term:
    | Term | Meaning | Source |
    | --- | --- | --- |
Each meaning comes from the domain sources named in the constitution, never
from general knowledge; Source names where it came from. Archive merges the
rows into specs/lexicon.md. Format: method/format.md. -->

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-04 | operator in chat, 2026-12-04: "Approve intent" (0041, ultra run) |
| spec (ultra) | 2026-12-04 | ultra: operator's intent approval, in chat, 2026-12-04: "Approve intent" (0041, ultra run) |
| plan (ultra) | 2026-12-04 | ultra: operator's intent approval, in chat, 2026-12-04: "Approve intent" (0041, ultra run) |
| results | 2026-12-04 | operator in chat, 2026-12-04: "Approve results" (after the findings discussion: "Accept all"; verify round 2 PASS) |
