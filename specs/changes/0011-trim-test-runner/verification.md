<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-11-30 · Verifier: subagent (strong)
- Tests: `SDD test full` (pinned 1.0.0 tool, running `python3 -m tests.junit_run tests.test_sdd` on the code under verification) → result: 601 passed, 0 failed, 0 errors, 0 skipped (601 tests) in 65.0s
- Check: `SDD check --stage verify` → result: OK (warnings: the 10 pre-existing tasks, and no Verifier line yet); the development copy's check also → result: OK
- Replay: `SDD replay --base b34622f` → replay: 14 confirmed, 0 mismatch, 0 skipped (the development copy's replay gives the same line)
- Mutate: `SDD mutate` → mutate: 63 caught, 0 survived or invalid (M44 is an unused number, not a missing entry; every rule in the design's Mutations guidance has an entry)
- Coverage: not available (no coverage.py or pytest-cov installed). Error branches read by hand: the report file's delete failing with an error other than "not found" (FM24) and the `.gitignore` write failing after the log (FM20) have no test, both accepted in the design; `git` missing in the report-path check has no test.
- Red evidence: T1, T8, T9 and T10 show real assertion failures about the behavior. The `(after T1)` claims of T2, T5 and T7 were checked by running their tests against the 1.0.0 sdd.py: all fail there (sort lines printed, exit 0), as claimed; the rules they guard (exit 1, warning exit 1, `.gitignore` rewrite) are caught by M11, M21, M22, M24, M30-M32. The plain pre-existing T3, T4, T6, T11, T12, T13 pass at the base (replay). T14 (removal): the 77 deleted tests all name removed scenarios (REQ-EVD-008, 009, 010, REQ-ORC-009, 010, 011, and the dropped REQ-EVD-007.S4, B6, B8, N5 and REQ-EVD-011.N8, N9, N18); no kept scenario lost its test. sdd.py has no reference to run-plan, baseline, `--red`, `--green`, `--rerun`, run records or path hiding, and no unused new helper; `run-plan` now gets argparse's "invalid choice" (exit 2). The development copy's `sort-failures`, `replay`, `mutate` (via the suite) and `check` work.
- Known gaps: match the code (no timeout on `communicate()`, no size cap, duplicate names counted as listed, check and replay still reading `Test command:`/`Test one:` their old way).
- Failure modes FM1-FM30: each cited scenario exists and covers it; the N/A claims hold in the code (FM5 and FM14 are tested by S1's prose-mention test, N10 and B1/B2/B7 with exit 0; FM16 nesting by M7). FM24 is loose: a delete failure is an uncaught Python traceback (exit 1), not an `error:` line.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-EVD-007.S1 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S1_full_runs_the_suite_writes_the_log_and_reports_its_failures | pass | yes |
| REQ-EVD-007.S2 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S2_component_runs_the_component_command | pass | yes |
| REQ-EVD-007.S3 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S3_a_task_step_runs_the_task_test | pass | yes |
| REQ-EVD-007.N1 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N1_no_report_line_in_the_design | pass | yes |
| REQ-EVD-007.N7 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N7_an_empty_report_line_reads_as_absent | pass | yes |
| REQ-EVD-007.N2 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N2_a_stale_report_is_deleted_and_not_read | pass | yes |
| REQ-EVD-007.N3 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N3_a_malformed_report_is_no_report | pass | yes |
| REQ-EVD-007.N4 | tests/test_sdd.py::CannotStartTests::test_REQ_EVD_007_N4_a_command_that_cannot_start | pass | weak: the Given's last-run.log from an earlier run is not set up, so "last-run.log is unchanged" is only checked as "absent" → F1 |
| REQ-EVD-007.N6 | tests/test_sdd.py::ExitWarningTests::test_REQ_EVD_007_N6_the_command_fails_but_the_report_shows_no_failure | pass | yes |
| REQ-EVD-007.B1 | tests/test_sdd.py::TestReportTests::test_REQ_EVD_007_B1_a_failure_message_is_cut_at_five_lines | pass | yes |
| REQ-EVD-007.B2 | tests/test_sdd.py::TestReportTests::test_REQ_EVD_007_B2_a_test_with_no_classname_is_named_by_its_name | pass | yes |
| REQ-EVD-007.B3 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_B3_a_report_with_no_testcase | pass | yes |
| REQ-EVD-007.B4 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_B4_verifying_runs_and_keeps_the_status | pass | yes |
| REQ-EVD-007.B7 | tests/test_sdd.py::TestReportTests::test_REQ_EVD_007_B7_a_failure_with_no_message_and_no_text | pass | yes |
| REQ-EVD-007.B5 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_B5_a_gitignore_left_by_1_0_0_is_rewritten_to_star | pass | yes |
| REQ-EVD-007.N8 | tests/test_sdd.py::LogWriteTests::test_REQ_EVD_007_N8_the_log_cannot_be_written | pass | yes |
| REQ-EVD-011.N1 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N1_no_specs_folder | pass | yes |
| REQ-EVD-011.N2 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N2_no_active_change | pass | yes |
| REQ-EVD-011.N3 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N3_a_change_that_does_not_exist | pass | yes |
| REQ-EVD-011.N4 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N4_a_change_at_draft | pass | yes |
| REQ-EVD-011.N5 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N5_a_step_test_does_not_take | pass | yes |
| REQ-EVD-011.N6 | tests/test_sdd.py::StepKindRefusalTests::test_REQ_EVD_011_N6_a_task_that_is_not_in_the_plan | pass | yes |
| REQ-EVD-011.N7 | tests/test_sdd.py::StepKindRefusalTests::test_REQ_EVD_011_N7_a_prefix_the_change_does_not_declare | pass | yes |
| REQ-EVD-011.N10 | tests/test_sdd.py::StepDesignRefusalTests::test_REQ_EVD_011_N10_no_test_component_line | pass | yes |
| REQ-EVD-011.N11 | tests/test_sdd.py::StepDesignRefusalTests::test_REQ_EVD_011_N11_a_test_command_quote_that_is_not_closed | pass | yes |
| REQ-EVD-011.N12 | tests/test_sdd.py::StepDesignRefusalTests::test_REQ_EVD_011_N12_a_task_with_no_test_line | pass | yes |
| REQ-EVD-011.N13 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N13_the_status_comes_before_the_step | pass | yes |
| REQ-EVD-011.N14 | tests/test_sdd.py::ReportPathRefusalTests::test_REQ_EVD_011_N14_a_path_outside_the_project | pass | yes |
| REQ-EVD-011.N15 | tests/test_sdd.py::ReportPathRefusalTests::test_REQ_EVD_011_N15_an_absolute_path | pass | yes |
| REQ-EVD-011.N19 | tests/test_sdd.py::ReportPathRefusalTests::test_REQ_EVD_011_N19_a_file_git_tracks | pass | yes |
| REQ-EVD-011.N20 | tests/test_sdd.py::ReportPathRefusalTests::test_REQ_EVD_011_N20_a_folder | pass | yes |
| REQ-EVD-011.N21 | tests/test_sdd.py::ReportPathRefusalTests::test_REQ_EVD_011_N21_a_symlink_that_leads_outside_the_project | pass | yes |
| REQ-EVD-011.N16 | tests/test_sdd.py::StepDesignRefusalTests::test_REQ_EVD_011_N16_a_test_line_with_no_double_colon | pass | yes |
| REQ-EVD-011.N17 | tests/test_sdd.py::StepDesignRefusalTests::test_REQ_EVD_011_N17_a_placeholder_test_line | pass | yes |
| REQ-EVD-011.N22 | tests/test_sdd.py::StepRefusalTests::test_REQ_EVD_011_N22_baseline_is_refused_by_the_step_rule | pass | yes |
| REQ-EVD-011.N23 | tests/test_sdd.py::RemovedFormsTests::test_REQ_EVD_011_N23_the_removed_options_are_refused_by_the_parser | pass | yes |

Delivery text against the Scope: the method files (SKILL.md, overview.md, format.md, implement.md, verify.md, implementer.md, verifier.md) no longer describe run-plan, the baseline, reuse, run records or the red/green writer, and say that `test` exits 1 on a failed test; `sort-failures --passed-before` is still described, which is right (REQ-EVD-006 stays). RELEASE_NOTES 1.1.0 claims hold: 36 scenarios, 14 tasks, 601 tests, 63 mutations caught, exit 2 for the removed options, the upgrade steps; README's "about 3,200 lines with 17 commands and 601 tests" holds (3,241 lines, 17 commands).

Findings:
- F1 (weak test) REQ-EVD-007.N4: no last-run.log from an earlier run is written before the run, so a runner that deleted or emptied the old log before starting the command would pass → task T15.
- F2 (delivery text) README.md line 556, the v1 roadmap row, still lists "a scripted test runner and run plan" as v1 content with no mention that 1.1.0 removed the run plan.
- F3 (delivery text) docs/glossary.md, new in this change: EVD is "the test runner and its records" (run records are removed); Replay is "to confirm they failed then" (replay runs each task's test at the base and now, and a plain pre-existing task must pass at the base); the intro says "Alphabetical within each section", which "Changes so far" (0011 before 0009) and Capabilities' order do not all follow.
- F4 (design drift, no behavior impact) design.md Components: `write_atomic` is said to be used for tasks.md and spec.md, but now writes only the log and `.gitignore`; the helper names (`step_commands`, `task_command`, `report_path`) differ from the code (`step_command`, `task_argv`, `refuse_report_path`); FM24 says sdd.py "reports the OS error", while it is an uncaught traceback.

Verdict: GAPS — 4 findings (F1 → T15 added; F2 and F3 are text fixes in delivery files; F4 is design text for the operator to correct or accept)
