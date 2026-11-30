<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Round 1 (2026-11-30): GAPS, 4 findings F1-F4 (weak N4 test, fixed by T15; README roadmap row; glossary wording; design text).
- Round 2 (2026-11-30): GAPS, 3 text-only findings G1-G3 (release-note task count, glossary order, design helper names); code, tests, replay and mutations clean. Fixed in commit 0cf65cc.

Round 3:

- Date: 2026-11-30 · Verifier: subagent (strong), round 3, fresh session
- Since round 2: `git diff ab65d55 HEAD --stat` touches only RELEASE_NOTES.md, docs/glossary.md, design.md and verification.md; skill/sdd/scripts/sdd.py and tests/test_sdd.py are unchanged. G1 fixed (RELEASE_NOTES.md says 15 tasks); G2 fixed (glossary lists 0011 last, so "in number order" holds); G3 fixed (Approach names `task_argv`; the checks are credited to `refuse_step_lines`).
- Tests: `SDD test full` (pinned 1.0.0 tool, running `python3 -m tests.junit_run tests.test_sdd` on the code under verification) → result: 601 passed, 0 failed, 0 errors, 0 skipped (601 tests) in 43.8s
- Check: `SDD check --stage verify` → result: OK (11 warnings: the pre-existing tasks T2-T7, T11-T15)
- Replay: `SDD replay --base b34622f` → replay: 15 confirmed, 0 mismatch, 0 skipped (T7 and T14 checked now only, as marked)
- Mutate: `SDD mutate` → mutate: 63 caught, 0 survived or invalid
- Coverage: not available (no coverage tool installed; nothing installed). Untested error branches read by hand, all accepted in the design: the report delete failing other than "not found" (FM24, a traceback), the `.gitignore` write failing after the log (FM20), `git` missing in the report-path check.
- Code read independently (`cmd_test`, `refuse_status`, `refuse_step_form`, `refuse_step_kind`, `refuse_step_lines`, `refuse_report_path`, `step_command`, `task_argv`, `run_step`, `write_log`, `write_atomic`, `read_junit`, `report_lines`, `build_parser`, `main`): the refusal order matches REQ-EVD-011; the report is deleted before the run; a start failure writes no log or `.gitignore`; the log and `.gitignore` are written only after the command ended; the exit codes match REQ-EVD-007. No `run-plan`, baseline, run records, `--red`, `--green` or `--rerun` remain in sdd.py or the method text.
- Red evidence: T1, T8, T9, T10 show real assertion failures about the behavior. The plain pre-existing T3, T4, T6, T11, T12, T13, T15 pass at the base (replay) and each guarded rule has a caught mutation; T2, T5, T7, T14 `(after T<n>)` pass now, as replay checked.
- Delivery text read against the code: RELEASE_NOTES.md 1.1.0 (36 scenarios counted in spec-delta.md: 16 + 20; 15 tasks; 601 tests; 63 mutations; the removed items; the upgrade steps name the files 1.0.0 wrote: `last-run.json`, `last-run.log`, `run-of-*`, `baseline.txt`, and the old `.gitignore` that `test` rewrites) holds. README (status 1.1.0, 17 commands, about 3,200 lines: 3,241, the `test` usage, the v1 and 0011 roadmap rows) holds. docs/glossary.md (`sdd.py test`, EVD, the `Replay` definition, which matches replay's three rules, the change list) holds. SKILL.md version 1.1.0.
- Known gaps: match the code.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-EVD-007.S1 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S1_full_runs_the_suite_writes_the_log_and_reports_its_failures | pass | yes |
| REQ-EVD-007.S2 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S2_component_runs_the_component_command | pass | yes |
| REQ-EVD-007.S3 | tests/test_sdd.py::TestStepTests::test_REQ_EVD_007_S3_a_task_step_runs_the_task_test | pass | yes |
| REQ-EVD-007.N1 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N1_no_report_line_in_the_design | pass | yes |
| REQ-EVD-007.N7 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N7_an_empty_report_line_reads_as_absent | pass | yes |
| REQ-EVD-007.N2 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N2_a_stale_report_is_deleted_and_not_read | pass | yes |
| REQ-EVD-007.N3 | tests/test_sdd.py::NoReportTests::test_REQ_EVD_007_N3_a_malformed_report_is_no_report | pass | yes |
| REQ-EVD-007.N4 | tests/test_sdd.py::CannotStartTests::test_REQ_EVD_007_N4_a_command_that_cannot_start | pass | yes (an earlier last-run.log is written and asserted unchanged) |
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

Findings:
- H1 (text-only, design drift, no behavior impact) design.md Components, the `step_command` entry: "`one`, `full`, `component`, `report` from `design_line`". In the code, `step_command` reads only the line for its step (`Test command`, `Test component` or `Test one`) and returns the printed command and its words; the `Test report` line is read by `cmd_test` (passed to `run_step`) and checked by `refuse_step_lines`. This is the third round on the same Components text (F4, G3): per the Verifier role it is reported to the operator to correct or accept, not looped.

No scenario test is weak, so no task is added.

Verdict: GAPS — 1 text-only finding (H1: design.md says `step_command` reads the `Test report` line; `cmd_test` does); code, tests, replay and mutations clean
