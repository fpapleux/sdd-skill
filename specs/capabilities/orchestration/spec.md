---
capability: orchestration
prefix: ORC
---

# Capability: orchestration

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- The runner and tier in review records are written by the agent and not verified, like approval rows. (0002-subagent-fanout)
- Read-only subagents are an instruction, not enforced by the host (Q3): no agent files are installed. (0002-subagent-fanout)
- Replay and mutate have no time limit: a test that hangs makes them hang. (0002-subagent-fanout)
- A mutation is a single-line find and replace; changes spanning lines can't be planned. (0002-subagent-fanout)
- Replay and mutate read only the per-test command's exit code: 0 is a pass, anything else a failure. (0002-subagent-fanout)
- A task's test line is run as one test; a task proven by several tests is replayed through its test line only. (0002-subagent-fanout)
- A replay or mutate run that is killed can leave a scratch copy in the system's temporary folder. (0002-subagent-fanout)
- Replay's current-tree pass runs the tests in the working tree itself: files a test writes there are the test's doing, and replay doesn't undo them. (0002-subagent-fanout)
- A task that depends on an earlier task is checked only in the working tree: its red run at that intermediate state is not replayed. (0002-subagent-fanout)
- Clause coverage (REQ-ANL-006) is a word-overlap heuristic: it can miss an uncovered clause and flag a covered one, and it never fails a check. (0003-design-depth-analyze-next)
- A contract entry's content (inputs, outputs, errors) isn't validated, only its presence and well-formedness; its depth is revisited after v1. (0003-design-depth-analyze-next)
- analyze doesn't judge contradictions between requirements, design and tasks, or constitution violations beyond check's own; the Spec Critic and the Architect's review do. (0003-design-depth-analyze-next)
- The quality of a failure mode's wording or an N/A reason isn't judged, only that one is given and is at least three words. (0003-design-depth-analyze-next)
- Interface, failure-mode and contract entries are recognized only in their exact line formats. (0003-design-depth-analyze-next)
- Design-to-requirement and failure-mode findings apply to standard changes only; a mini change keeps its design notes unchecked. (0003-design-depth-analyze-next)
- `next` prints steps and runs nothing, and the steps are advice: a step's result is not proof that it ran. (0003-design-depth-analyze-next)
- `next` can end on a spec gate that refuses when a Critic-round error (a `?` verdict where no round is required, more than 5 questions, an unknown finding type) isn't one that adds a clarify step. (0003-design-depth-analyze-next)
- A tier-line or task-parse error counts as a spec error, so `next` lists `sdd specify` for it at a mini draft instead of `sdd tasks`, and lists no fixing step at designed. (0003-design-depth-analyze-next)
- A change already past the plan gate sees the design-trace and failure-mode findings only in analyze, which no later gate runs; contract findings are check findings from the plan stage on, and no change in specs/ has interface lines today. A change still at designed must add a Failure modes section before plan approval. (0003-design-depth-analyze-next)
- The Architect's failure-mode review, as a read-only strong subagent, and the `design`, `analyze` and `next` method files are design work under project rule 1, verified by review and a dogfood run. (0003-design-depth-analyze-next)
- Several parts of the failure-mode and interface grammar have no scenario of their own: the em dash as a separator, the `*` bullet marker, the split at the last arrow, `N/A` and `interface` in any case, a None reason of exactly two words, and `~~~` fences. (0003-design-depth-analyze-next)
- The REQ-ANL-004 error is tested at production and internal only; it also applies at critical, which the code does and no scenario shows. (0003-design-depth-analyze-next)
- REQ-ORC-004.S13 is tested for a standard change only; a mini change with a GAPS verdict, and a verdict word other than PASS or GAPS (which also gets the gaps gate), have no test. (0003-design-depth-analyze-next)
- No scenario shows that a word shared by several clauses doesn't cover a clause (REQ-ANL-006). (0003-design-depth-analyze-next)
- `design_findings` falls back to the project's level when the report's level isn't valid; no scenario reaches that defensive line. (0003-design-depth-analyze-next)
- A capability declared with two prefixes gets one component checkpoint per prefix, each running part of its tests, not one checkpoint for the capability (0005 Q4). (0008-run-plan)
- A task whose scenario references carry two prefixes is grouped by its first reference only; its other prefix gets no checkpoint from it. (0008-run-plan)
- A run that spans several changes, and components other than capabilities (such as architectural layers), are not planned. (0008-run-plan)
- check at the plan stage and `advance designed` read `Test command:` as its first mention anywhere in the change, and replay and mutate read `Test one:` as its first list line anywhere in the change, not from the design's list line that run-plan reads, so a prose mention or a list line outside the design can stand in for the design's line and the command replay runs can differ from the one run-plan prints; this defect is outside this change, and the operator decides on a separate defect change. (0008-run-plan)
- That `implement` follows the printed plan is method work under project rule 1, verified by review and a dogfood run. (0008-run-plan)
- A test run that never ends is not stopped: sdd.py waits for the command to end. (0008-run-plan)
- A baseline is refused once a task is ticked, but a code edit made before the first tick, outside a task, is not detected: the baseline then holds the edited code's results. (0008-run-plan)
- A red line that holds only after an earlier task's code (`(after T<n>)`) and a `red: pre-existing` line are still written by hand; `test --red` writes neither. (0008-run-plan)
- A runner that can't write JUnit XML gets the exit code and the last 20 lines only: no per-test outcome, no sorting, no red or green line. A project's own adapter that writes the report (as this repository's unittest one, in the design) is the way round it. (0008-run-plan)
- Reuse compares file content, not what the tests read: a change to a file git ignores, an environment variable or a service the tests call doesn't stop a reuse; --rerun runs the step anyway. (0008-run-plan)
- That implement and verify run their test steps through `sdd.py test`, and read its report instead of the output, is method work under project rule 1, verified by review and a dogfood run. (0008-run-plan)
- Only the project folder's absolute path is written as `.`: other local paths in a runner's output (the home folder, a virtual environment, a temporary folder) are kept as they are in the committed last-run.log, and a project rule against local paths in committed files is checked by the operator. (0008-run-plan)
- A red or green line typed by hand in the form sdd.py writes, with "(sdd test <time>)", is not told apart from one sdd.py wrote: the mark isn't checked against a recorded run. (0008-run-plan)
- Two `sdd.py test` runs at the same moment can overwrite each other's report and last run (concurrency is not required at production). (0008-run-plan)
- Duplicate test names in one report are counted as the report lists them, and a name that both passed and failed counts as failed. (0008-run-plan)
- A runner's output is kept whole, with no size cap, and a large last-run.log is committed. (0008-run-plan)
- Files a runner writes that git doesn't ignore (caches, coverage data) change the digest, so no run is reused after them. (0008-run-plan)
- No platform is named: Windows paths in commands and a missing `python3` are not handled. (0008-run-plan)
- A test name with surrounding spaces or a newline doesn't survive baseline.txt, so it isn't matched to the baseline. (0008-run-plan)
- A range with nothing left to run still prints "component checkpoints skipped" when the design has no Test component line (verification F2). (0008-run-plan)
- No test catches the reused suffix on a result line with no report, a submodule in the digest, the skip of a tracked file deleted in the working tree, or write_evidence keeping CRLF line endings and ending its block at a heading (verification F4). (0008-run-plan)
- A file the runner creates gets the umask default mode; only an existing file's mode is kept (verification F3). (0008-run-plan)
- A test run that never ends is not stopped: sdd.py waits for the command to end. (0011-trim-test-runner)
- A runner that can't write JUnit XML gets the exit code and the last 20 lines only: no per-test outcome. A project's own adapter that writes the report (as this repository's unittest one, in the design) is the way round it. (0011-trim-test-runner)
- Two `sdd.py test` runs at the same moment can overwrite each other's report and log (concurrency is not required at production). (0011-trim-test-runner)
- Duplicate test names in one report are counted as the report lists them, and a name that both passed and failed counts as failed. (0011-trim-test-runner)
- A runner's output is kept whole in last-run.log, with no size cap; git ignores it. (0011-trim-test-runner)
- check at the plan stage and `advance designed` read `Test command:` as its first mention anywhere in the change, and replay and mutate read `Test one:` as its first list line anywhere in the change, not from the design's list line that `test` reads, so a prose mention or a list line outside the design can stand in for the design's line and the command replay runs can differ from the one `test` runs; this defect is outside this change, and the operator decides on a separate defect change. (0011-trim-test-runner)
- That implement and verify run their test steps through `sdd.py test`, and read its report instead of the output, is method work under project rule 1, verified by review and a dogfood run. (0011-trim-test-runner)
- No platform is named: Windows paths in commands and a missing `python3` are not handled. (0011-trim-test-runner)
- The known gaps that 0008-run-plan left for the run plan, the baseline, run reuse and the red and green writer describe behavior this change removes. They stay in the living spec until a change can retire gaps (0009), and some then contradict it: "a large last-run.log is committed", "the project folder's absolute path is written as `.`", the run-of files, and the orchestration gaps about the run plan. Gaps this change repeats (a run that never ends, duplicate names, no platform) will be carried twice. (0011-trim-test-runner)
- Whether a question is substantive is not checked by sdd.py; the rule is method text, verified by review and a dogfood run (project rule 1). (0039-substantive-questions)
- The known-gap lines carried from 0003 in the analysis and orchestration capabilities still mention "more than 5 questions" until change 0009 retires known gaps. (0039-substantive-questions)
- Ultra's agent behavior is method text, design work verified by review and a dogfood run under project rule 1, not sdd.py behavior: recognizing an ultra request in any words and never suggesting ultra; running clarify, design, tasks, analyze, implement and verify without the operator; answering the Critic's questions with the recommended option and recording each answer as an assumption and a finding; the single findings report after verification and the disposition discussion; raising a change to the approved intent or scope as a finding instead of amending it. (0040-ultra-mode)
- Writing the execution log, one entry per agent step (every action, decision, test, plan and result) with timestamp, agent model, effort level, action and result, in normal and ultra mode, is method text under project rule 1; sdd.py does not check it (operator's answer). (0040-ultra-mode)
- The replan rule and "after 5 analyses of the same problem, ask for help; in ultra, pause until the operator can attend" in SKILL.md, the implementer role and the next phase are method text under project rule 1. (0040-ultra-mode)
- Tier escalation is method text under project rule 1, for design: after every failed analysis of a task, the Implementer moves up one tier (light to mid to strong) until strong, then keeps analyzing on strong up to 5 analyses of the same problem and asks the operator for help (operator's answer to Q1). This replaces "after two failed attempts" in the implementer role, in format.md's tier escalation line and in SKILL.md's Orchestration "Escalation"; sdd.py still only reads a task's tier history. (0040-ultra-mode)
- In ultra, the run pauses at an amend, constitution or design approval as it does after 5 analyses, until the operator decides (Article 3); open defects stay undecided and go into the findings report, and the agent never runs `defect decide` in ultra; this is method text, not sdd.py behavior. (0040-ultra-mode)
- Merging, pushing and tagging are not sdd.py commands: that ultra does none of them before the findings discussion is an agent rule, not enforced. (0040-ultra-mode)
- `next` and `status` don't show that a change runs in ultra: `next` still prints the review gate for a mini change run in ultra, where `advance verified` refuses and points to `approve results`, and its gate lines still say the operator approves the spec and plan; neither names the intent approval step, and `next` does not show an intent edited after its approval at all: it still lists `sdd specify` and the spec gate, while `status` and `check` report the lock error. (0040-ultra-mode)
- Changes created before this version, 0040 included, have no execution-log.md; the agent creates it when it starts logging. (0040-ultra-mode)
- An ultra request made after a change's last marked gate is not seen by sdd.py, which knows ultra only from a "spec (ultra)" or "plan (ultra)" row: a mini change asked into ultra after its plan gate can still reach verified with `advance verified`. The agent rule still holds the results back until the findings discussion, but nothing enforces it. (0040-ultra-mode)

## Change history
- 0002-subagent-fanout — Subagent fan-out: prime orchestrator, role tiers, scripted verification evidence (2026-10-18): added REQ-ORC-001, added REQ-ORC-002, added REQ-ORC-003
- 0003-design-depth-analyze-next — Design depth, analyze and next (2026-10-21): added REQ-ORC-004, added REQ-ORC-005, added REQ-ORC-006
- 0008-run-plan — A scripted plan of a run's steps and checkpoints (2026-11-25): added REQ-ORC-009, added REQ-ORC-010, added REQ-ORC-011
- 0011-trim-test-runner — Trim the test runner to run one step and report failures (2026-11-30): removed REQ-ORC-009, removed REQ-ORC-010, removed REQ-ORC-011
- 0032-propose-interview — A formal proposal interview with a full topic set (2026-12-02): modified REQ-ORC-004, modified REQ-ORC-005
- 0039-substantive-questions — Questions are limited to substantive ones, not to a count of five (2026-12-02): added REQ-ORC-012
- 0040-ultra-mode — Ultra mode runs every step after the interview without the operator, and every change keeps an execution log (2026-12-03): added REQ-ORC-013, added REQ-ORC-014

## Requirements

### REQ-ORC-001 Tasks carry a model tier
Where a task has a tier line (`  - tier: …` under the task, like its test
line), sdd.py shall accept only `light`, `mid` or `strong`, or an escalation
chain such as `light → mid → strong` in which each `→` step goes up exactly one
tier and the task counts as the last tier; check at the plan stage shall warn
about each task without a tier, and status (text and `--json`) shall show how
many tasks each tier has, counting tasks without a tier as untiered.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a draft whose three tasks have the tiers light, mid and strong | check, then status | exit 0 · no tier warning · status shows "tiers: 1 light, 1 mid, 1 strong" · status --json has "tiers": {"light": 1, "mid": 1, "strong": 1} |
| S2 | happy | a draft whose task T1 has "tier: light → mid" | check | exit 0 · status counts T1 as mid |
| S3 | happy | a draft whose task T1 has "tier: light → mid → strong" | check | exit 0 · status counts T1 as strong |
| N1 | validation | a task with "tier: cheap" | check | exit 1 · the error names T1 and lists light, mid and strong · no file is changed |
| N2 | validation | a task with "tier: strong → light" | check | exit 1 · the error says each step must go up exactly one tier · no file is changed |
| N3 | validation | a task with "tier: Light" | check | exit 1 · the error lists light, mid and strong (tiers are lowercase) · no file is changed |
| N4 | state | a task with two tier lines | check | exit 1 · the error says T1 has more than one tier · no file is changed |
| N5 | validation | a task with "tier: light → strong" | check | exit 1 · the error says each step must go up exactly one tier · no file is changed |
| N6 | validation | a task with "tier: light -> mid" | check | exit 1 · the error says an escalation is written with "→" · no file is changed |
| B1 | boundary | a task with "tier: mid → mid" | check | exit 1 · the error says each step must go up exactly one tier · no file is changed |
| B2 | boundary | a draft where T1 has no tier line and the rest of the plan is valid | check | exit 0 · a warning names T1 as having no tier · no file is changed |
| B3 | boundary | a draft where T1 has "tier: light" and T2 has no tier line | status | the output shows "tiers: 1 light, 1 untiered" · no file is changed |
| B4 | boundary | a draft with no tasks | status | no tiers line is shown · status --json has no "tiers" key |

- N/A dependency: only the change's own files are read; nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-002 Critic rounds record a subagent runner
When `sdd.py round` is run with `--subagent <tier>` (light, mid or strong),
sdd.py shall head the new round "Critic: subagent (<tier>)", and check shall
treat a latest round headed, in any case, "Critic: subagent (strong)" or
"Critic: fresh session" as independent at production and above, and warn
about any other latest round.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard draft at production with requirements | round --subagent strong | exit 0 · the new round is headed "Critic: subagent (strong)" · status clarifying |
| S2 | happy | a production change whose latest round, otherwise complete, is headed "Critic: subagent (strong)" | check | no warning about the Critic's runner |
| N1 | validation | a standard draft with requirements | round --subagent cheap | exit 2 · argparse's error lists light, mid and strong · no round is added · the files are unchanged |
| N2 | validation | a standard draft with requirements | round --subagent strong --fresh | exit 2 · the error says --subagent is not allowed with --fresh · no round is added · the files are unchanged |
| N3 | state | a standard change that is spec-approved | round --subagent strong | exit 1 · the error points to sdd amend · no round is added · the files are unchanged |
| N4 | validation | a production change whose latest round is hand-headed "Critic: subagent (cheap)" | check | a warning says the latest round's runner is not independent · no file is changed |
| B1 | boundary | a production change with an earlier subagent round and a later round headed "Critic: same session" | check | a warning says the latest round ran in the same session · no file is changed |
| B2 | boundary | a production change whose latest round is headed "Critic: subagent" with no tier | check | a warning says the latest round's runner is not independent · no file is changed |
| B3 | boundary | a production change whose latest round is headed "Critic: subagent (mid)" | check | a warning says the latest round's runner is not independent · no file is changed |
| B4 | boundary | an internal change whose latest round is headed "Critic: subagent (light)" | check | no warning about the Critic's runner |

- N/A dependency: only the change's own files are read and written; nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-003 The Verifier's runner is recorded
While a change at production or above is checked at the verify stage, sdd.py
shall warn unless the latest Verifier line of the Verification section names a
fresh session or a strong subagent. A Verifier line is a line outside HTML
comments and fenced code blocks that contains "Verifier:" in any case; the text
after it must begin, in any case, with "fresh session" or "subagent (strong)".

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a production change in verifying with "- Date: 2026-10-14 · Verifier: subagent (strong)" | check --stage verify | no Verifier warning |
| S2 | happy | a production change in verifying with "- Date: 2026-10-14 · Verifier: fresh session (production)" | check --stage verify | no Verifier warning |
| N1 | validation | a production change in verifying with "Verifier: same session" | check --stage verify | a warning says the Verifier should run in a fresh session or a strong subagent · exit 0 when nothing else fails · no file is changed |
| N2 | validation | a production change in verifying with no line containing "Verifier:" | check --stage verify | the same warning · no file is changed |
| N3 | validation | a production change in verifying with "Verifier: subagent (cheap)" | check --stage verify | the same warning · no file is changed |
| N5 | validation | a production change in verifying with "Verifier: subagent (mid)" | check --stage verify | the same warning · no file is changed |
| N4 | state | a production change in draft, with no Verification yet | check | no Verifier warning |
| B1 | boundary | an internal change in verifying with "Verifier: same session" | check --stage verify | no Verifier warning |
| B2 | boundary | a production change with an earlier "Verifier: fresh session" line and a later "Verifier: same session" line | check --stage verify | the warning is shown (the latest line counts) · no file is changed |
| B3 | boundary | a production change with "Verifier: same session" followed by an HTML comment containing "Verifier: subagent (strong)" | check --stage verify | the warning is shown (a comment is not a Verifier line) · no file is changed |
| B4 | boundary | a production change in verifying with "verifier: Fresh Session" | check --stage verify | no Verifier warning |

- N/A dependency: only the change's own files are read; nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-004 Next lists the steps to the next gate
When the operator runs `sdd.py next`, sdd.py shall print the remaining steps of the active change, or of the one `--change` names, in order, one `<n>. sdd <phase>` line each (the propose step of REQ-ORC-005 adds `: finish the interview (missing: <topics>)`), up to the next operator gate, then a `gate:` line naming it, and exit 0 without changing any file; `sdd clarify` is a step, at draft or clarifying (standard) or draft (mini), while a Critic round is required at the change's size and level and the latest round hasn't audited every requirement, or while any finding, question or clarification marker (the bracketed NEEDS CLARIFICATION tag) is open (at any level); a mini change stops after `sdd verify`, and at verified or verifying with a PASS verdict prints no step and the review gate; a change at verifying with a GAPS or unknown verdict prints no step and a gate for the operator's decision; a pending amendment prints `1. sdd amend` and its gate line while no new Amendments entry is logged, and only its gate line once one is; and a change prints only the first of these that applies, with no gate line unless it is the amendment's: abandoned, a changed constitution, a pending amendment, blocked; a status that is not one of the change's size's statuses is an error with exit 1.

A feature draft in these scenarios covers every core topic unless it says
otherwise.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a clean standard draft at production with requirements, every core topic covered and no Critic round | next | "1. sdd clarify" · "gate: the operator approves the spec (sdd approve spec)" · exit 0 |
| S2 | happy | a standard change at spec-approved | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · "gate: the operator approves the plan (sdd approve plan)" |
| S3 | happy | a clean standard change at designed with tasks | next | "1. sdd analyze" · the plan gate line |
| S4 | happy | a standard change at planned with 2 of 5 tasks ticked | next | "1. sdd implement" · "2. sdd verify" · "gate: the operator approves the results (sdd approve results)" |
| S5 | happy | a standard change at verified | next | "1. sdd archive" · "gate: none" |
| S6 | happy | a mini change at planned | next | "1. sdd implement" · "2. sdd verify" · "gate: the operator reviews the verification, then sdd archive" |
| S7 | happy | a standard change at verifying with no verdict | next | "1. sdd verify" · the results gate line |
| S8 | happy | a standard change at verifying whose latest verdict is PASS | next | no step line · the results gate line |
| S9 | happy | a clean mini draft at production with every core topic covered, tasks and a complete Critic round | next | no step line · the plan gate line |
| S10 | happy | a standard change at clarifying whose round has "?" verdicts | next | "1. sdd clarify" · the spec gate line |
| S11 | happy | a mini change at verified | next | no step line · "gate: the operator reviews the verification, then sdd archive" |
| S12 | happy | a mini change at verifying with a PASS verdict | next | the same as S11 |
| S13 | happy | a standard or mini change at verifying whose latest verdict is GAPS | next | no step line · "gate: the operator decides on the gaps (amend or accept), then sdd verify" |
| N1 | state | a change at status blocked | next | exit 0 · exactly "blocked: resolve the blocker, then sdd status" · no gate line · no file is changed |
| N2 | state | an abandoned change, targeted with --change | next | exit 0 · exactly "nothing to run: the change is abandoned" · no gate line · no file is changed |
| N3 | state | an approved spec edited since approval, with no new Amendments entry | next | exit 0 · "1. sdd amend" · "gate: the operator approves the amendment (sdd approve amend)" · no file is changed |
| N11 | state | the same edit, with its Amendments entry logged | next | exit 0 · exactly "gate: the operator approves the amendment (sdd approve amend)" · no step line · no file is changed |
| N12 | state | a blocked change whose constitution changed since approval | next | exit 0 · exactly the constitution line · no file is changed |
| N13 | state | a blocked change whose approved spec was edited since approval, with no new Amendments entry | next | "1. sdd amend" · the amendment gate line · no file is changed |
| N14 | state | an abandoned change whose constitution changed | next | exit 0 · exactly "nothing to run: the change is abandoned" · no file is changed |
| N15 | validation | a change whose front-matter status is "drafty" | next | exit 1 · the error says it cannot list steps because the status "drafty" is unknown · no file is changed |
| N4 | state | no active change | next | exit 1 · the error says there is no active change · no file is changed |
| N5 | state | a repository without specs/ | next | exit 1 · the error says SDD is not initialized · no file is created |
| N6 | validation | no change 9999-none, or an archived change's ID | next --change 9999-none | exit 1 · the error names the ID · no file is changed |
| N7 | state | a standard draft at production whose latest round audits every requirement, with one unanswered question that no finding waits on | next | "1. sdd clarify" · the spec gate line |
| N8 | state | a change whose constitution changed since approval | next | exit 0 · exactly "the constitution changed since approval: review it, then sdd approve (constitution)" · no step line · no gate line · no file is changed |
| N9 | state | a standard change at planned with a requirement added by an amendment, after a round that predates it | next | "1. sdd implement" and the later steps · no "sdd clarify" line · no file is changed |
| N10 | state | a standard draft at prototype with an open clarification marker | next | "1. sdd clarify" · the spec gate line · no file is changed |
| B1 | boundary | a standard change at implementing with all tasks ticked | next | "1. sdd verify" · the results gate line |
| B2 | boundary | a clean standard draft at prototype with requirements and every core topic covered | next | no "sdd clarify" line · the spec gate line |
| B3 | boundary | a clean standard draft at production, every core topic covered, whose latest Critic round covers every requirement with no open finding or question | next | no "sdd clarify" line · the spec gate line |

- N/A dependency: only local files in the repository are read; no program or service is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-005 Next puts the step that fixes a problem first
While a draft or clarifying change that REQ-PRP-001 checks has an
uncovered core topic (no row, a placeholder answer or source, or an N/A
reason under 3 words), `sdd.py next` shall list "sdd propose: finish the
interview (missing: <topics>)" first, naming each uncovered core topic in
core order, all 9 when the Topics section is missing or lacks its header;
while a draft or clarifying change has no requirements or another spec error
(one that `check --stage spec` reports outside the Clarifications section,
a duplicate topic row or a second Topics section included, the missing
header not), it shall list
`sdd specify` next; while a mini draft or a standard change at designed has no tasks or a plan error (one that only the plan stage adds, other than a REQ-ANL-002 to REQ-ANL-005 error), it shall list `sdd tasks`, and at designed, while check or analyze reports an error from REQ-ANL-002 to REQ-ANL-005, `sdd design` before it; each is followed by the steps a clean change has, and a warning never adds a step.

A feature draft in these scenarios covers every core topic unless it says
otherwise.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard draft at production with no requirements | next | "1. sdd specify" · "2. sdd clarify" · the spec gate line |
| S2 | happy | a standard change at designed with no tasks | next | "1. sdd tasks" · "2. sdd analyze" · the plan gate line |
| S3 | happy | a standard change at designed, with tasks and a design-trace error from analyze | next | "1. sdd design" · "2. sdd analyze" · the plan gate line |
| S4 | happy | a mini draft at production with no requirements | next | "1. sdd specify" · "2. sdd tasks" · "3. sdd clarify" · the plan gate line |
| N1 | validation | a standard draft with a missing-coverage check error and a complete round | next | "1. sdd specify" · the spec gate line · no file is changed |
| N2 | validation | a mini draft with requirements, no tasks, a complete round | next | "1. sdd tasks" · the plan gate line · no file is changed |
| N3 | state | a standard change at designed with a design-trace error and no tasks | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · the plan gate line |
| N4 | state | a standard change at planned with a check error | next | "1. sdd implement" and the later steps, with no fixing step · no file is changed |
| N5 | validation | a standard draft whose round has "?" verdicts and no other error | next | "1. sdd clarify" with no "sdd specify" line · the spec gate line · no file is changed |
| N6 | validation | a standard change at designed with tasks and a contract error from REQ-ANL-005 | next | "1. sdd design" · "2. sdd analyze" · the plan gate line · no "sdd tasks" line · no file is changed |
| N7 | validation | a mini draft at production with tasks, a complete round and a "no task plans this scenario" error | next | "1. sdd tasks" · the plan gate line · no "sdd specify" line · no file is changed |
| N8 | state | a standard change at designed whose tasks omit one scenario, so that check --stage plan reports "no task plans this scenario" | next | "1. sdd tasks" · "2. sdd analyze" · the plan gate line · no file is changed |
| B1 | boundary | a standard change at designed with tasks and only warnings | next | "1. sdd analyze" · the plan gate line (no fixing step) |
| B2 | boundary | a standard change at designed with tasks and a failure-mode error from analyze | next | "1. sdd design" · "2. sdd analyze" · the plan gate line |
| S5 | happy | a standard feature draft at production with requirements, no Critic round, and no "why", "outcome" or "stakeholders" row | next | exit 0 · "1. sdd propose: finish the interview (missing: why, outcome, stakeholders)" · "2. sdd clarify" · the spec gate line · no file changed |
| S6 | happy | a mini feature draft with no Topics section, no requirements and no tasks | next | "1. sdd propose: finish the interview (missing: why, outcome, users, today, scope, priority, must-never, unknowns, stakeholders)" · "2. sdd specify" · "3. sdd tasks" · "4. sdd clarify" · the plan gate line |
| N9 | validation | a standard draft whose "users" row answers "TBD" and "priority" row "N/A: later" | next | "1. sdd propose: finish the interview (missing: users, priority)" · no file changed |
| N10 | validation | the S5 draft, also with a requirement missing a required category | next | "1. sdd propose: …" · "2. sdd specify" · no file changed |
| N11 | validation | a draft whose Topics table has the header "\| Topic \| Answer \|" | next | "1. sdd propose: …" naming all 9 core topics · no "sdd specify" line · no file changed |
| N12 | validation | a draft covering every core topic with two "outcome" rows | next | "1. sdd specify" · no propose line · no file changed |
| N13 | state | a defect draft with no Topics section | next | no propose line · the steps as before · no file changed |
| N14 | state | a standard change at spec-approved with no Topics section | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · no propose line |
| N15 | state | the S5 draft, and a constitution changed since approval | next | exit 0 · exactly the constitution line · no file changed |
| N16 | state | a feature change blocked from draft, with no Topics section | next | exit 0 · exactly "blocked: resolve the blocker, then sdd status" · no file changed |
| B3 | boundary | a draft covering every core topic but "priority" | next | "1. sdd propose: finish the interview (missing: priority)" · no file changed |
| B4 | boundary | a draft whose "why" row has an empty source, every core topic answered, and no other spec error | next | "1. sdd propose: finish the interview (missing: why)" · no "sdd specify" line · no file changed |

- N/A dependency: only local files in the repository are read; no program or service is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-006 Status points to analyze before the plan gate
When a standard change is at designed, has tasks and check reports no error, status shall show `next: sdd analyze, then ask for plan approval`, in the text and in `--json`, and otherwise leave its next line unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a clean standard change at designed with tasks | status | the output ends "next: sdd analyze, then ask for plan approval" |
| S2 | happy | the same change | status --json | "next" is "sdd analyze, then ask for plan approval" |
| N1 | state | a standard change at designed with no tasks | status | "next: sdd tasks" as before · no file is changed |
| N2 | validation | a standard change at designed with a check error | status | the "fix the check errors" next line as before · no file is changed |
| B1 | boundary | a standard change at planned | status | "next: sdd implement" as before · no file is changed |
| B2 | boundary | a standard change at designed with tasks and only warnings | status | the new next line · no file is changed |

- N/A dependency: only local files in the repository are read; no program or service is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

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

### REQ-ORC-013 Every new change starts with an empty execution log
When the operator creates a change, at any size and type, sdd.py shall also
create `execution-log.md` in the change's folder, holding a table header with
the columns Timestamp, Agent model, Effort level, Action and Result and no
entry, and name it in the output; sdd.py shall not read the log in any check,
analysis, lock or gate, and archive shall carry it with the change's folder.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project | new parser --title "Parser" --capability parser=PAR --size standard | exit 0 · the change folder holds execution-log.md with the header row "\| Timestamp \| Agent model \| Effort level \| Action \| Result \|", its separator row and no other row · the output names execution-log.md |
| S2 | happy | an initialized project | new fix --title "Fix" --capability parser=PAR (mini) | exit 0 · the folder holds spec.md and execution-log.md with the same header and no entry · the output names execution-log.md |
| S4 | happy | an initialized project | new crash --title "Crash" --capability parser=PAR --type defect --size standard | exit 0 · the folder holds execution-log.md with the same header and no entry · proposal.md has its ## Defect section as today |
| S3 | happy | a verified standard change whose execution-log.md holds 12 entries | archive | exit 0 · specs/archive/<id>/execution-log.md holds the same 12 entries byte-for-byte |
| N1 | state | an otherwise clean standard change at spec-approved, its spec unedited since approval, whose execution-log.md gained 3 rows after approval | check | exit 0 · no amendment is reported · next prints no amend step |
| N2 | validation | a standard draft, otherwise clean, whose execution-log.md holds a row with 2 cells and the text "Verdict: GAPS" | check --stage spec | exit 0 · no line mentions execution-log.md · no file changed |
| N3 | dependency | a verifying standard change, verify-ready, whose execution-log.md was deleted | approve results --evidence "ok (operator)" | exit 0 · status verified · no file is created for the log |
| N4 | validation | an initialized project | new "Bad Slug" --title "x" --capability parser=PAR | exit 1 · the slug error as today · no change folder · no execution-log.md |
| B1 | boundary | a project with change 0040 created before this version, with no execution-log.md | check | exit 0 · no line mentions the log · no file is created |

- N/A access: sdd.py runs locally with no users or roles; who writes log entries is governed by the agent rules

### REQ-ORC-014 The agent rules written by init say to replan and ask for help after 5 analyses
When the operator initializes a project, or refreshes it with `init --force`,
sdd.py shall write in the SDD section of AGENTS.md the rule "When something
breaks: stop, analyze, replan, execute. No blind retries and no brute force
through a defect. After 5 analyses of the same problem, ask the operator for
help. Report every workaround in the findings." in place of the rule "When
something breaks: stop, analyze, think, plan, execute. No blind retries. After
two failed fixes for the same problem, report to the operator.", leaving every
line outside the section unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an empty folder | init --assurance internal | exit 0 · AGENTS.md's SDD section holds the new rule, ending "Report every workaround in the findings." · no line holds "two failed fixes" |
| S2 | state | a project whose AGENTS.md holds "# My project" and the SDD section written by 1.4.0 between its markers | init --force | exit 0 · the section holds the new rule, ending "Report every workaround in the findings.", and not "two failed fixes" · "# My project" and every line outside the markers are unchanged · CLAUDE.md still holds one "@AGENTS.md" line |
| N1 | state | an initialized project whose AGENTS.md holds the 1.4.0 section | init (no --force) | exit 1 · the "already initialized" error as today · AGENTS.md is byte-for-byte unchanged |
| B1 | boundary | an initialized project whose AGENTS.md has no sdd:begin/sdd:end markers and holds the line "After two failed fixes, report" | init --force | exit 0 · the line is kept · one SDD section, holding the new rule, is appended at the end |

- N/A validation: init takes no new input; --assurance is checked as before
- N/A dependency: init writes the same files as before; only the section's text changes
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules
