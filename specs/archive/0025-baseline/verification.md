## Verification
<!-- Verifier: commands run, results, coverage, findings, verdict. -->

- Date: 2026-12-14 · Verifier: subagent (strong), claude-opus-5-5, effort high, read-only
- Tests: `SDD test full` → result: 1064 passed, 6 failed, 0 errors, 1 skipped (1071 tests) in 151.0s.
  The 6 failures are ThemeEditorTests and ThemeFoundationTests (REQ-UIK-011 to 014, defects D1–D6
  from change 0046, minor, undecided). The same 6 tests fail on a clean HEAD copy (`git archive HEAD`,
  8 failures with subtests): outside this change, not counted as its gaps. Minor defects do not block
  the results gate. The skip is a UIK browser test that needs its environment.
- Check: `SDD check --stage verify` → result: OK (31 warnings: 23 pre-existing tasks, size cap 605 > 400
  accepted by the operator in round 2, Critic rounds auditing IDs outside this change, Verifier line
  missing before this section)
- Replay: `SDD replay --base HEAD` → replay: 46 confirmed, 1 mismatch, 0 skipped (T11, finding F3)
- Mutate: `SDD mutate` → mutate: 66 caught, 0 survived or invalid
- Coverage: not available (coverage.py is not installed; not installed without asking)
- Working tree after replay and mutate: unchanged (same modified and new files, same diff)

