<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

Round 1 (2026-11-30): Verdict GAPS, 4 findings F1-F4 (weak N4 test, README roadmap row, glossary wording, design text). Below is round 2.

- Date: 2026-11-30 · Verifier: subagent (strong), round 2, fresh session
- Tests: `SDD test full` (pinned 1.0.0 tool, running `python3 -m tests.junit_run tests.test_sdd` on the code under verification) → result: 601 passed, 0 failed, 0 errors, 0 skipped (601 tests) in 40.1s
- Check: `SDD check --stage verify` → result: OK (11 warnings: the pre-existing tasks T2-T7, T11-T15); the development copy's check also → result: OK
- Replay: `SDD replay --base b34622f` → replay: 15 confirmed, 0 mismatch, 0 skipped (T5, T7, T14 checked now only, as marked)
- Mutate: `SDD mutate` → mutate: 63 caught, 0 survived or invalid (M44 is an unused number; the Mutations guidance rules each have an entry)
- Coverage: not available (no coverage.py or pytest-cov installed; nothing installed). Error branches read by hand: the report delete failing with an error other than "not found" (FM24) and the `.gitignore` write failing after the log (FM20) have no test, both accepted in the design; `git` missing in the report-path check has no test.
- Round 1 fixes checked in the files: F1 fixed (CannotStartTests writes `specs/.sdd/runs/last-run.log` before the run and asserts its text unchanged; T15 is a sound pre-existing task, it passes at the base in replay). F2 fixed (README v1 row says 1.0.0 added the run plan, baseline and run reuse and 1.1.0 removed them). F3 partly fixed: the EVD and Replay entries are now right, but the new intro claim "the changes are in number order" is false (see G2). F4 partly fixed: the Components names, `write_atomic` and FM24 now match the code, but the Approach and one Components entry still drift (see G3).
- Code read independently (`cmd_test`, the refusal helpers, `run_step`, `write_log`, `read_junit`, `report_lines`): the refusal order matches REQ-EVD-011; the report is deleted before the run and a start failure writes no log or `.gitignore`; the log and `.gitignore` are written only after the command ended; the exit-code rules match REQ-EVD-007.
- Red evidence: T1, T8, T9, T10 show real assertion failures about the behavior. The `(after T1)` claims of T2, T5, T7 and T14's `(after T13)` were checked by replay (now only) and hold as round 1 found against 1.0.0. The plain pre-existing T3, T4, T6, T11, T12, T13, T15 pass at the base (replay confirmed), and each guarded rule has a caught mutation.
- Removal: sdd.py has no `run-plan`, baseline, `--red`, `--green`, `--rerun`, run records or path hiding; `run-plan` gets argparse's "invalid choice" and `test full --rerun` "unrecognized arguments" (exit 2). `sort-failures` (with `--passed-before`, REQ-EVD-006 kept), replay, mutate and check work. Remaining "baseline" mentions in SKILL.md, overview.md and README are the planned v2 `baseline` phase, a different thing.
- Method and delivery text: the method files (SKILL.md, overview.md, format.md, implement.md, verify.md, implementer.md, verifier.md) match the code; README's "about 3,200 lines with 17 commands and 601 tests" holds (3,241 lines, 17 commands); SKILL.md version 1.1.0; no private data in the added lines (rule 6).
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
| REQ-EVD-007.N4 | tests/test_sdd.py::CannotStartTests::test_REQ_EVD_007_N4_a_command_that_cannot_start | pass | yes (round 1's F1 fixed: an earlier last-run.log is written and asserted unchanged) |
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
- G1 (delivery text) RELEASE_NOTES.md 1.1.0, line 21: "The change has 36 scenarios and 14 tasks"; with T15 the change has 15 tasks.
- G2 (delivery text, round 1's F3 again) docs/glossary.md intro: "the changes are in number order", but "Changes so far" lists 0011 between 0008 and 0009. Either move 0011 to the end or change the claim.
- G3 (design drift, no behavior impact, round 1's F4 again) design.md Approach, "One command, three steps", still names `task_command` (the code has `task_argv`); Components says `step_command` runs the "missing or empty" and "quote not closed" checks, but those are in `refuse_step_lines`, and `step_command` only builds the command. For the operator to correct or accept.

No scenario test is weak, so no task is added. G2 and G3 are second rounds on the same text items as F3 and F4: per the Verifier role this pattern is reported to the operator rather than looping.

Verdict: GAPS — 3 text findings (G1 release-note task count, G2 glossary order claim, G3 design helper names); code, tests, replay and mutations clean
