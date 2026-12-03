---
id: 0040-ultra-mode
title: Ultra mode runs every step after the interview without the operator, and every change keeps an execution log
type: feature
size: standard
assurance: production
status: archived
capabilities: orchestration=ORC, approvals=APR, defects=DEF
created: 2026-12-03
spec_hash: dcd70e7822b8
---

# 0040-ultra-mode — Ultra mode runs every step after the interview without the operator, and every change keeps an execution log

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

The operator calls it SDD ultra. "In ultra mode, the agent operates exactly
the same way but once the intent is captured through the extensive
interview, it then goes through all the remaining steps without operator
interaction until verification is complete. Once verification is complete
it comes back to the operator and details the list of findings and discuss
the disposition of those findings with the operator."

Because execution becomes more autonomous, "each change now contains a
change execution log that contains entries for each step executed by an
agent. That should contain: timestamp, agent model, effort level, action
description, result. And that should be added to the normal execution
process too. This will become an auditable trail for the execution of the
change. Every action, every decision, every test, every plan, every
result."

## Scope
- In:
  - An ultra mode: the proposal interview runs with the operator as today;
    every later step up to the end of verification then runs without the
    operator.
  - Ultra runs only when the operator requests it, in any words: `/sdd
    ultra`, `/sdd <anything> ultra mode`, or anything the operator says to
    ask for ultra mode. SDD never suggests it. Any change can run in ultra:
    every size and type, at every assurance level, including critical.
  - An intent approval (`approve intent`), recorded in the change's
    Approvals as "intent": after the complete interview, the operator
    approves the documented intent (Intent, Scope, Topics and Terms; a
    defect's Defect section), their only point of control before work
    begins. It is the operator's own and is never marked ultra. From then
    on, an edit to those sections needs an amendment the operator approves;
    in ultra the run stops for it.
  - In ultra, the operator's intent approval is the tacit approval of every
    later step until verification is complete: it is the evidence of the
    spec and plan approvals, marked as ultra, which sdd.py refuses without
    an "intent" row. The results approval stays with the operator, after
    the findings discussion.
  - In ultra, the agent answers the Critic's questions with its recommended
    option and records each answer as an assumption; every assumption is a
    finding for the operator's disposition.
  - At the end of verification, one report to the operator listing every
    finding, and a discussion of each finding's disposition with the
    operator. Ultra ends there: nothing is archived, merged, pushed or
    tagged before that discussion.
  - In both modes, when something breaks: stop, analyze, replan, execute;
    find a better way than brute-forcing through a defect, and report it in
    the findings. After 5 analyses of the same problem, ask for help; in
    ultra the run pauses until the operator can attend.
  - Changes existing behavior: "after two failed fixes for the same
    problem, report to the operator" → the agent keeps replanning and asks
    for help after 5 analyses (method, SKILL.md and the AGENTS.md/CLAUDE.md
    text that `init` writes).
  - Changes existing behavior: a mini change has a single gate (plan) and
    reaches verified without the operator → a mini change run in ultra also
    needs the operator's results approval, after the findings discussion,
    before it is verified and archived.
  - An execution log in every change, in normal and ultra mode: one entry
    per step an agent executes, with timestamp, agent model, effort level,
    action description and result, covering every action, decision, test,
    plan and result. The agents write it; sdd.py does not check it.
- Out:
  - The proposal interview itself: unchanged (change 0032).
  - Requiring the intent approval outside ultra: in normal mode it is
    optional (change 0033, stakeholder input, will reuse it).

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | Hands-off delivery: the operator's time goes to the intent and to deciding the findings, not to approving each step along the way; and because execution becomes more autonomous, each change needs an auditable trail of what the agents did | product owner |
| outcome | Once the intent is captured, the agent goes through all the remaining steps without operator interaction until verification is complete; it then comes back to the operator with the list of findings and discusses their disposition; each change contains an execution log with an entry for each agent step (timestamp, agent model, effort level, action description, result), in normal and ultra mode | product owner |
| users | The operator (product owner), who runs the interview and decides the dispositions; the agent and its roles, which run the steps in between and write the execution log; anyone auditing a change afterwards | product owner |
| today | The agent stops at every gate (spec, plan, results) and asks the operator each Critic question, so the operator is needed between interview and verification | product owner |
| scope | See Scope: an ultra mode that runs every step after the interview unattended, a findings report with a disposition discussion after verification, and an execution log in every change; the interview is unchanged | product owner |
| priority | Before 0033 (stakeholder input) | product owner |
| must-never | SDD suggests ultra: it must be operator requested; ultra delivers (merges, pushes, tags or archives) before the operator has discussed the findings; the agent records the results approval itself; a question the agent answered or a problem it worked around is missing from the findings; the agent changes the approved intent or scope during the run instead of raising it as a finding | product owner |
| unknowns | N/A: all raised unknowns answered (see Open questions) | product owner |
| stakeholders | N/A: nobody else has a say on this change | product owner |
| risk | Ultra records spec and plan approvals without the operator's words at each gate; the results approval stays with the operator | product owner |
| impact | The two-failed-fixes stop becomes replan, report in the findings, and ask for help after 5 analyses, in both modes | product owner |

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
- How is ultra started? → "It can be requested using /sdd ultra or /sdd <anything> ultra mode. Anything that the operator says to request to operate in ultra mode." SDD never suggests ultra: "It must be operator requested." (operator, 2026-12-03)
- Can a mini change run in ultra? → "yes. Anything, including critical can be run in ultra mode." (operator, 2026-12-03)
- In ultra, does "ask for help after 5 analyses" pause the run? → "Yes, you pause until the operator can attend." (operator, 2026-12-03)
- What is the evidence for the spec and plan approvals in ultra? → "We go through propose the normal way. We perform a complete interview to capture the intent in full detail. The intent is approved by the operator. That approval is then a tacit approval for all subsequent steps until verification is complete." and "I must approve the documented intent because that is my only point of control before work begins." The operator chose a recorded `approve intent` step in the Approvals table. "Only the operator can approve an amendment to the change or to the constitution but after the intent is established, those should not happen. If they do then yes the process should stop." (operator, 2026-12-03)
- How much of the execution log does sdd.py check? → "sdd.py does not check the execution log. It wouldn't have all the answers anyway." (operator, 2026-12-03)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->
- A1 2026-12-03: the design's failure-mode review found two paths of REQ-APR-007 with no scenario (a mini ultra change blocked from verified with no results row; the way back to implementing) → REQ-APR-007.N10 and B4 added
- A2 2026-12-03: the operator corrected how ultra is approved: the evidence for the ultra spec and plan approvals is the operator's approval of the documented intent after the complete interview, not the ultra request → REQ-APR-008 (approve intent) and REQ-APR-009 (the approved intent is locked until an amendment) added; REQ-APR-005 refuses --ultra without an "intent" row (N6, N7, B4 added, S1-S3 and B1-B2 givens and evidence updated); REQ-APR-006 lists the intent approval (N9 added); Scope, Open questions and two Known gaps updated
- A3 2026-12-03: the Verifier found an untested refusal and two known-gap issues (F5–F7); operator: add a scenario for F5, accept F6 as a gap, correct the F7 line → REQ-APR-008.N8 added; Known gaps: the `next` line corrected, the early-amend limit added

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-12-03 | operator in chat, 2026-12-03: "Approve spec" (after two Critic rounds; confirms the ultra mark and the header-only execution log) |
| amend | 2026-12-03 | operator in chat, 2026-12-03: "Approve amendment" (A1: REQ-APR-007.N10 and B4 added) |
| amend | 2026-12-03 | operator in chat, 2026-12-03: "Approve amendment" (A2: approve intent REQ-APR-008, the intent lock REQ-APR-009, REQ-APR-005 and 006 changed; recorded once the tasks covered it) |
| plan | 2026-12-03 | operator in chat, 2026-12-03: "Approve plan" (revised after A2: 77 tasks, 99 scenarios) |
| amend | 2026-12-03 | operator in chat, 2026-12-03: "Approve amendment" (A3: REQ-APR-008.N8 added; Known gaps: the next line corrected, the early-amend limit accepted) |
| results | 2026-12-03 | operator in chat, 2026-12-03: "Approve results" (after verify round 6, Verdict: PASS; three wording notes left as notes) |
