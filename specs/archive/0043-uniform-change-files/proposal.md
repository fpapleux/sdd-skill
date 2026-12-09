---
id: 0043-uniform-change-files
title: Every change has the same files with the same names, whatever its size
type: feature
size: standard
assurance: production
status: archived
capabilities: changes=CHG, proposal=PRP, evidence=EVD
created: 2026-12-08
intent_hash: f4709bd4fc7e
spec_hash: e497602f8167
---

# 0043-uniform-change-files — Every change has the same files with the same names, whatever its size

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: intent (optional, after the interview; locks Intent, Defect, Scope, Topics, Terms)
→ spec (locks Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms) → plan → results.
In ultra the spec and plan rows read "spec (ultra)" and "plan (ultra)". -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->
From the operator's words (chat, 2026-12-08): "it's confusing for a human that different change types have
different files. Even when/if content can be different, the difference should
be labeled but the file/file names should be consistent. It's the consistency
that I am really after." Today a `mini` change keeps its spec in `spec.md`
and a `standard` change splits it over `proposal.md` and `spec-delta.md`, so
a reader opening a change or the archive finds different files for the same
thing.

## Scope
- In: one set of files with the same names for every change, whatever its
  size: `proposal.md` (front matter, Intent, Scope, Topics, Terms,
  Open questions, Amendments, Approvals), `spec.md` (Requirements, Known
  gaps; today's `spec-delta.md`), `clarifications.md`, `design.md`,
  `tasks.md`, `verification.md` and `execution-log.md`. Where a `mini`
  change's content differs (for example short design notes), the file says
  so. In the operator's words: "this is mainly a filename change from
  spec-delta to spec in reality".
- In: the open drafts in `specs/changes/` move to that layout.
- Out: the archive stays as it is, "leave the archive as history"; sdd.py
  still reads archived changes in their old layout.
- Out: the gates and steps per size stay as they are; a `mini` change keeps
  its single approval.
- Out: a frozen copy of the spec at each approval, and rebuilding the living
  spec by replaying the archive (discussed with the operator, 2026-12-07,
  and dropped from this change on 2026-12-08).

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | "it's confusing for a human that different change types have different files" | product owner |
| outcome | "the file/file names should be consistent"; "Even when/if content can be different, the difference should be labeled" | product owner |
| users | All of them: the operator, reviewers, auditors and the agents running SDD | product owner |
| today | A `mini` change is one file, `spec.md`, holding the spec, design notes, tasks and verification; a `standard` change is `proposal.md`, `spec-delta.md`, `clarifications.md`, `design.md`, `tasks.md` and `verification.md`, with no `spec.md`; both keep `execution-log.md` (suggested from the code, confirmed by the operator) | product owner |
| scope | In: new changes and the open drafts in `specs/changes/` move to the common layout. Out: the archive, "leave the archive as history"; the frozen copy of the spec at each approval and the replay of the archive (dropped 2026-12-08) | product owner |
| priority | "we complete this one now in ultra mode. I'm expecting this to rather small." | product owner |
| must-never | An archived change is altered; a draft loses or rewords any of its text when moved to the new files; sdd.py can no longer read archived changes in their old layout; the gates per size change (a mini change keeps its single approval: only the files change, not the process) (suggested, confirmed by the operator) | product owner |
| unknowns | None: the file set is settled (suggested, confirmed by the operator) | product owner |
| stakeholders | N/A: the operator decides this alone (suggested, confirmed by the operator) | product owner |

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
- Keep migrate (REQ-CHG-005) as a shipped command? → yes, as specified (Q1 A; assumption, ultra, 2026-12-08)
- How do this repo's open drafts move to the uniform files? → as a follow-up step of 0043, not a requirement: verify first runs the development migrate on a scratch copy of specs/ and confirms every line of the drafts is kept; after the results approval and the release, the prime runs the installed sdd.py migrate on this repo in its own commit (project rule 7, pinned tool); the plan and the findings carry this step (Q2 A; assumption, ultra, 2026-12-08)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->
- A1 2026-12-08: the design's failure-mode review found four modes the spec doesn't cover (FM1, FM2, FM7, FM8) → REQ-CHG-005 refuses the whole migrate run before any write when an earlier mini spec.md has an unclosed comment or code fence (new scenario N7); three Known gaps added: an sdd.py of 1.7.0 or earlier reading the uniform files (FM1), another sdd.py run during migrate (FM7), a git merge across the two layouts (FM8)
- A2 2026-12-08: verification findings F4 and F5, the operator chose A ("Accept all") → REQ-CHG-005 gets two scenarios: S6, an earlier standard draft with no execution-log.md and no verification.md gets both created as `new` writes them and spec.md holds its old spec-delta.md's bytes (F5); N8, a write that fails after four files of an earlier mini change were written removes them and leaves spec.md as it was, with no temp file, exit 1 and the earlier change staying moved (F4); requirement text unchanged; tasks T32 and T33 added

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-08 | operator in chat, 2026-12-08: "Approve intent" (0043, ultra run) |
| spec (ultra) | 2026-12-08 | ultra: operator's intent approval, in chat, 2026-12-08: "Approve intent" (0043, ultra run) |
| amend | 2026-12-08 | operator in chat, 2026-12-08: "Approve A1" (amendment A1: FM2 refusal REQ-CHG-005.N7; Known gaps for FM1, FM7, FM8) |
| plan (ultra) | 2026-12-08 | ultra: operator's intent approval, in chat, 2026-12-08: "Approve intent" (0043, ultra run) |
| amend | 2026-12-09 | operator in chat, 2026-12-09: "Approve A2" (amendment A2: REQ-CHG-005.S6 and N8, tasks T32 and T33; findings F4 and F5) |
| results | 2026-12-09 | operator in chat, 2026-12-09: "Approve results" (after the findings discussion: "Accept all", A2 approved, PDF deleted; verify round 5 PASS) |
