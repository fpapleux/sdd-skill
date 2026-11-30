<!-- Planner: one task per scenario (group triangulating happy/boundary
examples of one rule), each negative right after its happy path.

- [ ] T1 REQ-CHK-001.S1 Guest pays for a cart
  - tier: mid
  - test:
  - red:
  - green:

When the constitution asks for a mutation check, add a "## Mutations"
section after the tasks (format: method/format.md):
- M1 REQ-CHK-001.N1 src/cart.py
  - find: `if not items:`
  - replace: `if False:`
-->

## Tasks

- [x] T1 REQ-EVD-007.S1 REQ-EVD-007.S2 REQ-EVD-007.S3 REQ-EVD-007.B3 REQ-EVD-007.B4 Test runs a step, writes the log and reports its failures; no sorting, no run record, exit 1 on a failure
  - tier: strong
  - also: tests/junit_run.py and `build/` in .gitignore stay as in 1.0.0
  - test: tests/test_sdd.py::TestStepTests
  - red: AssertionError: Lists differ: ['fai[55 chars]2', 'expected: t.test_REQ_DUR_001_N1_x (REQ-DU[206 chars]log'] != ['fai[55 chars]2', 'log: specs/.sdd/runs/last-run.log'] (5 tests, failures=4: the sort and no-baseline lines are printed)
  - green: Ran 5 tests in 1.6s OK

- [x] T2 REQ-EVD-007.B1 REQ-EVD-007.B2 REQ-EVD-007.B7 Test report: message lines and test names, exit 1 on a failure
  - tier: mid
  - test: tests/test_sdd.py::TestReportTests
  - red: pre-existing (after T1) — T1 stopped the sort lines and the run record, so these message-line, test-name and exit 1 checks pass; on the 1.0.0 runner all 3 fail (AssertionError: 'expected: t.test_REQ_DUR_001_N1_x (REQ-DUR-001.N1, T1 not done)' != 'log: specs/.sdd/runs/last-run.log'; exit 0 != 1)
  - green: Ran 3 tests in 0.9s OK

- [x] T3 REQ-EVD-007.N1 REQ-EVD-007.N3 Test with no readable report: exit code and output tail
  - tier: mid
  - test: tests/test_sdd.py::NoReportTests
  - red: pre-existing — 1.0.0 already printed the no-report result, output tail and exit code for a missing and a malformed report; the rewrite only drops the run-record check
  - green: Ran 4 tests in 1.3s OK

- [x] T4 REQ-EVD-007.N2 REQ-EVD-007.N7 Test with an empty report line or a stale report: exit code and output tail
  - tier: mid
  - test: tests/test_sdd.py::NoReportTests
  - red: pre-existing — 1.0.0 already printed the no-report result for an empty report line and deleted a stale report before the run; the rewrite only drops the run-record check
  - green: Ran 4 tests in 1.3s OK

- [x] T5 REQ-EVD-007.N6 Test warns when the exit code and the report disagree
  - tier: light
  - test: tests/test_sdd.py::ExitWarningTests
  - red: pre-existing (after T1) — 1.0.0 printed the exit-code warning but sorted the report and exited 0 (replay confirms the test fails at 1.0.0); T1 removed the sort lines and made the warning exit 1
  - green: Ran 1 test in 0.5s OK

- [x] T6 REQ-EVD-007.N4 Test refuses a command that cannot start, writes no log and no .gitignore
  - tier: light
  - test: tests/test_sdd.py::CannotStartTests
  - red: pre-existing — 1.0.0 already raised "cannot start" before any log was written and deleted the report first; the rewrite only adds the no-log, no-.gitignore and report-gone checks
  - green: Ran 1 test in 0.3s OK

- [x] T7 REQ-EVD-007.B5 Test rewrites a .gitignore left by 1.0.0 to hold only *
  - tier: light
  - test: tests/test_sdd.py::TestStepTests
  - red: pre-existing (after T1) — T1's write_log rewrites a .gitignore that is not "*" to hold only "*"; 1.0.0 kept an existing run-of-* file
  - green: Ran 6 tests in 2.2s OK

