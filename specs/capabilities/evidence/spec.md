---
capability: evidence
prefix: EVD
---

# Capability: evidence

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
- sort-failures reads the names the agent gives it; it doesn't run tests or read a runner's report. (0005-scoped-test-runs)
- A failing test outside the change is sorted outside, even when it passed before the run; telling it apart needs a baseline (follow-up change). (0005-scoped-test-runs)
- The component command is not checked to select a capability's tests: a command that selects none passes. (0005-scoped-test-runs)
- The defect log is plain text: a hand edit that keeps the row format is not detected, and decisions and close evidence are recorded by the agent, not verified, like approval rows. (0005-scoped-test-runs)
- Deleting specs/defects.md restarts the numbering at D1. (0005-scoped-test-runs)
- A defect's severity can't be changed after it is added; the operator's view of it goes in the decision. (0005-scoped-test-runs)
- The same failure seen in several tests gives several defects; one test has at most one open defect. (0005-scoped-test-runs)
- Two defect commands run at the same moment can write the same ID (concurrency is not required at production). (0005-scoped-test-runs)
- next-req counts requirement IDs written with hyphens in specs/defects.md test names, so it can skip a number. (0005-scoped-test-runs)
- The method's part (implement ranges, the three test levels, the stop conditions, the triage report, what a capability is) is design work under project rule 1, verified by review and a dogfood run. (0005-scoped-test-runs)
- sort-failures doesn't check the list, beyond warning when it names no test: that its tests passed, or that it was recorded before the run's first task. It reads the names the agent gives it. (0007-passed-before)
- A test renamed during the run is not on the list under its new name, so REQ-EVD-005 alone sorts it. (0007-passed-before)
- A test that passed before and fails because the change deliberately alters the behavior it checks is a regression until the Implementer updates it; the list can't mark an intended change. (0007-passed-before)
- Without --passed-before, sort-failures sorts by name only, as in 0.19.0, and doesn't warn that no list was given. (0007-passed-before)
- REQ-EVD-005's text doesn't mention `--passed-before`; when the option is given, REQ-EVD-006 decides the lines it changes, and REQ-EVD-005 stays as it is. (0007-passed-before)
- The method's part (recording the list before the run's first task and giving it at every sort) is design work under project rule 1, verified by review and a dogfood run. (0007-passed-before)
- A capability declared with two prefixes gets one component checkpoint per prefix, each running part of its tests, not one checkpoint for the capability (0005 Q4). (0008-run-plan)
- A task whose scenario references carry two prefixes is grouped by its first reference only; its other prefix gets no checkpoint from it. (0008-run-plan)
- run-plan prints the `Test component:` command as written: a command without `{prefix}` or with a quote that doesn't close is reported by check at the plan stage (REQ-EVD-004), not by run-plan. (0008-run-plan)
- run-plan runs no step, ticks no task and records no evidence; `sdd.py test` runs the steps (REQ-EVD-007), and ticking a task stays the agent's. (0008-run-plan)
- A run that spans several changes, and components other than capabilities (such as architectural layers), are not planned. (0008-run-plan)
- The plan lists the test steps only: `advance implementing` at planned and the check after each task stay in implement.md (round 1 Q1); the sorts are in the `test` report (REQ-EVD-007). (0008-run-plan)
- check at the plan stage and `advance designed` read `Test command:` as its first mention anywhere in the change, and replay and mutate read `Test one:` as its first list line anywhere in the change, not from the design's list line that run-plan reads, so a prose mention or a list line outside the design can stand in for the design's line and the command replay runs can differ from the one run-plan prints; this defect is outside this change, and the operator decides on a separate defect change. (0008-run-plan)
- That `implement` follows the printed plan is method work under project rule 1, verified by review and a dogfood run. (0008-run-plan)
- A test run that never ends is not stopped: sdd.py waits for the command to end. (0008-run-plan)
- A step reuses only the last run (Q4), so steps that alternate (a task, its component, the full suite) rarely reuse one; earlier runs stay as run-of files that git ignores, on the machine that ran them. A change planned before this rule has no baseline.txt, so its runs sort as REQ-EVD-005 did, with the warning. (0008-run-plan)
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
- A test line holding `{name}` or `{file}`, or several `::`, is filled as replay fills it (REQ-EVD-001), for the defect change on the loose readers. (0008-run-plan)
- No platform is named: Windows paths in commands and a missing `python3` are not handled. (0008-run-plan)
- A test name with surrounding spaces or a newline doesn't survive baseline.txt, so it isn't matched to the baseline. (0008-run-plan)
- A range with nothing left to run still prints "component checkpoints skipped" when the design has no Test component line (verification F2). (0008-run-plan)
- No test catches the reused suffix on a result line with no report, a submodule in the digest, the skip of a tracked file deleted in the working tree, or write_evidence keeping CRLF line endings and ending its block at a heading (verification F4). (0008-run-plan)
- A file the runner creates gets the umask default mode; only an existing file's mode is kept (verification F3). (0008-run-plan)
- `sdd.py test` runs one step; it prints no plan of steps, records no baseline, reuses no earlier run and writes no red or green line (the operator's decision of 2026-11-30). The agent decides when to run each step, sorts failures with `sort-failures` (REQ-EVD-005) and writes red and green lines by hand. (0011-trim-test-runner)
- A test run that never ends is not stopped: sdd.py waits for the command to end. (0011-trim-test-runner)
- A runner that can't write JUnit XML gets the exit code and the last 20 lines only: no per-test outcome. A project's own adapter that writes the report (as this repository's unittest one, in the design) is the way round it. (0011-trim-test-runner)
- Two `sdd.py test` runs at the same moment can overwrite each other's report and log (concurrency is not required at production). (0011-trim-test-runner)
- Duplicate test names in one report are counted as the report lists them, and a name that both passed and failed counts as failed. (0011-trim-test-runner)
- A runner's output is kept whole in last-run.log, with no size cap; git ignores it. (0011-trim-test-runner)
- A test line holding `{name}` or `{file}`, or several `::`, is filled as replay fills it (REQ-EVD-001), for the defect change on the loose readers. (0011-trim-test-runner)
- check at the plan stage and `advance designed` read `Test command:` as its first mention anywhere in the change, and replay and mutate read `Test one:` as its first list line anywhere in the change, not from the design's list line that `test` reads, so a prose mention or a list line outside the design can stand in for the design's line and the command replay runs can differ from the one `test` runs; this defect is outside this change, and the operator decides on a separate defect change. (0011-trim-test-runner)
- That implement and verify run their test steps through `sdd.py test`, and read its report instead of the output, is method work under project rule 1, verified by review and a dogfood run. (0011-trim-test-runner)
- No platform is named: Windows paths in commands and a missing `python3` are not handled. (0011-trim-test-runner)
- The known gaps that 0008-run-plan left for the run plan, the baseline, run reuse and the red and green writer describe behavior this change removes. They stay in the living spec until a change can retire gaps (0009), and some then contradict it: "a large last-run.log is committed", "the project folder's absolute path is written as `.`", the run-of files, and the orchestration gaps about the run plan. Gaps this change repeats (a run that never ends, duplicate names, no platform) will be carried twice. (0011-trim-test-runner)

## Change history
- 0002-subagent-fanout — Subagent fan-out: prime orchestrator, role tiers, scripted verification evidence (2026-10-18): added REQ-EVD-001, added REQ-EVD-002, added REQ-EVD-003
- 0005-scoped-test-runs — Scoped test runs and a defect log (2026-10-28): added REQ-EVD-004, added REQ-EVD-005
- 0007-passed-before — Tests that passed before the run count as regressions (2026-11-03): added REQ-EVD-006
- 0008-run-plan — A scripted plan of a run's steps and checkpoints (2026-11-25): added REQ-EVD-007, added REQ-EVD-008, added REQ-EVD-009, added REQ-EVD-010, added REQ-EVD-011
- 0011-trim-test-runner — Trim the test runner to run one step and report failures (2026-11-30): modified REQ-EVD-007, modified REQ-EVD-011, removed REQ-EVD-008, removed REQ-EVD-009, removed REQ-EVD-010
- 0043-uniform-change-files — Every change has the same files with the same names, whatever its size (2026-12-09): modified REQ-EVD-002

## Requirements

### REQ-EVD-001 Replay the tests against the base revision
When `sdd.py replay --base <rev>` is run, sdd.py shall run each ticked task's
test through the design's per-test command, once in a scratch copy of the base
revision over which every current test file is laid and once in the current
working tree, and shall print each command it runs and each task as confirmed
or as a mismatch, exiting 1 if any task is a mismatch. A task is a mismatch
when it has no test line, when its test fails in the working tree, when it
claims a red run and its test passes at the base, or when it claims
pre-existing behavior and its test fails at the base. A task whose red line
contains "(after T<n>)", naming a task listed before it, depends on that task:
its test runs only in the working tree, and it is reported "confirmed now
(depends on T<n>)" when the test passes, or as a mismatch when it fails. The
per-test command is
the design's `Test one:` line, in which `{test}` stands for the task's test
line and `{file}` and `{name}` for its parts before and after `::`; it runs
from the root of the copy or of the working tree. The current test files are
the files format.md counts as test files, tracked or untracked and not ignored
by git. The working tree is unchanged when `git status --porcelain` and the
content of its tracked and untracked, not ignored, files are the same before
and after the run.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a ticked red task whose test fails at the base revision and passes now | replay --base <base> | exit 0 · T1 is reported confirmed · the working tree is unchanged · no scratch copy is left |
| S2 | happy | a ticked pre-existing task whose test passes at the base revision and now | replay --base <base> | exit 0 · T1 is reported confirmed |
| N1 | state | a ticked red task whose test passes at the base revision | replay --base <base> | exit 1 · T1 is reported as a mismatch: red claimed, but the test passes at the base · the working tree is unchanged |
| N2 | state | a ticked pre-existing task whose test fails at the base revision | replay --base <base> | exit 1 · T1 is reported as a mismatch: pre-existing claimed, but the test fails at the base · the working tree is unchanged |
| N3 | state | a ticked task whose test fails in the current working tree | replay --base <base> | exit 1 · T1 is reported as a mismatch: the test fails now · the working tree is unchanged |
| N4 | validation | a design without a `Test one:` line | replay --base <base> | exit 1 · the error names the "Test one:" line · no test is run |
| N5 | validation | a base revision "nosuchrev" that git doesn't know | replay --base nosuchrev | exit 1 · the error names "nosuchrev" · no test is run |
| N6 | dependency | a project folder that is not a git repository | replay --base HEAD | exit 1 · the error says replay needs a git repository · no test is run |
| N7 | dependency | a `Test one:` command that doesn't exist, e.g. "no-such-runner {test}" | replay --base <base> | exit 1 · every ticked task is reported as a mismatch because its test fails now · the working tree is unchanged |
| N8 | validation | a ticked task with an empty test line | replay --base <base> | exit 1 · T1 is reported as a mismatch: no test to run · no command is run for T1 · the working tree is unchanged |
| N9 | validation | "Test one: `runner {file} {name}`" and the test line "tests/t_x.py", without "::" | replay --base <base> | exit 1 · T1 is reported as a mismatch: the test line has no "::" · no command is run for T1 |
| N10 | validation | a change with ticked tasks | replay, without --base | exit 2 · argparse's error names --base · no test is run |
| B1 | boundary | one ticked task and one unticked task | replay --base <base> | the unticked task is reported as skipped and its test is not run |
| B2 | boundary | a change with no ticked task | replay --base <base> | exit 0 · the output says there is nothing to replay |
| B3 | boundary | "Test one: `runner {file} {name}`" and the test line "tests/t_x.py::Cases.test_a" | replay --base <base> | the output shows the command "runner tests/t_x.py Cases.test_a" · the working tree is unchanged |
| B4 | boundary | a ticked pre-existing task whose test reads tests/fixtures/f.json, a fixture that is untracked and not ignored | replay --base <base> | exit 0 · T1 is reported confirmed (the fixture is laid over the base copy) · the working tree is unchanged |
| S3 | happy | a ticked task T2 whose red line is "pre-existing (after T1) — T1's code already does it", whose test fails at the base and passes now | replay --base <base> | exit 0 · T2 is reported "confirmed now (depends on T1)" · T2's test is not run at the base |
| S4 | happy | a ticked task T2 whose red line is "AssertionError (after T1): warning shown", whose test passes at the base and now | replay --base <base> | exit 0 · T2 is reported "confirmed now (depends on T1)" · T2's test is not run at the base |
| N11 | state | a ticked task T2 whose red line contains "(after T1)" and whose test fails now | replay --base <base> | exit 1 · T2 is reported as a mismatch: the test fails now · the working tree is unchanged |
| B5 | boundary | a ticked task T1 whose red line is "pre-existing (after T2) — see T2", naming a later task, and whose test fails at the base | replay --base <base> | exit 1 · T1 is reported as a mismatch: pre-existing claimed, but the test fails at the base |
| B6 | boundary | a ticked task T2 whose red line is "AssertionError: 'T1 skipped' not found", mentioning T1 without "(after", and whose test passes at the base and now | replay --base <base> | exit 1 · T2 is reported as a mismatch: red claimed, but the test passes at the base |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-002 The change lists its planned mutations
sdd.py shall read a `## Mutations` section, in tasks.md (in spec.md for a
mini change in the earlier mini layout) and not counted toward the size cap, in which
each entry is a line `- M<n> <scenario> <file>` followed by `  - find:` and
`  - replace:` lines whose text is everything between the line's first and
last backtick, and check shall report as an error an entry with a missing
field, a duplicate ID, a scenario that isn't one of this change's, a file path
that is absolute or leads outside the project, or a replace text equal to its
find text.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a Mutations entry "- M1 REQ-DUR-001.N1 src/dur.py" with "  - find: `return 0`" and "  - replace: `return 1`" | check | exit 0 · no mutation error |
| N1 | validation | entry M1 without a replace line | check | exit 1 · the error names M1 and "replace" · no file is changed |
| N2 | validation | entry M1 naming the scenario REQ-DUR-001.N9, which isn't a scenario of this change | check | exit 1 · the error names M1 and REQ-DUR-001.N9 · no file is changed |
| N3 | validation | entry M1 without a file | check | exit 1 · the error names M1 and "file" · no file is changed |
| N4 | state | two entries with the ID M1 | check | exit 1 · the error says M1 is a duplicate · no file is changed |
| N5 | validation | entry M1 with the file "../x.py" | check | exit 1 · the error names M1 and "../x.py" · no file is changed |
| N6 | validation | entry M1 with the absolute file "/src/dur.py" | check | exit 1 · the error names M1 and "/src/dur.py" · no file is changed |
| N7 | validation | entry M1 with "  - find: return 0", without backticks | check | exit 1 · the error names M1 and "find" · no file is changed |
| B1 | boundary | a change with no Mutations section | check | exit 0 · no mutation error |
| B2 | boundary | entry M1 whose replace text equals its find text | check | exit 1 · the error says M1 changes nothing · no file is changed |
| B3 | boundary | entry M1 with "  - replace: ``", an empty replace | check | exit 0 · no mutation error (the find text is deleted) |
| B4 | boundary | a standard change with a 30-line Mutations section in tasks.md | status | the spec line count is the same as without the section · no file is changed |
| B5 | boundary | a mini change in the uniform files with a 30-line Mutations section in tasks.md holding M1 | check | no mutation error · the spec line count is the same as without the section · no file is changed |

- N/A dependency: only the change's own files are read; whether the named file exists is checked by mutate (REQ-EVD-003)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-003 Run the planned mutations
When `sdd.py mutate` is run, sdd.py shall, for each mutation, run the tests of
the tasks that plan its scenario through the design's per-test command, first
in a scratch copy of the working tree and then in a scratch copy where the
find text, which must occur exactly once in the file, is replaced; it shall
print the mutation as caught when every test passes before and at least one
fails after, survived when every test passes both times, and invalid
otherwise, and exit 1 if any mutation survived or is invalid. A scratch copy
holds the tracked files and the untracked files git doesn't ignore; mutate
needs a git repository and never writes outside its scratch copies.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a mutation that breaks the rule its scenario's test checks | mutate | exit 0 · M1 is reported caught · the working tree is unchanged · no scratch copy is left |
| N1 | state | a mutation that the scenario's test doesn't notice | mutate | exit 1 · M1 is reported survived · the working tree is unchanged |
| N2 | state | a mutation whose scenario's test already fails without it | mutate | exit 1 · M1 is reported invalid: the test fails without the mutation · the working tree is unchanged |
| N3 | validation | a find text that doesn't occur in the file | mutate | exit 1 · M1 is reported invalid: the find text is not in the file · no test is run for M1 |
| N4 | validation | a find text that occurs twice in the file | mutate | exit 1 · M1 is reported invalid: the find text occurs 2 times · no test is run for M1 |
| N5 | validation | a design without a `Test one:` line | mutate | exit 1 · the error names the "Test one:" line · no test is run |
| N6 | dependency | a mutation naming a file that doesn't exist | mutate | exit 1 · M1 is reported invalid: the file doesn't exist · no test is run for M1 |
| N7 | dependency | a mutation whose scenario is planned by a task with no test line | mutate | exit 1 · M1 is reported invalid: no test to run · no test is run for M1 |
| N8 | dependency | a project folder that is not a git repository | mutate | exit 1 · the error says mutate needs a git repository · no test is run |
| N9 | validation | a mutation whose scenario no task plans | mutate | exit 1 · M1 is reported invalid: no test to run · no test is run for M1 |
| B1 | boundary | a change with no Mutations section | mutate | exit 0 · the output says no mutations are planned |
| B2 | boundary | two mutations, one caught and one survived | mutate | exit 1 · both are reported, M1 caught and M2 survived |
| B3 | boundary | a find text "`    return total`" with four leading spaces, which occurs once with them and twice without | mutate | exit 0 · M1 is reported caught (the leading spaces are kept) · the working tree is unchanged |
| B4 | boundary | a mutation whose scenario two tasks plan, failing the first task's test and passing the second's | mutate | exit 0 · M1 is reported caught |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-004 The design names a component test command
Where the design (design.md of a standard change, the Design notes of a mini one) has a list line (`-` or `*`) `Test component: <command>`, as `Test one:` is written, sdd.py shall take its text, without surrounding backticks, as the component command, in which every `{prefix}` stands for a capability's requirement prefix; check at the plan stage and later shall report as an error a component command without `{prefix}`, one whose quotes don't close, or a second `Test component:` line, and shall warn, without failing, when the design has no component command or an empty one, saying that the component checkpoints will be skipped.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an otherwise clean change at designed whose design has "- Test component: `python3 -m unittest tests.test_x -k REQ_{prefix}_`" | check --stage plan | exit 0 · no warning or error mentions "Test component" |
| N1 | validation | the S1 change with "- Test component: `python3 -m unittest`" | check --stage plan | exit 1 · the error names "Test component" and "{prefix}" · no file is changed |
| N2 | validation | the S1 change with "- Test component: `runner -k 'REQ_{prefix}`" | check --stage plan | exit 1 · the error names "Test component" and says a quote is not closed · no file is changed |
| N3 | state | the S1 change with two "Test component:" lines | check --stage plan | exit 1 · the error says the design has more than one "Test component:" line · no file is changed |
| B1 | boundary | the S1 change without a "Test component:" line | check --stage plan | exit 0 · a warning says there is no "Test component:" line and component checkpoints will be skipped · no file is changed |
| B2 | boundary | the S1 change with an empty "- Test component:" line | check --stage plan | exit 0 · the B1 warning · no file is changed |
| B3 | boundary | a standard draft with requirements, no tasks and no design | check --stage spec | no warning or error mentions "Test component" |
| B5 | boundary | the S1 change with "Test component: `runner -k REQ_{prefix}_`" written without a list marker | check --stage plan | the B1 warning (only a list line counts) · no file is changed |
| B6 | boundary | an otherwise clean mini draft with tasks whose Design notes have "- Test component: `runner -k REQ_{prefix}_`" | check --stage plan | exit 0 · no warning or error mentions "Test component" · no file is changed |

- N/A dependency: only the change's own files are read; no command is run
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-005 Sort failing tests into regressions, expected failures and the rest
When `sdd.py sort-failures <file>` is run for the active change or the one `--change` names, with a file of failing test names, one per line (blank lines skipped, surrounding spaces removed), sdd.py shall print one line per distinct name, in file order: `regression: <name> (<scenario>, <task> done)` when the name carries a scenario ID of the change (in the forms check --stage verify recognizes, such as REQ-DUR-001.S1 or test_REQ_DUR_001_S1, in any case) that a ticked task plans; `expected: <name> (<scenario>, <task> not done)` when it carries a scenario ID of the change and no ticked task plans any of them; and `outside: <name>` otherwise; the scenario printed is the first ID in the name that decides the line (for a regression, the first that a ticked task plans), and the task is the first in plan order that plans it (a ticked one for a regression), or `no task`; then `sorted: <r> regression, <e> expected, <o> outside the change`, exiting 1 when r is above 0 and 0 otherwise, and changing no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a change with T1 ticked planning REQ-DUR-001.S1, T2 unticked planning REQ-DUR-001.N1, and failed.txt listing test_REQ_DUR_001_S1_parses and test_REQ_DUR_001_N1_rejects | sort-failures failed.txt | "regression: test_REQ_DUR_001_S1_parses (REQ-DUR-001.S1, T1 done)" · "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)" · "sorted: 1 regression, 1 expected, 0 outside the change" · exit 1 · no file is changed |
| S2 | happy | the S1 change, which has no scenario S10, and failed.txt listing test_REQ_DUR_001_N1_rejects, test_legacy_total and test_REQ_DUR_001_S10_x | sort-failures failed.txt | the "expected:" line · "outside: test_legacy_total" · "outside: test_REQ_DUR_001_S10_x" · "sorted: 0 regression, 1 expected, 2 outside the change" · exit 0 · no file is changed |
| N1 | dependency | the S1 change and no file missing.txt | sort-failures missing.txt | exit 1 · the error names missing.txt · no "sorted:" line · no file is created |
| N2 | validation | failed.txt with "  test_REQ_DUR_001_N1_rejects  ", a blank line and the same name again | sort-failures failed.txt | one "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)" line · "sorted: 0 regression, 1 expected, 0 outside the change" · no file is changed |
| N3 | state | no active change, and failed.txt | sort-failures failed.txt | exit 1 · the error says there is no active change · no "sorted:" line · no file is changed |
| N4 | validation | no change 9999-none, and failed.txt | sort-failures failed.txt --change 9999-none | exit 1 · the error names 9999-none · no "sorted:" line · no file is changed |
| B1 | boundary | an empty failed.txt | sort-failures failed.txt | exactly "sorted: 0 regression, 0 expected, 0 outside the change" · exit 0 · no file is changed |
| B2 | boundary | failed.txt listing test_REQ_DUR_001_N1_and_REQ_DUR_001_S1, carrying N1 (unticked T2) then S1 (ticked T1) | sort-failures failed.txt | "regression: test_REQ_DUR_001_N1_and_REQ_DUR_001_S1 (REQ-DUR-001.S1, T1 done)" · exit 1 · no file is changed |
| B3 | boundary | a scenario REQ-DUR-001.S2 that no task plans, and failed.txt listing test_REQ_DUR_001_S2_x | sort-failures failed.txt | "expected: test_REQ_DUR_001_S2_x (REQ-DUR-001.S2, no task)" · exit 0 · no file is changed |
| B4 | boundary | the S1 change and failed.txt listing "Req-Dur-001.N1 rejects letters" | sort-failures failed.txt | "expected: Req-Dur-001.N1 rejects letters (REQ-DUR-001.N1, T2 not done)" (the hyphen form, in any case) · exit 0 · no file is changed |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-006 Tests that passed before the run count as regressions
Where `sdd.py sort-failures <file>` is run with `--passed-before <list>`, a file of the test names that passed before the run, one per line, read like the failing file (blank lines skipped, surrounding spaces removed), sdd.py shall first make REQ-EVD-005's own refusals (no active change, an unknown `--change`, an unreadable failing file) and read the list only after them, and when the list can't be read, print only an error naming it and exit 1. For each failing name that equals a name on the list, it shall print, in place of the line REQ-EVD-005 gives it, `regression: <name> (<text>, passed before the run)`, where `<text>` is what REQ-EVD-005 puts in that line's parentheses, or `regression: <name> (passed before the run)` for a name REQ-EVD-005 sorts outside, and count the name once, as a regression, in the unchanged `sorted:` line and exit code of REQ-EVD-005. It shall sort every other name by REQ-EVD-005. When the list names no test, it shall print `warning: <list> names no test that passed before the run` as the line just before the `sorted:` line, with the exit code unchanged. It shall change no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the REQ-EVD-005 S1 change (T1 ticked planning REQ-DUR-001.S1, T2 unticked planning REQ-DUR-001.N1), failed.txt listing test_legacy_total, test_other_total and test_REQ_DUR_001_N1_rejects, and passed.txt listing test_legacy_total | sort-failures failed.txt --passed-before passed.txt | "regression: test_legacy_total (passed before the run)" · "outside: test_other_total" · "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)" · "sorted: 1 regression, 1 expected, 1 outside the change" · exit 1 · no file is changed |
| S2 | happy | the S1 change, and failed.txt and passed.txt both listing test_REQ_DUR_001_S1_parses | sort-failures failed.txt --passed-before passed.txt | exactly "regression: test_REQ_DUR_001_S1_parses (REQ-DUR-001.S1, T1 done, passed before the run)" and "sorted: 1 regression, 0 expected, 0 outside the change" · exit 1 · no file is changed |
| N1 | state | the S1 change, and failed.txt and passed.txt both listing test_REQ_DUR_001_N1_rejects, the scenario of unticked T2 | sort-failures failed.txt --passed-before passed.txt | exactly "regression: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done, passed before the run)" and "sorted: 1 regression, 0 expected, 0 outside the change" · exit 1 · no file is changed |
| N2 | dependency | the S1 change, failed.txt listing test_legacy_total, and no file missing.txt | sort-failures failed.txt --passed-before missing.txt | exit 1 · the error names missing.txt · nothing else is printed (no "outside:" or "sorted:" line) · no file is created |
| N5 | dependency | the S1 change, and no file failed.txt or passed.txt | sort-failures failed.txt --passed-before passed.txt | exit 1 · the error names failed.txt, not passed.txt (REQ-EVD-005's refusal comes first) · no "sorted:" line · no file is created |
| N3 | validation | the S1 change, failed.txt listing test_legacy_total, and passed.txt holding only "  test_legacy_total  " and a blank line | sort-failures failed.txt --passed-before passed.txt | exactly "regression: test_legacy_total (passed before the run)" and "sorted: 1 regression, 0 expected, 0 outside the change" · exit 1 · no file is changed |
| N4 | validation | the S1 change and failed.txt listing test_legacy_total | sort-failures failed.txt --passed-before, without a value | exit 2 · the error is argparse's "argument --passed-before: expected one argument" · no "sorted:" line · no file is changed |
| B1 | boundary | the S1 change, failed.txt listing test_legacy_total and test_REQ_DUR_001_N1_rejects, and passed.txt holding only a blank line (it names no test) | sort-failures failed.txt --passed-before passed.txt | exactly "outside: test_legacy_total" · "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)" · "warning: passed.txt names no test that passed before the run" · "sorted: 0 regression, 1 expected, 1 outside the change", in that order · exit 0, as without the list · no file is changed |
| B2 | boundary | the S1 change, failed.txt listing test_legacy_total, and passed.txt listing test_REQ_DUR_001_S1_parses and test_other_total, which don't fail | sort-failures failed.txt --passed-before passed.txt | exactly "outside: test_legacy_total" and "sorted: 0 regression, 0 expected, 1 outside the change" · exit 0 · no line names a test that didn't fail · no file is changed |
| B3 | boundary | the S1 change, failed.txt listing test_legacy_total, and passed.txt listing "Test_Legacy_Total" and "test_legacy" | sort-failures failed.txt --passed-before passed.txt | "outside: test_legacy_total" (a name is on the list only when it is equal, case included) · "sorted: 0 regression, 0 expected, 1 outside the change" · exit 0 · no file is changed |
| B4 | boundary | the S1 change with a scenario REQ-DUR-001.S2 that no task plans, and failed.txt and passed.txt both listing test_REQ_DUR_001_S2_x | sort-failures failed.txt --passed-before passed.txt | exactly "regression: test_REQ_DUR_001_S2_x (REQ-DUR-001.S2, no task, passed before the run)" and "sorted: 1 regression, 0 expected, 0 outside the change" · exit 1 · no file is changed |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-007 Run a test step and report its failures
When the operator runs `sdd.py test <step>` for the active change, or the one `--change` names, at planned, implementing or verifying, where the step is `T<n>` (the task's own test), `component <PREFIX>` (the capability's tests) or `full` (the full suite), sdd.py shall run the step's command and print a short report. The command comes from the first list line (`-` or `*`) of the design (design.md of a standard change, the Design notes of a mini one) that carries the key, taken without surrounding backticks, a mention elsewhere in the change not counting: `Test one:` with each `{test}`, `{file}` and `{name}` filled from the task's test line as replay fills them (REQ-EVD-001), `Test component:` with every `{prefix}` replaced by PREFIX (REQ-EVD-004), or `Test command:`. sdd.py runs the command's words, split as a shell splits them, with no shell, from the folder that holds specs/, and waits for it to end. Before the run it deletes the file the design's `Test report:` list line names (read like `Test one:`), so a report left by an earlier run is never read; once the command has ended it writes the command's full output to `specs/.sdd/runs/last-run.log`, replacing the previous one, and rewrites `specs/.sdd/runs/.gitignore` to hold only `*` unless it already does, so git ignores the folder, including a folder that an earlier version filled. A time is wall-clock seconds with one decimal. sdd.py shall print: `test <step>: <command>`; then `result: <p> passed, <f> failed, <e> errors, <k> skipped (<n> tests) in <s>s`; then, for each test that failed or errored, `failed: <name>` or `error: <name>`, followed by at most 5 lines, each indented by two spaces, taken from its failure or error element's `message` attribute and then its text, or `  (no message)` when both are empty; then `warning: the command exited <code> but the report shows no failure` when the command exits other than 0 and no test failed or errored; and last `log: specs/.sdd/runs/last-run.log`. Each test's outcome is read from the JUnit XML report at the `Test report:` path; a test's name is its `classname`, a dot and its `name`, or its `name` alone when it has no `classname`. When the design has no `Test report:` line, or an empty one, or the run leaves no report there that can be read as JUnit XML, sdd.py shall print, in place of the result, failure and exit-code warning lines, `result: exit <code>, no test report: each test's outcome is unknown`, then the last 20 lines of the output, each indented by two spaces, and then the log line. When the command can't be started, sdd.py shall print an error that names it and exit 1, writing no log and no `.gitignore`; the report file is already deleted. When the log or `.gitignore` can't be written after the command ran, sdd.py shall still print the report, without the log line, then an error that names the file and says it can't be written, and exit 1. sdd.py exits 1 when a test failed or errored, when the exit-code warning is printed, or, with no test report, when the command exits other than 0; otherwise 0.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a change 0001-x at implementing whose design has "- Test command: `python3 fake.py all`" and "- Test report: `out/junit.xml`", where fake.py writes out/junit.xml with t.test_a passed, t.test_REQ_DUR_001_N1_x failed with message "AssertionError: 1 != 2", and t.test_b skipped, and exits 1; no specs/.sdd/runs/ | test full | the lines "test full: python3 fake.py all", "result: 1 passed, 1 failed, 0 errors, 1 skipped (3 tests) in <s>s", "failed: t.test_REQ_DUR_001_N1_x", "  AssertionError: 1 != 2", "log: specs/.sdd/runs/last-run.log" · no exit-code warning · exit 1 · last-run.log holds fake.py's whole output · specs/.sdd/runs/.gitignore holds "*" · git status lists no file under specs/.sdd/runs/ · sdd.py changes no file outside specs/.sdd/runs/ except deleting out/junit.xml before the run |
| S2 | happy | the S1 change with "- Test component: `python3 fake.py -k REQ_{prefix}_`" | test component DUR | the first line is "test component DUR: python3 fake.py -k REQ_DUR_" · the S1 result and failure lines · exit 1 |
| S3 | happy | the S1 change with "- Test one: `python3 fake.py {name}`" and T1's test line "t.py::test_REQ_DUR_001_N1_x" | test T1 | the first line is "test T1: python3 fake.py test_REQ_DUR_001_N1_x" · tasks.md is unchanged · exit 1 |
| N1 | dependency | the S1 change with no "Test report:" line, and fake.py printing 30 lines and exiting 3 | test full | "result: exit 3, no test report: each test's outcome is unknown" · the last 20 output lines, indented · the "log:" line · no "failed:" line · exit 1 |
| N7 | dependency | the S1 change with an empty "- Test report:" line, and fake.py exiting 0 | test full | "result: exit 0, no test report: each test's outcome is unknown" · exit 0 |
| N2 | dependency | the S1 change, a stale out/junit.xml from an earlier run, and fake.py now writing no report and exiting 0 | test full | "result: exit 0, no test report: each test's outcome is unknown" (the stale file is not read) · exit 0 · out/junit.xml does not exist after the run |
| N3 | dependency | the S1 change with fake.py writing "<testsuite" (malformed XML) to out/junit.xml and exiting 1 | test full | "result: exit 1, no test report: each test's outcome is unknown" · exit 1 |
| N4 | dependency | the S1 change with "- Test command: `no-such-runner all`" and a last-run.log from an earlier run | test full | exit 1 · the error names no-such-runner and says it can't be started · no "result:" line · last-run.log is unchanged · no .gitignore is created · out/junit.xml is gone, since it is deleted before the run |
| N6 | dependency | the S1 change with fake.py writing a report where every test passed, then exiting 2 | test full | "result: 3 passed, 0 failed, 0 errors, 0 skipped (3 tests) in <s>s" · "warning: the command exited 2 but the report shows no failure" · exit 1 |
| B1 | boundary | the S1 change, the failure's message attribute "AssertionError: 1 != 2" and its text 7 more lines | test full | exactly 5 indented lines follow "failed: t.test_REQ_DUR_001_N1_x", the first "  AssertionError: 1 != 2" · exit 1 |
| B2 | boundary | the S1 change, fake.py writing a testcase name="test_c" with no classname, errored with message "ImportError: x" | test full | "error: test_c" · "  ImportError: x" · exit 1 |
| B3 | boundary | the S1 change, fake.py writing a report with no testcase and exiting 0 | test full | "result: 0 passed, 0 failed, 0 errors, 0 skipped (0 tests) in <s>s" · exit 0 |
| B4 | boundary | the S1 change at verifying, fake.py writing a report where every test passed and exiting 0 | test full | the result line with no failure · exit 0 · the status stays verifying |
| B7 | boundary | the S1 change, the failure element with no message attribute and no text | test full | "failed: t.test_REQ_DUR_001_N1_x" then "  (no message)" · exit 1 |
| B5 | boundary | the S1 change, a specs/.sdd/runs/.gitignore holding "run-of-*" and a last-run.log that git tracks, both left by 1.0.0 | test full | specs/.sdd/runs/.gitignore holds only "*" · the lines of S1 · exit 1 · no other file outside specs/.sdd/runs/ is changed except the deleted out/junit.xml |
| N8 | dependency | the S1 change where specs/.sdd/runs is a file, not a folder | test full | the "test full:", "result:" and "failed:" lines of S1, and no "log:" line · then an error that names specs/.sdd/runs and says the log can't be written · exit 1 · specs/.sdd/runs is still the same file |

- N/A validation: covered by REQ-EVD-011, which refuses a bad step and a bad design line
- N/A state: covered by REQ-EVD-011, which refuses the other statuses and a missing change
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-EVD-011 The test runner refuses what it cannot run
If `sdd.py test` is run in a repository without specs/, or with no active change and no `--change`, or a `--change` that names no change, or for a change at a status other than planned, implementing or verifying, or is given a step other than `T<n>`, `component <PREFIX>` or `full`, a task that isn't in the plan, a prefix the change doesn't declare, or the step's design line (`Test one:` for a task, `Test component:` for a component, `Test command:` for full) is missing, empty or has a quote that doesn't close, or the `Test report:` path is absolute, leads outside the project folder (its folders' symlinks followed), or names a file git tracks or a folder, or a task step's task has no test line (empty, or one of "-", "…", "...", "todo", "tbd", "n/a" in any case, or a line that starts with "<", which sdd.py reads as no test line), or a test line with no `::` while `Test one:` uses `{file}` or `{name}`, then sdd.py shall print an error that names the first problem in that order and exit 1, running no command and changing no file. The step `baseline` is refused by the step rule, since it is none of the three forms. The options `--red`, `--green` and `--rerun`, valid in 1.0.0, are not options of `test`: the argument parser refuses them with its own usage error and exit 2, running no command and changing no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | state | a repository without specs/ | test full | exit 1 · the error says SDD is not initialized · nothing is run · no file is created |
| N2 | state | no active change | test full | exit 1 · the error says there is no active change · nothing is run · no file is changed |
| N3 | validation | no change 9999-none | test full --change 9999-none | exit 1 · the error names 9999-none · nothing is run · no file is changed |
| N4 | state | the REQ-EVD-007.S1 change at draft | test full | exit 1 · the error names draft and lists planned, implementing and verifying · nothing is run · no file is changed |
| N5 | validation | the REQ-EVD-007.S1 change | test everything | exit 1 · the error names "everything" and lists T<n>, component <PREFIX> and full · nothing is run · no file is changed |
| N6 | validation | the REQ-EVD-007.S1 change, which has no T9 | test T9 | exit 1 · the error names T9 · nothing is run · no file is changed |
| N7 | validation | the REQ-EVD-007.S2 change, which declares DUR only | test component CLI | exit 1 · the error names CLI and the declared prefix DUR · nothing is run · no file is changed |
| N10 | validation | the REQ-EVD-007.S1 change with no "Test component:" line | test component DUR | exit 1 · the error names "Test component:" · nothing is run · no file is changed |
| N11 | validation | the REQ-EVD-007.S1 change with "- Test command: `python3 'fake.py`" | test full | exit 1 · the error names "Test command:" and says a quote is not closed · nothing is run · no file is changed |
| N12 | validation | the REQ-EVD-007.S3 change with T1's test line empty | test T1 | exit 1 · the error says T1 has no test line · nothing is run · no file is changed |
| N13 | validation | the REQ-EVD-007.S1 change at draft, given step "everything" | test everything | exit 1 · the error names the status draft, not the step (the status comes first) · nothing is run · no file is changed |
| N14 | validation | the REQ-EVD-007.S1 change with "- Test report: `../junit.xml`", and a file ../junit.xml | test full | exit 1 · the error names "Test report:" and says the path leads outside the project · ../junit.xml still exists · nothing is run · no file is changed |
| N15 | validation | the REQ-EVD-007.S1 change with "- Test report: `/tmp/junit.xml`" | test full | exit 1 · the error names "Test report:" and says the path is absolute · nothing is run · no file is changed |
| N19 | validation | the REQ-EVD-007.S1 change with "- Test report: `t.py`", a file git tracks | test full | exit 1 · the error names "Test report:" and says git tracks t.py · t.py still exists · nothing is run · no file is changed |
| N20 | validation | the REQ-EVD-007.S1 change with "- Test report: `out`", a folder | test full | exit 1 · the error says "Test report:" names a folder · nothing is run · no file is changed |
| N21 | validation | the REQ-EVD-007.S1 change with "- Test report: `link/junit.xml`", link a symlink to a folder outside the project holding junit.xml | test full | exit 1 · the error says the path leads outside the project · that junit.xml still exists · nothing is run · no file is changed |
| N16 | validation | the REQ-EVD-007.S3 change with "- Test one: `python3 fake.py {file} {name}`" and T1's test line "t.py" | test T1 | exit 1 · the error says T1's test line has no "::" · nothing is run · no file is changed |
| N17 | validation | the REQ-EVD-007.S3 change with T1's test line "tbd" | test T1 | exit 1 · the error says T1 has no test line · nothing is run · no file is changed |
| N22 | validation | the REQ-EVD-007.S1 change | test baseline | exit 1 · the error names "baseline" and lists T<n>, component <PREFIX> and full · nothing is run · no file is changed |
| N23 | validation | the REQ-EVD-007.S1 change | test full --rerun (and likewise --red, --green) | exit 2 · the parser's "unrecognized arguments" error naming the option · nothing is run · no file is changed |
