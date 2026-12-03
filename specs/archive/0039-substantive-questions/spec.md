---
id: 0039-substantive-questions
title: Questions are limited to substantive ones, not to a count of five
type: feature
size: mini
assurance: production
status: archived
capabilities: orchestration=ORC
created: 2026-12-02
spec_hash: 9f266e7dfbe1
---

# 0039-substantive-questions — Questions are limited to substantive ones, not to a count of five

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

Rounds of questions to the operator are capped at 5. The operator: "We need
to remove that limit and replace it to insist on questions answering
substantive questions and not just all questions about anything." A round
asks every question that matters, and only those.

## Scope
- In:
  - Removing the 5-question cap from Spec Critic rounds (the check that
    refuses more than 5) and from the method text (specify, quick, clarify,
    the Spec Author and Spec Critic roles, the format guide, SKILL.md).
  - A rule for what counts as a substantive question.
- Out:
  - The proposal interview, which has no count limit (change 0032).

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | A round of questions is capped at 5; the operator wants the limit replaced by a rule that only substantive questions are asked, "not just all questions about anything" | product owner |
| outcome | No count limit on questions; every question asked is substantive | product owner |
| users | The operator, who answers the questions; the Spec Critic and Spec Author, who ask them | product owner |
| today | At most 5 questions per round; check refuses a Critic round with more than 5, and the method tells every role to ask at most 5 at a time | product owner |
| scope | See Scope: the cap removed from the round check, the round command and the method text; a rule for substantive questions added | product owner |
| priority | Before 0033, so its specify and clarify run under the new rule | product owner |
| must-never | (suggested) A question the code, the repository, an earlier answer or a safe default already settles is put to the operator | product owner |
| unknowns | N/A: none raised so far | product owner |
| stakeholders | N/A: nobody else has a say on this change | product owner |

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

### REQ-ORC-012 A Critic round may ask any number of questions
sdd.py shall accept any number of questions in a Critic round: no command
(check, approve, next) shall report an error, refuse a gate or list a step
because of how many questions a round has, and a question without an answer
shall count as an open question, as before. When `sdd.py round` adds a
round, its comment shall read "Questions (substantive only, any number)" and
its printed line shall end "then findings and the substantive questions".

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a mini draft whose Critic round has 6 questions, each answered | check | exit 0 · no error about the number of questions |
| N1 | state | a mini draft whose Critic round has 6 questions, the sixth without an answer | check | exit 0 · "1 open question" is reported · no error about the number of questions |
| B1 | boundary | a mini draft whose Critic round has 20 questions, each answered | check | exit 0 · no error about the number of questions |
| S2 | happy | a mini draft with requirements | round | exit 0 · the added round's comment contains "Questions (substantive only, any number)" · the printed line ends "then findings and the substantive questions" · neither contains "at most" |

- N/A validation: only the count of questions changes; how a question and its answer are read is unchanged
- N/A dependency: only the change's own files are read and written; nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

## Known gaps
<!-- Behavior this change deliberately does not handle, one line each.
Required at `prototype` (write "- None" if there are none). Optional otherwise. -->
- Whether a question is substantive is not checked by sdd.py; the rule is method text, verified by review and a dogfood run (project rule 1).
- The known-gap lines carried from 0003 in the analysis and orchestration capabilities still mention "more than 5 questions" until change 0009 retires known gaps.

## Design notes
<!-- Planner: just enough "how" for a small change: modules touched, approach,
test strategy. Keep the test command line; "Test one" runs a single test
for sdd replay and sdd mutate, e.g. `python3 -m unittest {name}`. "Test
component" runs the tests of one capability at a checkpoint; `{prefix}` stands
for its requirement prefix, e.g. `python3 -m unittest -k REQ_{prefix}_`. "Test
report" is the JUnit XML file the runner writes, git-ignored, e.g.
`build/junit.xml`. -->
- sdd.py: `check_rounds` drops the 5-question error; `cmd_round`'s comment
  line reads "Questions (substantive only, any number)" and its printed
  line ends "then findings and the substantive questions".
- Tests: `ClarifyMiniTests.test_at_most_five_questions_per_round` is
  replaced by the four REQ-ORC-012 tests in the same class, using its
  `clar` helper and `ROUND_DONE`.
- Method (design work, project rule 1, verified by review and the 0033
  dogfood run): one "Asking questions" rule in `method/overview.md`: ask
  every substantive question and only those. A question is substantive when
  only the operator can answer it (a product decision) and its answer
  changes a requirement, a scenario, the scope, a must-never or the plan.
  What the code, the repository, an earlier answer or a safe default
  settles is decided and recorded as an assumption, shown at the gate.
  Wording and format are not asked. Most important first, no count limit.
  `spec-critic.md`, `spec-author.md`, `clarify.md` (steps 4 and 8),
  `specify.md`, `quick.md`, `format.md`, `SKILL.md` and the README point to
  it in place of "at most 5". The method text lands with T4, after its
  test is green.
- Release: 1.4.0 (rule 9: a small functional change).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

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

