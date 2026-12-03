---
id: {{id}}
title: {{title}}
type: {{type}}
size: standard
assurance: {{assurance}}
status: draft
capabilities: {{capabilities}}
created: {{date}}
---

# {{id}} — {{title}}

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: intent (optional, after the interview; locks Intent, Defect, Scope, Topics, Terms)
→ spec (locks Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms) → plan → results.
In ultra the spec and plan rows read "spec (ultra)" and "plan (ultra)". -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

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

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
