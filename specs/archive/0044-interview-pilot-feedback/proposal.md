---
id: 0044-interview-pilot-feedback
title: The stakeholder interview asks about behaviors in the app's own context
type: feature
size: standard
assurance: production
status: archived
capabilities: stakeholders=STK
created: 2026-12-09
intent_hash: 917f49a90a37
spec_hash: 5ce4db5bd97a
---

# 0044-interview-pilot-feedback — The stakeholder interview asks about behaviors in the app's own context

<!-- Every change is this folder: proposal.md (this file), spec.md,
clarifications.md, design.md, tasks.md, verification.md and execution-log.md.
sdd.py reads them as one document.
Gates of a standard change: intent (optional, after the interview; locks Intent,
Defect, Scope, Topics, Terms) → spec (locks Intent, Defect, Scope, Requirements,
Known gaps, Topics, Terms) → plan → results. In ultra the spec and plan rows read
"spec (ultra)" and "plan (ultra)".
Gates of a mini change: intent (optional) → plan (locks the spec as well) →
verified with sdd.py advance verified. In ultra the plan row reads "plan (ultra)",
and the operator's results approval (sdd.py approve results) replaces advance
verified. -->

## Intent
A pilot of the stakeholder interview with the product owner's team showed
that its questions are too wide and can lose the interviewee, that its
examples are random use cases, that topics an answer opens are left
unexplored, and that the interviewing chat knows too little about the app
to check a point against what it already does. Humans express intent
through examples and through behaviors they want or do not want. The
interview should therefore steer to behaviors, in the app's own context,
follow up on what each answer opens at the depth the interviewee chooses,
and get consistent depth across stakeholders, so the next round of pilot
interviews gives clearer points that are easier to reconcile.

## Scope
- In: examples given by the interview are drawn from the app and the change, never random use cases.
- In: after each answer, the interview looks for topics and areas it opens that are not covered and offers a follow-up; the interviewee decides whether and how deep to go; a topic left aside is recorded as open, not dropped.
- In: the interview file carries the app's context, taken by sdd.py from the specs: the constitution's Vision and the requirement titles of the capabilities the change names, under the same private-detail check; the interviewing chat uses it to say "this is already covered by <behavior>: do you want it changed to <alternative>?"
- In: the eight question areas become the interviewing chat's checklist; the interview opens with behavior questions (what they want it to do, what it must never do, a recent situation from their work), uses situations it makes up from the context for the stakeholder to react to, maps each answer to the areas, and asks a remaining area only near the end, around a concrete case.
- In: "stop at proposal depth" is loosened: behaviors ("when X happens, the app should Y") are welcome as examples of intent; fields, screens and exact values stay out.
- In: ambiguity in an answer is cleared with the stakeholder during the interview.
- In: the interview file opens with a recommended model and effort (a current top model with extended thinking; not a small or fast model), and the chat keeps depth rules: every checklist area is covered, skipped or left open before the close; one or two follow-ups at most per answer unless the stakeholder wants more.
- In: during the reconciliation, the agent may restate each point as a behavior ("when X, the app should Y") beside the stakeholder's words, to affirm the point, never to choose between readings of an ambiguous one; what is still ambiguous goes to the product owner directly, not to a script.
- Out: any change to the return file's layout or to how sdd.py reads returns.
- Out: a stored or checked restatement column in the Stakeholder input table.
- Out: a section of example situations written in the change by the product owner or the agent.
- Out: changes to the product owner's own proposal interview (method/interview.md).
- Changes existing behavior: the interview file held the change's Intent, Scope, Topics and Terms only → it also holds the project's Vision and the requirement titles of the capabilities the change names.

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | Pilot feedback: the base questions are relevant but so wide they may lose the interviewee; examples are random use cases, not this app's; topics the interviewee raises are left unexplored; the file has too little app and domain context for the agent to validate points | product owner |
| outcome | Good enough for the next round of pilot interviews: examples relevant to the app, follow-ups at the interviewee's chosen depth, points checked against existing functionality, questions steered to behaviors, consistent depth | product owner |
| users | The stakeholders interviewed (in their own Claude or Codex chat), the product owner who reconciles their points, and the agent that writes the file and runs the reconciliation | product owner |
| today | The interview file carries the instructions, then the change's Intent, Scope, Topics and Terms; the chat asks eight wide questions in order, with fixed generic examples, and stops at proposal depth | product owner (from the code) |
| scope | Option C plus B: the eight areas as the agent's checklist, behavior-first questions, situations to react to; proposal depth loosened for behaviors; model and effort recommendation with depth rules; context taken automatically from the specs; restatements during reconciliation | product owner |
| priority | Needed for the next round of pilot interviews | product owner |
| must-never | No private details in the interview file; no stakeholder point dropped; the return file's layout unchanged, so returns load as before | product owner |
| unknowns | Whether the "when X, should Y" restatements make the reconciliation easier: tested in the first round of processing returns | product owner |
| stakeholders | N/A: the product owner's own pilot team gave this feedback | product owner |
| impact | The interview file gets new parts (Vision, requirement titles); the interview instructions change; earlier return files still load | product owner |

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
<!-- Spec changes after the spec gate (mini: the plan gate), one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-09 | operator in chat: "Approve intent" (2026-12-09) |
| spec (ultra) | 2026-12-09 | intent row: operator in chat: "Approve intent" (2026-12-09) |
| plan (ultra) | 2026-12-09 | intent row: operator in chat: "Approve intent" (2026-12-09) |
| results | 2026-12-09 | operator in chat: "Approve results" (2026-12-09) |
