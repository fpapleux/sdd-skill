---
id: 0011-trim-test-runner
title: Trim the test runner to run one step and report failures
type: feature
size: standard
assurance: production
status: archived
capabilities: evidence=EVD, orchestration=ORC
created: 2026-11-30
spec_hash: 35cf5afd891d
---

# 0011-trim-test-runner — Trim the test runner to run one step and report failures

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Change 0008 (1.0.0) shipped a test runner that grew past what was asked: a printed run plan, a baseline of tests that passed before the change, sorting of failures, reuse of earlier runs, run history kept in git, and red and green lines written by the script. The operator's words: "I want a script that you send a task number to and it automates the run of the tests for that task. You send it a component and it runs the tests of that component. You ask to test all and it runs all the tests. And then it returns a report of execution with which test passed/failed and the output/reason. That's what I asked. I wanted to get out of an agent driving the execution of tests and evaluating each one one at a time." For the operator, who runs large programs with SDD. The outcome: `sdd.py test` is that script and nothing more, and the parts above are removed.

## Scope
- In: `sdd.py test <step>` runs `T<n>` (a task's own test), `component <PREFIX>` or `full`, and reports the counts and each failed or errored test with its reason (REQ-EVD-007, modified); its refusals (REQ-EVD-011, modified).
- In: the full output goes to `specs/.sdd/runs/last-run.log`, git-ignored, the only file the runner writes; no run is reused and nothing is kept in git.
- In: removed from `sdd.py`, its tests and the method text: `run-plan` (REQ-ORC-009 to 011), the baseline and failure sorting inside `test` (REQ-EVD-008), reuse of a run (REQ-EVD-009) and the red and green writer (REQ-EVD-010).
- In (method, project rule 1): implement and verify run each test step through `sdd.py test` and read its report: `method/format.md`, `method/overview.md`, `SKILL.md`, `roles/implementer.md`, `roles/verifier.md`, `phases/implement.md` and `phases/verify.md` lose the run-plan, baseline, `--red`, `--green` and `--rerun` text, and say that `test` exits 1 on any failed test. Implement no longer builds a list of tests that passed before the run; it sorts failures by name with `sort-failures` (REQ-EVD-006 stays available).
- In: README (command list, status, the 0008 roadmap row), the release notes (1.1.0, with an upgrade note: untrack last-run.json and last-run.log, delete baseline.txt and run-of-* files, and the removed forms), and `docs/glossary.md`, a new file in this change.
- Out: `sort-failures` (REQ-EVD-005), `replay` and `mutate` stay as they are.
- Out: the living specs and `specs/archive/0008-run-plan/` are not edited by hand; they change when 0011 is archived.
- Out: running the whole plan unattended, ticking tasks, and choosing tests by impact (change 0010).

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->
- Q1 How does a project upgraded from 1.0.0 lose its tracked run files? → A: sdd.py rewrites `specs/.sdd/runs/.gitignore` to `*` when it lacks it, and the release notes say to untrack and delete the old files (operator, 2026-11-30, Claude Code chat)
- Q2 Where does implement's passed-before list come from with no baseline? → A: nowhere; implement drops it and sorts by name only (operator, 2026-11-30, Claude Code chat)
- Q3 What if the log or .gitignore can't be written after the run? → A: print the report, then an error naming the file, exit 1 (operator, 2026-11-30, Claude Code chat)
- Q4 How are the removed 1.0.0 forms refused? → A: `test baseline` by the step rule; `--red`, `--green` and `--rerun` by the argument parser, exit 2 (operator, 2026-11-30, Claude Code chat)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-11-30 | Operator said "Approve spec" in Claude Code chat, 2026-11-30, after the Critic round 1 was closed |
| plan | 2026-11-30 | Operator said "Approve plan" in Claude Code chat, 2026-11-30, after the walk-through of the 14 tasks |
| results | 2026-11-30 | Operator said "Approve results" in Claude Code chat, 2026-11-30, while the third verifier round was still running; recorded once the verifier wrote Verdict: PASS (round 3, 601 tests, replay 15/15, mutate 63/63) |
