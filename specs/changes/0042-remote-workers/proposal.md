---
id: 0042-remote-workers
title: The orchestrator sends subagent work to remote workers in separate environments
type: feature
size: mini
assurance: production
status: draft
capabilities: orchestration=ORC
created: 2026-12-06
---

# 0042-remote-workers — The orchestrator sends subagent work to remote workers in separate environments
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->
Draft, from the operator's words (chat, 2026-12-06), before the proposal
interview: manage much larger codebases, "the kind that we used to send 100
developers at", without compute and memory on one machine becoming the
bottleneck. The orchestrator agent sends a subagent on a task in a separate
environment, on this machine or another (for example a container on a
cluster with all the required setup), injects the mission, and waits for
completion.

## Scope
<!-- Draft, before the proposal interview. The operator's further points
(chat, 2026-12-07), to settle in the interview, possibly as separate changes:
1. Remote workers are an optional configuration.
2. The orchestrator itself can run in a container, freeing the developer's laptop.
3. The central repository can be on Azure DevOps, decoupled from the internal workings.
4. Context, guardrails and constraints are injected into the remote worker at
   enterprise, project and change level.
5. An observability layer. -->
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
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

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