| Scenarios | Test (tests/test_sdd.py) | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-BSL-001.S1, S2, S3 | BaselineNewTests::test_REQ_BSL_001_S1_S2_S3_initial_baseline_numbered_0000 | pass | yes |
| REQ-BSL-001.B1, B2 | BaselineNewTests::test_REQ_BSL_001_B1_B2_next_number_after_a_0000_folder_and_no_capability | pass | yes |
| REQ-BSL-001.S4, B3 | BaselineNewTests::test_REQ_BSL_001_S4_B3_notes_for_open_changes_that_add_requirements | pass | yes |
| REQ-BSL-001.N1, N3 | BaselineNewTests::test_REQ_BSL_001_N1_N3_bad_slug_and_uninitialized_project_refused | pass | yes |
| REQ-BSL-001.N4 | BaselineNewTests::test_REQ_BSL_001_N4_a_second_baseline_refused_while_one_is_open | pass | yes |
| REQ-BSL-002.S1, B1, B2 | BaselineCatchUpTests::test_REQ_BSL_002_S1_B1_B2_catch_up_from_the_last_archived_change | pass | yes |
| REQ-BSL-002.B3, B4 | BaselineCatchUpTests::test_REQ_BSL_002_B3_B4_specs_left_out_deleted_listed_ignored_left_out | pass | yes |
| REQ-BSL-002.N1 | BaselineCatchUpTests::test_REQ_BSL_002_N1_a_catch_up_refused_while_a_baseline_is_open | pass | yes |
| REQ-BSL-002.N2, N3, N4 | BaselineCatchUpTests::test_REQ_BSL_002_N2_N3_N4_no_history_gives_baseline_commit_none | pass | yes (N4: specs/.sdd/active is the only write outside the new folder, part of creating the change) |
| REQ-BSL-003.S1, S2, B1 | BaselineSizeTests::test_REQ_BSL_003_S1_S2_B1_no_size_cap_for_a_baseline | pass | yes |
| REQ-BSL-004.S1, S2, B2, B1 | BaselineFindingsTests::test_REQ_BSL_004_S1_S2_B2_B1_findings_with_text_and_gaps_accepted | pass | yes (replay: F3) |
| REQ-BSL-004.N1, N2 | BaselineFindingsTests::test_REQ_BSL_004_N1_N2_a_missing_or_template_only_findings_report_refused | pass | yes |
| REQ-BSL-004.N3 | BaselineFindingsTests::test_REQ_BSL_004_N3_known_gaps_holding_only_the_template_comment_refused | pass | yes |
| REQ-BSL-004.N5, N6 | BaselineFindingsTests::test_REQ_BSL_004_N5_N6_an_unreadable_findings_report_gives_the_cannot_read_error | pass | yes |
| REQ-BSL-004.N4 | BaselineFindingsTests::test_REQ_BSL_004_N4_the_spec_approval_refused_while_a_baseline_check_fails | pass | yes |
| REQ-BSL-010.S1, B1, B2, B3 | BaselineLinkTests::test_REQ_BSL_010_S1_B1_B2_B3_a_valid_link_is_accepted_and_counted | pass | yes |
| REQ-BSL-010.N7, N11 | BaselineLinkTests::test_REQ_BSL_010_N7_N11_a_wrong_header_or_a_links_file_that_is_a_folder_refused | pass | yes |
| REQ-BSL-010.N6, N4 | BaselineLinkTests::test_REQ_BSL_010_N6_N4_a_test_cell_without_a_name_or_a_path_that_is_not_a_test_file_refused | pass | yes |
| REQ-BSL-010.N1, N2 | BaselineLinkTests::test_REQ_BSL_010_N1_N2_an_unknown_or_a_repeated_scenario_refused | pass | yes |
| REQ-BSL-010.N5 | BaselineLinkTests::test_REQ_BSL_010_N5_a_test_name_the_file_does_not_contain_refused | pass | yes |
| REQ-BSL-010.S2, N9 | BaselineApprovalTests::test_REQ_BSL_010_S2_N9_a_link_is_archived_and_a_failing_link_check_refuses_the_approval | pass | yes |
| REQ-BSL-011.S1, S2, B1 | BaselineCountTests::test_REQ_BSL_011_S1_S2_B1_B2_the_tests_line_of_an_open_baseline | pass | yes |
| REQ-BSL-011.B2 | same test | pass | yes for the Then, but the test's Given adds a test naming REQ-SES-001.N1 that the spec's Given lacks (F1) |
| REQ-BSL-011.N1 | BaselineCountTests::test_REQ_BSL_011_N1_N2_an_invalid_link_or_a_readme_mention_is_not_a_test | pass | yes |
| REQ-BSL-011.N2 | same test | pass | yes for the Then, but built on the N1 baseline, not the S1 baseline the Given names (F2) |
| REQ-BSL-005.S1, S2 | BaselineApprovalTests::test_REQ_BSL_005_S1_S2_the_approval_archives_the_baseline_with_the_test_decision | pass | yes |
| REQ-BSL-005.S3, S4, B1, B2, B4 | BaselineApprovalTests::test_REQ_BSL_005_S3_S4_B1_B2_B4_restated_and_removed_requirements_and_the_coverage_gap | pass | yes (S3 uses 0001-catch-up from 0000-app-baseline in place of 0048 from 0046; same rule) |
| REQ-BSL-005.B3 | BaselineApprovalTests::test_REQ_BSL_005_B3_proceed_leaves_the_hold_record_unread | pass | yes |
| REQ-BSL-005.N1, N2, N4 | BaselineApprovalTests::test_REQ_BSL_005_N1_N2_N4_a_missing_or_wrong_test_decision_refused_before_the_open_question | pass | yes |
| REQ-BSL-005.N3 | BaselineApprovalTests::test_REQ_BSL_005_N3_tests_on_a_change_that_is_not_a_baseline_refused | pass | yes |
| REQ-BSL-005.N5, N7, N8 | BaselineApprovalTests::test_REQ_BSL_005_N5_N7_N8_an_archive_folder_an_invalid_record_or_lexicon_refuses_with_nothing_written | pass | yes |
| REQ-BSL-005.N10 | BaselineApprovalTests::test_REQ_BSL_005_N10_an_unwritable_capability_spec_refuses_before_any_write | pass | yes |
| REQ-APR-005.N8 | BaselineApprovalTests::test_REQ_APR_005_N8_a_baselines_spec_approval_cannot_be_marked_ultra | pass | yes |
| REQ-APR-005.S1–S4, N1–N7, B1–B4 | UltraApproveTests (21 tests, kept) | pass | yes (unchanged tests, regression) |
| REQ-BSL-013.S1, S2, B1 | HoldRecordTests::test_REQ_BSL_013_S1_S2_B1_the_hold_table_written_only_by_sdd | pass | yes |
| REQ-BSL-013.N1, N2, N3, N5 | HoldRecordTests::test_REQ_BSL_013_N1_N2_N3_N5_an_invalid_or_unreadable_record_is_reported_by_status | pass | yes |
| REQ-BSL-013.B2 | HoldRecordTests::test_REQ_BSL_013_B2_no_record_lists_no_hold_and_creates_no_file | pass | yes |
| REQ-BSL-006.S1, S2, N1, B3 | HoldGateTests::test_REQ_BSL_006_S1_S2_N1_B3_the_plan_gate_refuses_a_feature_change_while_a_hold_is_open | pass | yes |
| REQ-BSL-006.N2, N3 | HoldGateTests::test_REQ_BSL_006_N2_N3_a_mini_feature_change_and_an_ultra_plan_approval_are_refused | pass | yes |
| REQ-BSL-006.B2, B4 | HoldGateTests::test_REQ_BSL_006_B2_B4_defect_and_hardening_plan_gates_ignore_the_record | pass | yes |
| REQ-BSL-006.N4, N5 | HoldGateTests::test_REQ_BSL_006_N4_N5_an_invalid_or_unreadable_record_refuses_a_feature_plan | pass | yes |
| REQ-BSL-007.S1, S2, S3, B1 | HoldStatusTests::test_REQ_BSL_007_S1_S2_S3_B1_status_hold_lines_and_json_entries | pass | yes |
| REQ-BSL-008.S1, B1 | HoldLiftTests::test_REQ_BSL_008_S1_B1_hold_lift_changes_only_the_first_open_row_of_that_baseline | pass | yes |
| REQ-BSL-008.N1, N2, N3, N4 | HoldLiftTests::test_REQ_BSL_008_N1_N2_N3_N4_a_lift_with_empty_evidence_or_no_open_hold_refuses | pass | yes |
| REQ-BSL-008.N6, N5 | HoldLiftTests::test_REQ_BSL_008_N6_N5_a_lift_on_an_invalid_or_unwritable_record_refuses | pass | yes |
| REQ-BSL-009.S1, S2, B1, B3 | HoldClosureTests::test_REQ_BSL_009_S1_S2_B1_B3_a_hold_closes_when_every_current_scenario_has_a_test | pass | yes |
| REQ-BSL-009.S3, N1, N3 | HoldClosureTests::test_REQ_BSL_009_S3_N1_N3_archived_links_count_and_a_deleted_test_reopens_the_hold | pass | yes (N3 replans 0003-x, logged decision; same closed-then-open point) |
| REQ-BSL-007.B3, REQ-BSL-009.N2 | HoldClosureTests::test_REQ_BSL_007_B3_REQ_BSL_009_N2_an_all_tested_hold_shows_closed_and_a_missing_archive_keeps_it_open | pass | yes |

