<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

### REQ-EVD-007 [MODIFIED] Run a test step and report its failures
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

### REQ-EVD-011 [MODIFIED] The test runner refuses what it cannot run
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

### REQ-EVD-008 [REMOVED] Record the tests that pass before the change, once
Reason: the operator dropped the baseline: the runner reports failed tests, and sorting stays with `sdd.py sort-failures` (REQ-EVD-005).

### REQ-EVD-009 [REMOVED] Reuse the last run on unchanged code
Reason: the operator dropped run reuse: each `sdd.py test` runs its step.

### REQ-EVD-010 [REMOVED] Write a task's red and green lines from its run
Reason: the operator dropped the red and green line writer: the agent writes the lines from the report.

### REQ-ORC-009 [REMOVED] Run-plan prints the steps of a run
Reason: the operator dropped `run-plan`: the agent decides which step to run, and the runner runs it.

### REQ-ORC-010 [REMOVED] Run-plan places a component checkpoint after each group
Reason: `run-plan` is removed (see REQ-ORC-009).

### REQ-ORC-011 [REMOVED] Run-plan refuses what it cannot plan
Reason: `run-plan` is removed (see REQ-ORC-009).

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- `sdd.py test` runs one step; it prints no plan of steps, records no baseline, reuses no earlier run and writes no red or green line (the operator's decision of 2026-11-30). The agent decides when to run each step, sorts failures with `sort-failures` (REQ-EVD-005) and writes red and green lines by hand.
- A test run that never ends is not stopped: sdd.py waits for the command to end.
- A runner that can't write JUnit XML gets the exit code and the last 20 lines only: no per-test outcome. A project's own adapter that writes the report (as this repository's unittest one, in the design) is the way round it.
- Two `sdd.py test` runs at the same moment can overwrite each other's report and log (concurrency is not required at production).
- Duplicate test names in one report are counted as the report lists them, and a name that both passed and failed counts as failed.
- A runner's output is kept whole in last-run.log, with no size cap; git ignores it.
- A test line holding `{name}` or `{file}`, or several `::`, is filled as replay fills it (REQ-EVD-001), for the defect change on the loose readers.
- check at the plan stage and `advance designed` read `Test command:` as its first mention anywhere in the change, and replay and mutate read `Test one:` as its first list line anywhere in the change, not from the design's list line that `test` reads, so a prose mention or a list line outside the design can stand in for the design's line and the command replay runs can differ from the one `test` runs; this defect is outside this change, and the operator decides on a separate defect change.
- That implement and verify run their test steps through `sdd.py test`, and read its report instead of the output, is method work under project rule 1, verified by review and a dogfood run.
- No platform is named: Windows paths in commands and a missing `python3` are not handled.
- The known gaps that 0008-run-plan left for the run plan, the baseline, run reuse and the red and green writer describe behavior this change removes. They stay in the living spec until a change can retire gaps (0009), and some then contradict it: "a large last-run.log is committed", "the project folder's absolute path is written as `.`", the run-of files, and the orchestration gaps about the run plan. Gaps this change repeats (a run that never ends, duplicate names, no platform) will be carried twice.