- [x] T1 REQ-ORC-012.S1 A round with 6 answered questions passes
  - tier: mid
  - test: tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_S1_six_answered_questions_pass
  - red: AssertionError: 1 != 0 : check refused the round with 6 questions (1 tests, failures=1: the 5-question error)
  - green: 1 passed, 0 failed, 0 errors (1 tests)
- [x] T2 REQ-ORC-012.N1 A sixth unanswered question blocks only as an open question
  - tier: mid
  - test: tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_N1_sixth_unanswered_question_is_only_open
  - red: AssertionError: 1 != 0 : check refused the round with 6 questions (1 tests, failures=1: the 5-question error)
  - green: 1 passed, 0 failed, 0 errors (1 tests)
- [x] T3 REQ-ORC-012.B1 A round with 20 answered questions passes
  - tier: light
  - test: tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_B1_twenty_answered_questions_pass
  - red: AssertionError: 1 != 0 : check refused the round with 20 questions (1 tests, failures=1: the 5-question error)
  - green: 1 passed, 0 failed, 0 errors (1 tests)
- [x] T4 REQ-ORC-012.S2 The round command names no question limit
  - tier: light
  - test: tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_S2_round_command_names_no_question_limit
  - red: AssertionError: False is not true : printed line ended "then findings and at most 5 questions" (1 tests, failures=1: old wording)
  - green: 1 passed, 0 failed, 0 errors (1 tests)

## Mutations
- M1 REQ-ORC-012.N1 skill/sdd/scripts/sdd.py
  - find: `        answers = {q["id"]: answered(q) for q in rnd["questions"]}`
  - replace: `        answers = {q["id"]: answered(q) for q in rnd["questions"][:5]}`

## Verification
<!-- Verifier: commands run, results, coverage, findings, verdict. -->
- Date: 2026-12-02 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 732 passed, 0 failed, 0 errors, 0 skipped (732 tests) in 60.1s
- Check: `sdd.py check --stage verify` → OK (one warning: no Verifier line yet, which this section supplies)
- Replay: `sdd.py replay --base HEAD` (the implementation is uncommitted on top of 6a90293) → replay: 4 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 1 caught, 0 survived or invalid
- Red evidence: T1–T3 failed on the old 5-question error, T4 on the old "at most 5 questions" wording; each is a real assertion failure about the behavior.
- Coverage: not available (coverage.py not installed). The code change only removes a branch in `check_rounds` and changes two strings in `cmd_round`; no new error branch.
- Method text (project rule 1, by review): `method/overview.md` gains "Asking questions" with every element the Design notes give (only the operator can answer, the answer changes a requirement, scenario, scope, must-never or plan; what code, repository, an earlier answer or a safe default settles becomes an assumption shown at the gate; wording and format not asked; most important first, no count limit). `spec-critic.md`, `spec-author.md`, `clarify.md` (step 4 rewritten, step 8's "more than 5" bullet removed), `specify.md`, `quick.md`, `format.md`, `SKILL.md` and the README point to it; no "at most 5" about questions remains in skill/ or README.md. The capability known-gap lines still naming "more than 5 questions" are listed in Known gaps.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-ORC-012.S1 | tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_S1_six_answered_questions_pass | pass | yes |
| REQ-ORC-012.N1 | tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_N1_sixth_unanswered_question_is_only_open | pass | yes |
| REQ-ORC-012.B1 | tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_B1_twenty_answered_questions_pass | pass | yes |
| REQ-ORC-012.S2 | tests/test_sdd.py::ClarifyMiniTests.test_REQ_ORC_012_S2_round_command_names_no_question_limit | pass | yes |

Findings: none.

Verdict: PASS

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Clarifications
<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the gate at production and above. -->

### Round 1 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-ORC-012 | issues | F1, F2, F3 |

- F1 [contradiction] REQ-ORC-012: N1 expects check to exit 1 for a sixth unanswered question, but check counts an unanswered question that no finding waits on as an open question without an error and exits 0 (only `approve` and `next` act on it; see REQ-ORC-004 N7); the statement's "only a question without an answer blocks the gate" agrees with that, N1's Then does not → fixed: N1's Then is "exit 0 · \"1 open question\" is reported · no error about the number of questions"
- F2 [ambiguity] REQ-ORC-012: the statement names only `sdd.py check`, yet the 5-question error was a round error that `approve spec`, `approve plan` and `next` also read through the same report; say that no command refuses or adds a step for a round because of its number of questions → fixed: the statement now says no command (check, approve, next) reports an error, refuses a gate or lists a step because of how many questions a round has
- F3 [untestable] REQ-ORC-012: "shall not name a limit on questions" is open-ended (S2 checks only for "at most", so "up to 5" or "5 questions" would pass); pin S2's Then to the absence of "at most" and of the number 5 next to "question", or to the exact new wording the design notes give ("Questions (substantive only, any number)", "then findings and the substantive questions") → fixed: the statement and S2 name the exact new wording, and S2 also checks that neither text contains "at most"

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| plan | 2026-12-02 | operator in chat, 2026-12-02: "Approve plan" (also confirms the suggested must-never answer) |