- [x] T8 REQ-EVD-007.N8 Test prints the report, then an error, when the log cannot be written
  - tier: mid
  - test: tests/test_sdd.py::LogWriteTests
  - red: AssertionError: sdd.py raised FileExistsError(17, 'File exists') instead of reporting the write failure (1 test, failures=1: the OSError from the log write was not caught)
  - green: Ran 1 test in 0.4s OK

- [x] T9 REQ-EVD-011.N1 REQ-EVD-011.N2 REQ-EVD-011.N3 REQ-EVD-011.N4 REQ-EVD-011.N5 REQ-EVD-011.N13 REQ-EVD-011.N22 Test refuses no specs/, no change, a bad status or step (including baseline), in order
  - tier: mid
  - test: tests/test_sdd.py::StepRefusalTests
  - red: AssertionError: Lists differ: ['all'] != [] (7 tests, failures=1: N22 "test baseline" ran the command instead of being refused by the step rule; the other 6 passed at once, as 1.0.0 already refuses these)
  - green: Ran 7 tests in 2.1s OK

- [x] T10 REQ-EVD-011.N23 Test refuses the removed options --red, --green and --rerun at the parser
  - tier: light
  - test: tests/test_sdd.py::RemovedFormsTests
  - red: AssertionError: 1 != 2 (1 test, failures=4: each of --rerun, --red, --green exited 1 and ran or was refused by the old code, not by the parser with exit 2)
  - green: Ran 1 test in 0.3s OK

- [x] T11 REQ-EVD-011.N6 REQ-EVD-011.N7 Test refuses an unknown task or prefix
  - tier: light
  - test: tests/test_sdd.py::StepKindRefusalTests
  - red: pre-existing — 1.0.0 already refused a task that is not in the plan and an undeclared prefix, naming the task or the declared prefixes; the rewrite only drops the --red and --green checks
  - green: Ran 2 tests in 0.8s OK

- [x] T12 REQ-EVD-011.N10 REQ-EVD-011.N11 REQ-EVD-011.N12 REQ-EVD-011.N16 REQ-EVD-011.N17 Test refuses a bad design line or test line
  - tier: light
  - test: tests/test_sdd.py::StepDesignRefusalTests
  - red: pre-existing — 1.0.0 already refused a missing or unclosed design line, an empty or placeholder test line and a test line with no "::"; the rewrite only drops the baseline check and the baseline.txt check
  - green: Ran 5 tests in 2.2s OK

- [x] T13 REQ-EVD-011.N14 REQ-EVD-011.N15 REQ-EVD-011.N19 REQ-EVD-011.N20 REQ-EVD-011.N21 Test refuses a Test report path that is unsafe
  - tier: mid
  - test: tests/test_sdd.py::ReportPathRefusalTests
  - red: pre-existing — 1.0.0 already refused a Test report path that is absolute, outside the project (symlinks followed), a folder or tracked by git, naming "Test report:" and the reason; the rewrite only moves the class onto the one-line refusal helper
  - green: Ran 6 tests in 2.1s OK

- [x] T14 REQ-EVD-007.S1 Remove what this change drops from 1.0.0: `run-plan`, the baseline, run reuse, the run records, the red and green writer, the passed-before step, and their tests (no new behavior)
  - tier: mid
  - also: skill/sdd/method: `phases/implement.md`, `phases/verify.md`, `roles/implementer.md`, `roles/verifier.md`, `format.md`, `overview.md` and `SKILL.md` lose the run-plan, baseline, --red, --green, --rerun and passed-before text, run each step with `SDD test T<n>`, `SDD test component <PREFIX>` and `SDD test full`, write red and green lines by hand, write failed names one per line for `sort-failures`, and say that an exit 1 means a test failed; the usage line for `run-plan` in the sdd.py docstring goes
  - test: tests/test_sdd.py::TestStepTests
  - red: pre-existing (after T13) — removal only: the tests of the kept scenarios (T1 to T13) pass before and after, so there is no failing run; they guard what is kept
  - green: Ran 599 tests in 49.6s OK (the whole suite; TestStepTests alone: Ran 6 tests OK)