Red evidence: every non-pre-existing red is an assertion failure about the behavior (or a usage error
for a command that did not exist yet). The pre-existing tasks with `(after T<n>)` are sound by reading:
each depends on code an earlier task of this change added. T11 is sound in substance (the accepted
cases give no error once `baseline` exists) but its red line lacks `(after T1)` (F3).

Method review (project rule 1). `method/phases/baseline.md`, read as an agent would: it gives the
initial and catch-up procedure (create, notes, catch-up list or no history, rerun of the diff before the
gate), touch nothing (code, tests, data, configuration; no test that writes data or logs a defect),
doubtful behavior as observed with a finding and a known gap, capability by capability, the findings
report with the linking material (tests that exist, scenarios named and proven, effort, coverage gap
matching `status`), linking with its limits, telling the operator the coverage gap at the gate, the
hold/proceed decision as the operator's own (never `--ultra`), recovery from a failed write, and the
hold. It names no outside project. The FM56–FM74 method rules are present: FM56/57/58 step 4, FM60
step 8.6, FM64 step 8.3, FM65/FM72 step 2, FM66 step 4, FM67/68 step 7, FM71 end of step 8, FM73 in
ultra.md (approvals, questions, pauses, never `hold lift`) and clarify.md step 5. Gap: F4.
SKILL.md (phase row, description, "Not built yet", version 1.9.0), overview.md, format.md, approve.md,
archive.md and both roles match the spec and the design.

README and RELEASE_NOTES claims: version 1.9.0 (SKILL.md metadata 1.9.0); "about 5,400 lines" (sdd.py
5,389); "22 commands" (22 top-level subcommands, 20 at HEAD plus `baseline` and `hold`); "1071 tests"
(the full run); "13 requirements (12 new, 1 modified)" (REQ-BSL-001 to 011 and 013, REQ-APR-005
[MODIFIED]). All accurate. Gap: F5. Outside this change: RELEASE_NOTES has no 1.8.2 entry (the latest
before 1.9.0 is "1.8.1 candidate"); noted, not counted.

Findings:
- F1 (spec slip) REQ-BSL-011.B2: its Given (the S1 baseline plus a test naming REQ-SES-002.S1) counts
  2 of 3, while its Then says 3 of 3; the test also names test_REQ_SES_001_N1 so the Then holds. The
  rule it proves (a scenario with a test and a link counts once, not by link) is asserted. → amendment
  pending with the operator: A) add "and test_REQ_SES_001_N1" to the Given, or B) Then "2 of 3 ... (0
  by link)" and the test changed to match.
