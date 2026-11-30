<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **Cut back, don't rebuild.** 1.0.0 already has `sdd.py test`, with a run plan, a baseline, reuse of earlier runs, run records and a red and green writer around it. This change removes everything but the runner: `cmd_run_plan` and its plan code, the baseline reader and writer, the reuse digest and run store, the red and green writer with its refusals, the path-hiding of the project folder in output, and the `--red`, `--green` and `--rerun` options. What is left has one reader of the design and one runner. A reference implementation of the result exists on the branch `backup/trim-0008`; the tasks re-create it test first, not by copying.
- **One command, three steps.** `sdd.py test <step>` runs `T<n>`, `component <PREFIX>` or `full` with the design's commands (`design_line`, `task_argv`, `component_command`) and prints a short report.
- **Refuse first, then act.** The refusals of REQ-EVD-011 run in the spec's order before anything is deleted or run; a refusal is an `SddError` (`error: …`, exit 1 via `main()`). `baseline` is not a step, so the step rule refuses it; the removed options are no longer in the argument parser, which refuses them itself with exit 2.
- **Outcomes from JUnit XML, read with `xml.etree.ElementTree`** (stdlib, rule 2); with no readable report, the exit code and the last 20 lines. Rejected: parsing each runner's text output, which differs per framework and version.
- **The log is the only file written** (`specs/.sdd/runs/last-run.log`, with a `.gitignore` holding only `*`), through `write_atomic`. The `.gitignore` is rewritten whenever it holds anything else, so a folder that 1.0.0 filled (a `run-of-*` ignore line) ends up with git ignoring every untracked file in it; a log that git already tracks stays tracked until the operator untracks it, as the release notes say. Rejected: keeping run history or records in git (dropped by the operator).
- **A write failure after the run is reported, not hidden.** The report is printed first, then an error naming the file that couldn't be written, exit 1.
- **Method half** (project rule 1): implement and verify run each test step through `SDD test` and read its report; the passed-before list is no longer built. Listed under Method changes.

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: test
- interface: Test report
- interface: tests.junit_run
- **`design_line(design, key) -> str`** (REQ-EVD-007): the first line matching `^\s*[-*]\s*<key>\s*:[ \t]*(.*)$` (multiline) of `design_text(path)`, stripped of spaces and backticks; `""` when absent. `test_command()` and `test_one()` stay as they are for check, `advance designed`, replay and mutate (Known gap).
- **`step_command(design, tasks, step)`** (REQ-EVD-011): the step's own command from `design_line`: `Test one`, `Test component` or `Test command`. `cmd_test` reads the `Test report:` line the same way, and `refuse_step_lines` checks it. **`refuse_step_lines(project, tasks, design, step)`** runs the checks "missing or empty" and "quote not closed" (`shlex.split` raising `ValueError`) per key, only for the keys the step needs, in the spec's order, then the report path and the task's test line.
- **`task_argv(one, task)`** (REQ-EVD-007, REQ-EVD-011): `("none", None)` when the test line is empty, one of the placeholders of `PLACEHOLDERS`, or starts with `<`; `("no-colons", None)` when `expand()` returns `None`; else `("ok", argv)`, printed as `shlex.join(argv)`.
- **`component_command(template, prefix) -> str`**: `template.replace("{prefix}", prefix)`; run as `shlex.split` of that text. The full suite runs `shlex.split(full)`.
- **`read_junit(path) -> list | None`** (REQ-EVD-007): `None` when the file is missing, `ET.ParseError` or `OSError` is raised, or the root is not `testsuites`/`testsuite`. Else one entry per `testcase` found at any depth (`root.iter`, document order; duplicates kept, Known gap): `name` = `classname + "." + name`, or `name` when `classname` is absent or empty; the outcome from its first `failure`, `error` or `skipped` child, with its `message` attribute and text.
- **`refuse_report_path(project, rel)`** (REQ-EVD-011.N14, N15, N19-N21), checked before anything runs, first problem wins: absolute → "absolute"; `(root / rel).resolve()` not inside `root.resolve()` → "leads outside the project"; `git ls-files -z -- <rel>` non-empty → "git tracks <rel>" (skipped outside git); `is_dir()` → "names a folder".
- **`run_step(project, ...)`** (REQ-EVD-007): deletes the report file, `Popen(argv, cwd=project.root, stdout=PIPE, stderr=STDOUT)` (an `OSError` → `SddError('cannot start "<argv[0]>": <reason>')`, nothing written); `communicate()`; wall clock by `time.monotonic()`; output decoded UTF-8 with `errors="replace"`; the return code kept as is, a negative one (a signal) printed as is. Once the command has ended it writes the log and, unless it already holds only `*`, the `.gitignore`; an `OSError` on either is kept as `write_error` (the file's path and the reason) and the run record is still returned.
- **`report_lines(...) -> (lines, exit)`** (REQ-EVD-007): the report of REQ-EVD-007 built from the run only, with no log line when `write_error` is set; exit 1 when a test failed or errored, when the exit-code warning is printed, when the command exits other than 0 with no report, or when `write_error` is set. `cmd_test` prints the lines, then `error: cannot write <path>: <reason>` on stderr.
- **`write_atomic(path, text)`**: a temporary file in the same folder (`encoding="utf-8"`, `newline=""`), then `os.replace`; used for the log and `.gitignore`.
- **`cmd_test`** and **`build_parser`**: `test <step…> [--change]` (`step` `nargs="*"`, joined by a space, so a bad step, including `baseline`, reaches the ordered checks and exits 1, not argparse's 2). No `--red`, `--green` or `--rerun`, so the parser refuses them.
- **`tests/junit_run.py`** (this repository's adapter, already in 1.0.0; unchanged).

## Test strategy
- Integration through `sdd.main()` with the `Repo` helper, as the existing classes do; no unit test of private helpers. The test classes of 1.0.0 for the removed behavior (run plan, baseline, reuse, evidence writer, records) are deleted with it; the classes for the runner are rewritten to the new scenarios: `TestStepTests`, `TestReportTests`, `NoReportTests`, `ExitWarningTests`, `CannotStartTests`, `LogWriteTests`, `StepRefusalTests`, `StepKindRefusalTests`, `StepDesignRefusalTests`, `ReportPathRefusalTests`, `RemovedFormsTests`.
- Fixture `RunnerBase(Base)`: a change 0001-x with the S1 design lines (varied per row), a temp git repository where a row needs git, the status set with `sdd.set_front_matter`.
- Test double, the fake runner: `fake.py`, written into the project per test from a JSON plan (the report XML or none, the lines to print, the exit code). Run as `sys.executable`, quoted with `shlex.quote` in the design line. For N8 the runs folder is made a file before the run.
- Time: `<s>` is matched by regex. "No file is changed" compares `snapshot()`.
- Mutation check (rule 4): one `## Mutations` entry per rule, added by the Implementer once its task is green; the Verifier runs the pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Mutations guidance
One entry per rule: the status set and its order before the step; the step regex; the first-list-line reader; the empty and unclosed-quote refusals; the placeholder test line; `shlex.join`; the report deleted before the run; the 5-line cap; the no-report fallback and its 20 lines; the exit-code warning; the exit codes; the report path refusals; the `.gitignore` rewrite; the write-failure error and exit; the removed options refused by the parser.

## Method changes (design work, project rule 1)
Edits in `skill/sdd/` of the development checkout, never in the installed skill; the Planner attaches them as `also:` lines:
- implement and verify (`phases/implement.md`, `phases/verify.md`, `roles/implementer.md`, `roles/verifier.md`): `SDD test T<n>` at each task's red and green runs, `SDD test component <PREFIX>` and `SDD test full` at the checkpoints; the agent reads the report and writes red and green lines by hand; no `--red`, `--green`, `--rerun`, baseline or `run-plan`; no passed-before list: failures are sorted by name with `sort-failures`; an exit 1 means a test failed, so at a checkpoint the agent reads which one.
- `method/format.md`: the `Test report:` line (a git-ignored path) and `specs/.sdd/runs/last-run.log`; the 1.0.0 paragraphs on run files, baseline.txt and the red/green lines go. `method/overview.md` and `SKILL.md`: the `run-plan` and `test` rows and the implement row.
- At delivery: README (commands, status, the roadmap row), `docs/glossary.md` (new), RELEASE_NOTES with the upgrade note, and the version (rule 9). Backward compatibility (rule 5): a design with no `Test report:` gets the fallback; `sort-failures`, check, replay and mutate are unchanged; a project from 1.0.0 gets the `.gitignore` rewrite and the note.

## Failure modes
- FM1 no specs/, no active change, an unknown `--change` → REQ-EVD-011.N1, REQ-EVD-011.N2, REQ-EVD-011.N3
- FM2 a status where the command can't run → REQ-EVD-011.N4, REQ-EVD-011.N13
- FM3 a malformed step, `baseline`, or argparse rejecting a removed option with exit 2 → REQ-EVD-011.N5, REQ-EVD-011.N22, REQ-EVD-011.N23
- FM4 a task or prefix that isn't in the change → REQ-EVD-011.N6, REQ-EVD-011.N7
- FM5 a design line missing or with an unclosed quote → REQ-EVD-011.N10, REQ-EVD-011.N11; an empty line, or a mention in prose → N/A: accepted, no scenario of its own; the statement refuses an empty line and reads only list lines, and the implementation tests both
- FM6 a test line without `::`, empty or a placeholder → REQ-EVD-011.N12, REQ-EVD-011.N16, REQ-EVD-011.N17
- FM7 the `Test component:` command lacks `{prefix}` → REQ-EVD-004.N1, REQ-EVD-004.N2
- FM8 test writes a file it shouldn't or moves the status → REQ-EVD-007.S1, REQ-EVD-007.B4
- FM9 the report path deletes or reads a file it shouldn't: absolute, outside, through a symlink, tracked, a folder → REQ-EVD-011.N14, REQ-EVD-011.N15, REQ-EVD-011.N19, REQ-EVD-011.N20, REQ-EVD-011.N21
- FM10 the runner can't start → REQ-EVD-007.N4
- FM11 no or an empty report line, a stale report, malformed XML → REQ-EVD-007.N1, REQ-EVD-007.N7, REQ-EVD-007.N2, REQ-EVD-007.N3
- FM12 the runner fails after writing a clean report → REQ-EVD-007.N6
- FM13 a message too long or empty, a testcase without classname, none at all → REQ-EVD-007.B1, REQ-EVD-007.B7, REQ-EVD-007.B2, REQ-EVD-007.B3
- FM14 a failed test while the command exits 0 → N/A: accepted, no scenario of its own; the exit code follows the report (REQ-EVD-007 statement), and the implementation tests it
- FM15 a file half-written (the log, `.gitignore`) → N/A: `write_atomic` writes a temporary file in the same folder and swaps it in with `os.replace`
- FM16 a nested testcase missed, or a rerun child read as the outcome → N/A: accepted, no scenario of its own; `root.iter("testcase")` finds every depth, and only the first failure, error or skipped child decides
- FM17 a run killed by a signal shown as a clean exit → N/A: accepted, no scenario of its own; the negative return code is printed as is, so the no-report result and the exit-code warning show it and exit 1
- FM18 a run that never ends → N/A: an accepted Known gap; sdd.py waits for the command
- FM19 concurrent runs, duplicate names, output size, test-line filling, platforms → N/A: accepted Known gaps; the design adds no handling for them
- FM20 the log can't be written after the run → REQ-EVD-007.N8; the `.gitignore` can't be written after the log was → N/A: accepted, same handling as N8 in the code, no scenario of its own
- FM21 a runs folder left by 1.0.0 with an old `.gitignore` → REQ-EVD-007.B5
- FM22 an agent on the old method text passes `--rerun`, `--red` or `--green` → REQ-EVD-011.N23; or calls the removed `run-plan` → N/A: accepted; the parser's own "invalid choice" error, exit 2, with the usage line in the module docstring removed
- FM23 the report path is under specs/, or is an uncommitted file outside git, and is deleted before the run → N/A: accepted; the path comes from the operator-approved design, and only a tracked file, an absolute path, one outside the project and a folder are refused (REQ-EVD-011)
- FM24 the report file can't be deleted before the run (permissions) → N/A: accepted, not handled; an OSError stops sdd.py with a Python traceback (exit 1) and the old report may remain
- FM25 `test` with no step, a testcase with no `name`, or a report path with glob characters → N/A: accepted; the step rule refuses an empty step like any other, and the other two are not handled
- FM26 Ctrl-C during a run leaves the old last-run.log in place → N/A: accepted, an operator abort
- FM27 `sort-failures` fed the printed report reads its lines as names → N/A: accepted; the method tells the agent to write the failed names, one per line, as before 1.0.0
- FM29 the old run records and baseline files of 1.0.0 → N/A: accepted; sdd.py neither reads nor deletes them, and the release notes tell the operator to delete them
- FM30 a design edited after the plan-stage check so that `Test component:` lacks `{prefix}` → N/A: accepted; `test` doesn't re-run that check
- FM28 a log that 1.0.0 tracked shows as modified after each run, and a tracked last-run.json stays stale → N/A: accepted; the release notes tell the operator to untrack them

## Contracts
### test
- Input: `sdd.py test <T<n>|component <PREFIX>|full> [--change <id>]`.
- Output: the report of REQ-EVD-007; files written: the report path deleted before the run, `specs/.sdd/runs/last-run.log` and `specs/.sdd/runs/.gitignore` (holding only `*`). Exit 1 on a failed or errored test, the exit-code warning, a non-zero exit with no report, or a write failure; else 0.
- Errors before any run, first in order: not initialized; no active change; no change; status not planned, implementing or verifying; `"<step>" is not a step test takes: use T<n>, component <PREFIX> or full`; task not in the plan; prefix not declared (naming the declared ones); the design line missing, empty or with an unclosed quote; the report path unsafe; the task's test line empty, a placeholder, or without `::` where `{file}` or `{name}` needs one. All on stderr as `error: …`, exit 1, nothing run, no file changed. `--red`, `--green` and `--rerun` are refused by the argument parser: usage error, exit 2.
- Errors after the run: `error: cannot write <path>: <reason>` after the report, exit 1; a command that can't be started: `error: cannot start "<command>": <reason>`, exit 1, no log.
### Test report
- A design list line `- Test report: <path>`, read like `Test one:`; relative to the folder holding specs/, refused, before anything runs, when absolute, resolving outside it (symlinks followed), tracked by git or a folder; empty reads as absent (REQ-EVD-007.N7); deleted before each run.
### tests.junit_run
- Input: `python3 -m tests.junit_run <unittest names and options>` from the repository root.
- Output: the normal unittest output; `build/junit.xml` with `<testsuites><testsuite>` and one `<testcase classname="<module>.<class>" name="<method>">` per test, holding `<failure>`, `<error>` or `<skipped>` with a `message` (`<Exception>: <first line>`) and the traceback as text; an import error is an `<error>` testcase. Exit 0 when successful, else 1.
