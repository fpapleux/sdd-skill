---
id: 0032-propose-interview
title: A formal proposal interview with a full topic set
type: feature
size: standard
assurance: production
status: archived
capabilities: proposal=PRP, lexicon=LEX, approvals=APR, orchestration=ORC
created: 2026-12-01
spec_hash: ee8712de94e1
---

# 0032-propose-interview — A formal proposal interview with a full topic set

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

The operator wants to "define/refine the proposal interview to hit a
comprehensive set of topics that define how you specify software in
general, and balance that with the fact that we're just defining intent at
that point." Today `propose` writes Intent and Scope in the operator's
words and asks at most 3 questions, so what a proposal covers depends on
the agent. The proposal interview becomes a subskill with a thorough topic
set and instructions, so every change starts from the same complete intent,
captured from the product owner (whoever is behind the keyboard), without
going into specification detail.

This change also carries change 0019 (folded in, operator 2026-12-01):
versioning per constitution rule 9 and a GitHub tag for each MINOR.

## Scope
- In:
  - The proposal interview as a subskill: its topic set, how deep each
    topic goes at proposal time, and instructions for the interviewer.
  - The propose phase uses it to capture the product owner's intent.
  - Capturing the list of stakeholders whose input the intent needs.
  - The product vision and the domain (what it is, and the verified
    sources its knowledge comes from) are part of the constitution: init
    asks for them; the vision is captured at init, not as a topic of
    each change; an operator who has none records "declined" (the same
    for the domain). Projects initialized before this version, with no
    Vision or Domain heading, are approved as before.
  - Domain terms come from those sources, never from the model's general
    knowledge: the interview records each term with its source, in a
    lexicon, `specs/lexicon.md` in every project, one canonical form; init
    creates it, a change adds terms, approved at the spec gate and merged
    at archive.
  - SDD adopts it first: this repository's `docs/glossary.md` becomes its
    `specs/lexicon.md` in the canonical form, each term with its source,
    and the glossary's list of changes moves to the README roadmap.
  - sdd.py checks the proposal covered the interview: each core topic
    answered or marked N/A with a reason, or the spec gate refuses.
  - The interview scales by size: standard covers every topic, mini the
    core topics briefly, bug keeps its defect intake; conditional topics
    only when an answer points to them.
  - Change 0019: the versioning process (MINOR per small functional change,
    BUILD on every build and at least once per push) and a GitHub tag for
    each MINOR.
- Design work, verified by review and a dogfood run (project rule 1):
  the topic set and how deep each goes, the interviewer instructions in
  propose (and in init for vision and domain; for a constitution with no
  Vision or Domain section, the agent asks the operator and writes the
  section, or "declined"), the Topics and Terms
  sections in the change templates, the constitution template text, the
  glossary migration to `specs/lexicon.md`, the README roadmap, the
  release notes, and the release process for 0019 (when MINOR and BUILD
  are raised, the GitHub tag `v<MAJOR>.<MINOR>.0`, no push reusing a
  version). sdd.py creates no tag.
- Changes existing behavior: a feature or hardening draft with no Topics
  section passed the spec check → now refused until each core topic is
  covered; changes past their spec gate (or a mini's plan gate) and defect
  changes are not checked.
- Changes existing behavior: next listed `sdd specify` first for any spec
  error → an uncovered core topic now lists `sdd propose` with the missing
  topics first (REQ-ORC-004, REQ-ORC-005 [MODIFIED]).
- Out:
  - Interviewing stakeholders outside the session. Change 0033.
  - Requirements, scenarios and design: they stay in specify and design.
  - Full domain-driven design (taxonomy, bounded contexts). Change 0036.
  - A new BUILD of the UI standard not forcing a design re-approval. Change 0037.
  - Continuous learning (0034) and task clarity (0035).
  - Retiring terms no longer in use. Change 0038.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

- Does sdd.py check that a proposal covered the interview? → Yes: each core topic answered or N/A with a reason, or the spec gate refuses (operator, 2026-12-02)
- Does every change go through the full interview? → No, it scales by size: standard every topic, mini the core topics briefly, bug its defect intake (operator, 2026-12-02)
- Where do the product vision and the domain live? → In the constitution, even before full DDD (operator, 2026-12-02)
- Is the lexicon part of the constitution or its own file? → Its own file, which the constitution points to; terms are added through changes and merged at archive (operator, 2026-12-02)
- Does SDD's own glossary become its lexicon? → Yes: docs/glossary.md becomes specs/lexicon.md, the canonical form for every project; the change list moves to the README (operator, 2026-12-02)
- Which topics are core and which conditional? → Core (9, each answered or N/A with a reason): why (the reason for the change, a problem or an improvement, not pushed to be a problem), outcome (the success criteria, every point given), users, today (brief when the change is to an existing system), scope, priority, must-never, unknowns, stakeholders. Conditional (asked only when an answer points to them): terms (when the conversation shows a domain with its own lexicon), data, systems, constraints, quality, ui, risk, impact (what changes for existing users, data or behavior). Vision is captured at init, not per change; no separate success-measure or alternatives topic (operator, 2026-12-02)
- Where do the answers live? → A short Intent paragraph in the operator's words plus a `## Topics` table (topic, answer, source) that sdd.py checks (operator, 2026-12-02)
- What does the Source column say? → Free text, "product owner" for now, so 0033 can add stakeholders without a format change (operator, 2026-12-02)
- In what order does the interview take the topics? → Why first, then outcome, users, today, scope, the rest; method guidance, not checked by sdd.py (settled by the orchestrator per the operator's standing preference, 2026-12-02)
- How does a new BUILD avoid a design re-approval? → ui update compares the shipped files, not the version number (operator, 2026-12-02); moved out of this change to change 0037 to keep 0032 smaller (operator, 2026-12-02)
- What does next say when a core topic is not covered? → sdd propose, listing the missing topics (operator, 2026-12-02)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-12-02 | Operator said "Approve spec" in Claude Code chat, 2026-12-02, after the review digest; Critic rounds 1-5 closed, 37 findings fixed |
| plan | 2026-12-02 | Operator said "Approve plan" in Claude Code chat, 2026-12-02, after the plan review digest (106 tasks, 136 scenarios) |
| results | 2026-12-02 | Operator said "Approve results" in Claude Code chat, 2026-12-02, after the round-2 Verifier verdict PASS (729 tests, 68 mutations caught, 41 replay mismatches accepted) |