- F2 (spec slip) REQ-BSL-011.N2: its Given names "the S1 baseline" (2 of 3), its Then quotes "1 of 3"
  unchanged; the test builds on the N1 baseline (logged decision). → fold into the same amendment:
  Given "the N1 baseline where only README.md names REQ-SES-001.N1".
- F3 (replay mismatch, red evidence) T11's red line reads "pre-existing — no findings or gaps check
  exists yet…" with no `(after T1)`, so replay runs the test at the base, where there is no `baseline`
  command, and it fails. The behavior was pre-existing only after T1. → the Implementer corrects T11's
  red line to "pre-existing (after T1) — …" and reruns `SDD replay --base HEAD`; no code change.
- F4 (method gap, baseline.md) the spec gate's check needs the proposal's Topics table (the nine core
  topics) and its Intent and Scope, as for any standard change, but baseline.md never says how the
  proposal is written for a baseline or that `SDD next` drives propose, specify and clarify; an agent
  following baseline.md alone first meets "topic … is not covered" errors at the gate. Not in the
  design's step list, so not a missed task. → operator: A) add a short step to baseline.md (fill the
  proposal and run the interview as for a standard change, answers from the code and the operator;
  follow `SDD next`), a docs task; or B) accept as is.
- F5 (docs) RELEASE_NOTES 1.9.0 opens with "A pilot that baselined an existing project recorded its
  baseline as an ordinary change numbered 0001…". It names no project but points to one outside this
  repository, against the operator's A2 instruction (general terms only, no mention of any project).
  → reword in general terms (for example "Done as an ordinary change, a baseline took number 0001, …"),
  a docs fix.

Verdict: GAPS — 5 open findings: F1, F2 (spec slips, amendment pending with the operator), F3 (T11 red line, evidence correction by the Implementer), F4 (baseline.md proposal step, operator to decide), F5 (release notes wording)

### Round 2

- Date: 2026-12-15 · Verifier: subagent (strong), claude-opus-5-5, effort high, read-only
- Tests: `SDD test full` → result: 1064 passed, 6 failed, 0 errors, 1 skipped (1071 tests) in 150.5s.
  The 6 failures are the same ThemeEditorTests and ThemeFoundationTests as round 1 (REQ-UIK-011 to 014,
  defects D1–D6 from change 0046, decided "later"): outside this change. The skip is the UIK browser test.
- Component: `SDD test component BSL` → result: 44 passed, 0 failed, 0 errors, 0 skipped (44 tests) in 8.6s
- Check: `SDD check --stage verify` → result: OK (30 warnings: 24 pre-existing tasks, size cap 605 > 400
  accepted by the operator, 5 Critic-round audits of IDs outside this change; open defects: 6, 0 critical,
  0 undecided)
- Replay: `SDD replay --base HEAD` → replay: 47 confirmed, 0 mismatch, 0 skipped (T11 "confirmed now
  (depends on T1)")
- Mutate: not rerun. skill/sdd/scripts/sdd.py (2026-12-14T17:43Z) and tests/test_sdd.py
  (2026-12-14T17:36Z) are unchanged since round 1's run (18:05Z): mutate: 66 caught, 0 survived or invalid
  still holds.
- Coverage: not available (unchanged from round 1)
- Working tree after replay: unchanged (same `git status --porcelain`, same `git diff` hash as before the run)

Findings from round 1:
- F1 closed: spec.md REQ-BSL-011.B2 Given now "the S1 baseline whose tests also name test_REQ_SES_002_S1
  and test_REQ_SES_001_N1", which is what the B2 subtest builds; Then "3 of 3 … (0 by link)" holds. A3 in
  proposal.md, approved ("Approve A3", 2026-12-15, amend row).
- F2 closed: REQ-BSL-011.N2 Given now "the N1 baseline where only README.md names REQ-SES-001.N1", which
  the N2 subtest builds on; Then "1 of 3" unchanged. Same amendment A3.
- F3 closed: T11's red line reads "pre-existing (after T1) — …"; replay 47 confirmed.
- F4 closed: method/phases/baseline.md step "1a. The proposal" (Intent, Scope, the nine core topics of
  the interview, then `SDD next` through propose, specify and clarify to the spec gate, step 8).
- F5 closed: RELEASE_NOTES 1.9.0 opens "Done as an ordinary change, a baseline took number 0001, …",
  general terms, no outside project. (The "pilot" mention at line 99 is in the 1.8.0 entry, not this change.)

Scenario matrix: as in round 1, now `yes` for REQ-BSL-011.B2 and N2 (Givens match the tests). Every
scenario `yes`.

New findings: none.

Verdict: PASS
