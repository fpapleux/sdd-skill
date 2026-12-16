## Tasks

- [x] T1 REQ-BSL-001.S1 REQ-BSL-001.S2 REQ-BSL-001.S3 initial baseline numbered 0000 with the eight files, front matter, active change and created line; new still starts at 0001
  - tier: strong
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_S1_S2_S3_initial_baseline_numbered_0000
  - red: AssertionError: 2 != 0 : usage: sdd.py ... invalid choice: 'baseline' (1 tests, failures=2: no baseline command, so S2 has no 0000 folder to archive; S3 holds already)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T2 REQ-BSL-001.B1 REQ-BSL-001.B2 an existing 0000 folder gives the next number; no --capability gives an empty capabilities line
  - tier: mid
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_B1_B2_next_number_after_a_0000_folder_and_no_capability
  - red: AssertionError: Lists differ: ['0000-app-baseline', '0000-second'] != ['0000-app-baseline', '0001-second'] (1 tests, failures=1: an existing 0000 folder does not move the number; B2 holds already after T1)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T3 REQ-BSL-001.S4 REQ-BSL-001.B3 notes for each open change that adds a requirement, none for one with no requirement or abandoned
  - tier: mid
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_S4_B3_notes_for_open_changes_that_add_requirements
  - red: AssertionError: "note: 0001-app-spec is still 'spec-approved' and adds requirements; ..." not found in ['created specs/changes/0000-app/ (...) (initial baseline, size: standard, assurance: production)'] (1 tests, failures=1: no note lines; B3 holds while no note is printed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T4 REQ-BSL-001.N1 REQ-BSL-001.N3 bad slug and uninitialized project refused with new's errors, no folder, active unchanged
  - tier: light
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_N1_N3_bad_slug_and_uninitialized_project_refused
  - red: pre-existing (after T1) — cmd_baseline runs new's require_init and slug checks before any write
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T5 REQ-BSL-001.N4 a second baseline refused while another is open
  - tier: light
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_N4_a_second_baseline_refused_while_one_is_open
  - red: AssertionError: 0 != 1 : created specs/changes/0001-again/ (...) (initial baseline, size: standard, assurance: production) (1 tests, failures=1: a second baseline is created while one is open)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T6 REQ-BSL-002.S1 REQ-BSL-002.B1 REQ-BSL-002.B2 catch-up baseline from the last archived change: number, baseline_from, baseline_commit (12 characters), sorted file list
  - tier: strong
  - test: tests/test_sdd.py::BaselineCatchUpTests.test_REQ_BSL_002_S1_B1_B2_catch_up_from_the_last_archived_change
  - red: AssertionError: None != 'b676360363ed15a12edca4e531650963df0565a0' (1 tests, failures=2: no baseline_commit and no catch-up lines in S1 and B1; B2's number and baseline_from hold after T1)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 1.5s

- [x] T7 REQ-BSL-002.B3 REQ-BSL-002.B4 empty list when only specs/ changed; untracked files listed, ignored left out, deleted files listed
  - tier: mid
  - test: tests/test_sdd.py::BaselineCatchUpTests.test_REQ_BSL_002_B3_B4_specs_left_out_deleted_listed_ignored_left_out
  - red: pre-existing (after T6) — catch_up already drops specs/ paths, lists deletions and leaves ignored files out
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 1.3s

- [x] T8 REQ-BSL-002.N1 a catch-up refused while a baseline is open
  - tier: light
  - test: tests/test_sdd.py::BaselineCatchUpTests.test_REQ_BSL_002_N1_a_catch_up_refused_while_a_baseline_is_open
  - red: pre-existing (after T5) — the open-baseline refusal covers catch-up baselines at clarifying too
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.9s

- [x] T9 REQ-BSL-002.N2 REQ-BSL-002.N3 REQ-BSL-002.N4 no repository, uncommitted archive folder or no git program: baseline_commit none and the no-history line
  - tier: mid
  - test: tests/test_sdd.py::BaselineCatchUpTests.test_REQ_BSL_002_N2_N3_N4_no_history_gives_baseline_commit_none
  - red: pre-existing (after T6) — catch_up returns (None, []) on any git failure, an empty hash or no git program
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 1.0s

- [x] T10 REQ-BSL-003.S1 REQ-BSL-003.S2 REQ-BSL-003.B1 no size cap for a baseline, the status size text, the cap kept for other changes
  - tier: mid
  - test: tests/test_sdd.py::BaselineSizeTests.test_REQ_BSL_003_S1_S2_B1_no_size_cap_for_a_baseline
  - red: AssertionError: False is not true :   0 requirements · ... · 0 known gaps · 2800/400 lines (1 tests, failures=2: S1 gets the size cap warning, S2 shows 2800/400; B1 holds already)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T11 REQ-BSL-004.S1 REQ-BSL-004.S2 REQ-BSL-004.B2 REQ-BSL-004.B1 findings report with text and gaps accepted; a one-line report passes; other changes unchecked
  - tier: mid
  - test: tests/test_sdd.py::BaselineFindingsTests.test_REQ_BSL_004_S1_S2_B2_B1_findings_with_text_and_gaps_accepted
  - red: pre-existing (after T1) — no findings or gaps check exists yet, so these accepted cases give no error; T12 to T14 add the checks this test then guards
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T12 REQ-BSL-004.N1 REQ-BSL-004.N2 a missing or template-only findings.md is refused
  - tier: mid
  - test: tests/test_sdd.py::BaselineFindingsTests.test_REQ_BSL_004_N1_N2_a_missing_or_template_only_findings_report_refused
  - red: AssertionError: 0 != 1 : check 0000-app-baseline (stage: spec, assurance: production) (1 tests, failures=2: no findings report check, a missing or template-only findings.md passes)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T13 REQ-BSL-004.N3 Known gaps holding only the template comment are refused
  - tier: light
  - test: tests/test_sdd.py::BaselineFindingsTests.test_REQ_BSL_004_N3_known_gaps_holding_only_the_template_comment_refused
  - red: AssertionError: 0 != 1 : check 0000-app-baseline (stage: spec, assurance: production) (1 tests, failures=1: Known gaps holding only the template comment pass)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T14 REQ-BSL-004.N5 REQ-BSL-004.N6 a findings.md that is a folder or not UTF-8 gives the cannot-read error
  - tier: light
  - test: tests/test_sdd.py::BaselineFindingsTests.test_REQ_BSL_004_N5_N6_an_unreadable_findings_report_gives_the_cannot_read_error
  - red: AssertionError: check raised IsADirectoryError(21, 'Is a directory') (1 tests, failures=2: a folder or non-UTF-8 findings.md makes check raise; N6: UnicodeDecodeError)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T15 REQ-BSL-004.N4 the spec approval is refused while a baseline check fails
  - tier: light
  - test: tests/test_sdd.py::BaselineFindingsTests.test_REQ_BSL_004_N4_the_spec_approval_refused_while_a_baseline_check_fails
  - red: AssertionError: 2 != 1 : usage: sdd.py ... error: unrecognized arguments: --tests proceed (1 tests, failures=1: approve has no --tests option, so the baseline's approval never reaches the check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T16 REQ-BSL-010.S1 REQ-BSL-010.B1 REQ-BSL-010.B2 REQ-BSL-010.B3 a valid link is accepted and shown; a name with spaces; header only or no file counts 0 by link
  - tier: strong
  - test: tests/test_sdd.py::BaselineLinkTests.test_REQ_BSL_010_S1_B1_B2_B3_a_valid_link_is_accepted_and_counted
  - red: AssertionError: unexpectedly None : project assurance: production ... (1 tests, failures=4: status prints no tests line for S1, B1, B2, B3; check has no link reader)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.7s

- [x] T17 REQ-BSL-010.N7 REQ-BSL-010.N11 a wrong header or a links file that is a folder is refused
  - tier: light
  - test: tests/test_sdd.py::BaselineLinkTests.test_REQ_BSL_010_N7_N11_a_wrong_header_or_a_links_file_that_is_a_folder_refused
  - red: pre-existing (after T16) — read_links from T16 already checks the header and reads the file in try
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T18 REQ-BSL-010.N6 REQ-BSL-010.N4 a Test cell with no :: or a path that is not a test file is refused
  - tier: mid
  - test: tests/test_sdd.py::BaselineLinkTests.test_REQ_BSL_010_N6_N4_a_test_cell_without_a_name_or_a_path_that_is_not_a_test_file_refused
  - red: pre-existing (after T16) — read_links from T16 already needs <path>::<name> and a test file of the project
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T19 REQ-BSL-010.N1 REQ-BSL-010.N2 an unknown scenario or a repeated scenario row is refused
  - tier: mid
  - test: tests/test_sdd.py::BaselineLinkTests.test_REQ_BSL_010_N1_N2_an_unknown_or_a_repeated_scenario_refused
  - red: pre-existing (after T16) — read_links from T16 already refuses unknown scenarios and the later repeated row
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T20 REQ-BSL-010.N5 a test name the file does not contain is refused
  - tier: mid
  - test: tests/test_sdd.py::BaselineLinkTests.test_REQ_BSL_010_N5_a_test_name_the_file_does_not_contain_refused
  - red: pre-existing (after T16) — read_links from T16 already looks for the name in the file's text
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T21 REQ-BSL-011.S1 REQ-BSL-011.S2 REQ-BSL-011.B1 REQ-BSL-011.B2 the tests line for a baseline only: counts, no requirement, tested and linked counted once
  - tier: strong
  - test: tests/test_sdd.py::BaselineCountTests.test_REQ_BSL_011_S1_S2_B1_B2_the_tests_line_of_an_open_baseline
  - red: pre-existing (after T16) — the status tests line and baseline_count from T16 already give these counts
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T22 REQ-BSL-011.N1 REQ-BSL-011.N2 an invalid link or a README mention does not count as a test
  - tier: mid
  - test: tests/test_sdd.py::BaselineCountTests.test_REQ_BSL_011_N1_N2_an_invalid_link_or_a_readme_mention_is_not_a_test
  - red: pre-existing (after T16) — only valid links and test files count, as T16 reads them
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T23 REQ-BSL-005.S1 REQ-BSL-005.S2 --tests hold: living spec, lexicon, hold record, proposal row, archive folder, active cleared
  - tier: strong
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_S1_S2_the_approval_archives_the_baseline_with_the_test_decision
  - red: AssertionError: False is not true : no living spec sessions (1 tests, failures=2: the approval takes the plain spec gate, so S1 and S2 write no living spec and nothing is archived)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.5s

- [x] T24 REQ-BSL-005.S3 REQ-BSL-005.S4 REQ-BSL-005.B1 REQ-BSL-005.B2 REQ-BSL-005.B4 catch-up restated and removed requirements, the coverage gap with the operator's decision, no gap for - None, one gap per capability
  - tier: strong
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_S3_S4_B1_B2_B4_restated_and_removed_requirements_and_the_coverage_gap
  - red: pre-existing (after T23) — approve_baseline from T23 already merges tags and writes per-capability coverage gaps
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.7s

- [x] T25 REQ-BSL-005.B3 --tests proceed leaves specs/holds.md untouched and unread
  - tier: light
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_B3_proceed_leaves_the_hold_record_unread
  - red: pre-existing (after T23) — approve_baseline from T23 builds the hold record only for hold
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T26 REQ-BSL-005.N1 REQ-BSL-005.N2 REQ-BSL-005.N4 a missing or wrong --tests value is refused before the open-question error
  - tier: mid
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_N1_N2_N4_a_missing_or_wrong_test_decision_refused_before_the_open_question
  - red: AssertionError: 0 != 1 : specs/capabilities/sessions/spec.md: added REQ-SES-001, added REQ-SES-002 (1 tests, failures=2: N1 gets the open-question error, N2 archives with --tests later; N4 holds already after T23)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T27 REQ-BSL-005.N3 --tests on a change that is not a baseline is refused
  - tier: light
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_N3_tests_on_a_change_that_is_not_a_baseline_refused
  - red: AssertionError: 0 != 1 : 0001-x: spec approved → spec-approved (the spec is now locked) (1 tests, failures=1: --tests on a change that is not a baseline is ignored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T28 REQ-BSL-005.N5 REQ-BSL-005.N7 REQ-BSL-005.N8 an existing archive folder, an invalid hold record or an invalid lexicon refuses with nothing written
  - tier: mid
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_N5_N7_N8_an_archive_folder_an_invalid_record_or_lexicon_refuses_with_nothing_written
  - red: AssertionError: 0 != 1 : specs/capabilities/sessions/spec.md: added REQ-SES-001, added REQ-SES-002 (1 tests, failures=1: N7 archives over an invalid hold record; N5 and N8 hold already after T23)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.5s

- [x] T29 REQ-BSL-005.N10 an unwritable capability spec refuses before any write
  - tier: mid
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_005_N10_an_unwritable_capability_spec_refuses_before_any_write
  - red: AssertionError: approve raised PermissionError(13, 'Permission denied') (1 tests, failures=1: the first capability write fails with a traceback, no access check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T30 REQ-BSL-010.S2 REQ-BSL-010.N9 a link is archived with the baseline; a failing link check refuses the approval
  - tier: mid
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_BSL_010_S2_N9_a_link_is_archived_and_a_failing_link_check_refuses_the_approval
  - red: pre-existing (after T23) — the approval moves the whole folder and refuses on check_baseline's link errors from T16
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T31 REQ-BSL-013.S1 REQ-BSL-013.S2 REQ-BSL-013.B1 the hold table written only by sdd.py: first row, lift row, a pipe in the evidence
  - tier: strong
  - test: tests/test_sdd.py::HoldRecordTests.test_REQ_BSL_013_S1_S2_B1_the_hold_table_written_only_by_sdd
  - red: AssertionError: 2 != 0 : usage: sdd.py ... (1 tests, failures=2: S2 has no hold lift command, B1 status --json has no 'holds'; S1 holds already after T28)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.5s

- [x] T32 REQ-BSL-013.N1 REQ-BSL-013.N2 REQ-BSL-013.N3 REQ-BSL-013.N5 a record with no header, a short row, an unknown status or unreadable is reported by status
  - tier: mid
  - test: tests/test_sdd.py::HoldRecordTests.test_REQ_BSL_013_N1_N2_N3_N5_an_invalid_or_unreadable_record_is_reported_by_status
  - red: AssertionError: 'holds: cannot read specs/holds.md' not found in [...] (1 tests, failures=4: status prints no holds line for any invalid record)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T33 REQ-BSL-013.B2 no record: status lists no hold and creates no file
  - tier: light
  - test: tests/test_sdd.py::HoldRecordTests.test_REQ_BSL_013_B2_no_record_lists_no_hold_and_creates_no_file
  - red: pre-existing (after T31) — status always sets holds from hold_states, an empty list with no record, and reads without writing
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T34 REQ-BSL-006.S1 REQ-BSL-006.S2 REQ-BSL-006.N1 REQ-BSL-006.B3 plan gate refuses a feature change while a hold is open, naming every open hold; passes with none or a lifted one
  - tier: strong
  - test: tests/test_sdd.py::HoldGateTests.test_REQ_BSL_006_S1_S2_N1_B3_the_plan_gate_refuses_a_feature_change_while_a_hold_is_open
  - red: AssertionError: 0 != 1 : 0003-x: plan approved → planned (1 tests, failures=2: N1 and B3 pass the plan gate under an open hold; S1, S2 hold already)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T35 REQ-BSL-006.N2 REQ-BSL-006.N3 a mini feature change and an ultra plan approval are refused by the hold
  - tier: mid
  - test: tests/test_sdd.py::HoldGateTests.test_REQ_BSL_006_N2_N3_a_mini_feature_change_and_an_ultra_plan_approval_are_refused
  - red: pre-existing (after T34) — hold_gate sits in the plan branch every size and ultra share, after require_intent_for_ultra
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T36 REQ-BSL-006.B2 REQ-BSL-006.B4 defect and hardening plan gates ignore the record
  - tier: light
  - test: tests/test_sdd.py::HoldGateTests.test_REQ_BSL_006_B2_B4_defect_and_hardening_plan_gates_ignore_the_record
  - red: pre-existing (after T34) — hold_gate is called only when the change's type is feature
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T37 REQ-BSL-006.N4 REQ-BSL-006.N5 an invalid or unreadable record refuses a feature plan
  - tier: light
  - test: tests/test_sdd.py::HoldGateTests.test_REQ_BSL_006_N4_N5_an_invalid_or_unreadable_record_refuses_a_feature_plan
  - red: pre-existing (after T34) — hold_gate raises the record's problem before it looks at any row
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T38 REQ-BSL-007.S1 REQ-BSL-007.S2 REQ-BSL-007.S3 REQ-BSL-007.B1 status hold lines and JSON entries, open holds only, no active change needed
  - tier: mid
  - test: tests/test_sdd.py::HoldStatusTests.test_REQ_BSL_007_S1_S2_S3_B1_status_hold_lines_and_json_entries
  - red: AssertionError: 'hold: new work waits for the tests to catch up with baseline 0000-app-baseline (since 2026-12-14; 2 of 5 scenarios have a test)' not found in [...] (1 tests, failures=3: S1, S3, B1 print no hold line; S2's JSON holds after T31)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T39 REQ-BSL-008.S1 REQ-BSL-008.B1 hold lift changes only the first open row of that baseline
  - tier: mid
  - test: tests/test_sdd.py::HoldLiftTests.test_REQ_BSL_008_S1_B1_hold_lift_changes_only_the_first_open_row_of_that_baseline
  - red: pre-existing (after T34) — cmd_hold_lift (T31) rewrites the first open row of that id only, and hold_gate (T34) skips lifted rows
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T40 REQ-BSL-008.N1 REQ-BSL-008.N2 REQ-BSL-008.N3 REQ-BSL-008.N4 a lift with empty evidence, an unknown, lifted or missing hold refuses and changes nothing
  - tier: mid
  - test: tests/test_sdd.py::HoldLiftTests.test_REQ_BSL_008_N1_N2_N3_N4_a_lift_with_empty_evidence_or_no_open_hold_refuses
  - red: AssertionError: 0 != 1 : hold on 0000-app-baseline lifted: new work may pass the plan gate (1 tests, failures=4: N1 lifts with empty evidence; N2, N3 raise TypeError, N4 FileNotFoundError)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T41 REQ-BSL-008.N6 REQ-BSL-008.N5 a lift on an invalid or unwritable record refuses
  - tier: light
  - test: tests/test_sdd.py::HoldLiftTests.test_REQ_BSL_008_N6_N5_a_lift_on_an_invalid_or_unwritable_record_refuses
  - red: AssertionError: 0 != 1 : hold on 0000-app-baseline lifted: new work may pass the plan gate (1 tests, failures=2: N6 lifts row 1 past the invalid row 2; N5 replaces the read-only record)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T42 REQ-BSL-009.S1 REQ-BSL-009.S2 REQ-BSL-009.B1 REQ-BSL-009.B3 a hold closes when every current scenario has a test; removed requirements and later scenarios
  - tier: strong
  - test: tests/test_sdd.py::HoldClosureTests.test_REQ_BSL_009_S1_S2_B1_B3_a_hold_closes_when_every_current_scenario_has_a_test
  - red: AssertionError: 'hold: closed for baseline 0000-app-baseline: every scenario has a test (sdd.py hold lift 0000-app-baseline records it)' not found in [...] (1 tests, failures=1: S2 shows a closed hold as waiting; S1, B1, B3 hold after T34)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T43 REQ-BSL-009.S3 REQ-BSL-009.N1 REQ-BSL-009.N3 archived links count; no link refuses; a deleted test reopens the hold
  - tier: mid
  - test: tests/test_sdd.py::HoldClosureTests.test_REQ_BSL_009_S3_N1_N3_archived_links_count_and_a_deleted_test_reopens_the_hold
  - red: pre-existing (after T31) — hold_states reads the archived test-links.md through read_links and recomputes the closure at each read
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T44 REQ-BSL-007.B3 REQ-BSL-009.N2 an all-tested hold shows closed; a missing archived baseline keeps the hold open
  - tier: light
  - test: tests/test_sdd.py::HoldClosureTests.test_REQ_BSL_007_B3_REQ_BSL_009_N2_an_all_tested_hold_shows_closed_and_a_missing_archive_keeps_it_open
  - red: pre-existing (after T42) — hold_states keeps a hold with no readable archive open (T31) and status prints the closed line (T42)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.5s

- [x] T45 REQ-APR-005.N8 a baseline's spec approval cannot be marked ultra
  - tier: mid
  - test: tests/test_sdd.py::BaselineApprovalTests.test_REQ_APR_005_N8_a_baselines_spec_approval_cannot_be_marked_ultra
  - red: AssertionError: 0 != 1 : specs/capabilities/sessions/spec.md: added REQ-SES-001, added REQ-SES-002 (1 tests, failures=1: a baseline's spec approval marked ultra archives it)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T46 REQ-APR-005.S1 REQ-APR-005.S2 REQ-APR-005.S3 REQ-APR-005.S4 REQ-APR-005.N1 REQ-APR-005.N2 REQ-APR-005.N3 REQ-APR-005.N4 REQ-APR-005.N5 REQ-APR-005.N6 REQ-APR-005.N7 REQ-APR-005.B1 REQ-APR-005.B2 REQ-APR-005.B3 REQ-APR-005.B4 the kept ultra approval scenarios still pass (regression, no new code)
  - tier: light
  - test: tests/test_sdd.py::UltraApproveTests
  - red: pre-existing — the kept REQ-APR-005 scenarios run on the approval code this change leaves unchanged for a change that is not a baseline
  - green: 21 passed, 0 failed, 0 errors, 0 skipped (21 tests) in 1.2s

- [x] T47 REQ-BSL-001.S1 method docs (baseline.md, SKILL.md, overview.md, format.md, ultra.md, clarify.md, approve.md, archive.md, spec-author.md, spec-critic.md), README, RELEASE_NOTES 1.9.0, version 1.9.0
  - tier: light
  - test: tests/test_sdd.py::BaselineNewTests.test_REQ_BSL_001_S1_S2_S3_initial_baseline_numbered_0000
  - red: pre-existing (after T1) — the baseline command the docs describe exists since T1; this task writes the method docs, README, release notes and version only
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s (also method/phases/baseline.md, SKILL.md, overview.md, format.md, ultra.md, clarify.md, approve.md, archive.md, spec-author.md, spec-critic.md, README, RELEASE_NOTES 1.9.0, SKILL.md version 1.9.0)

## Mutations

- M1 REQ-BSL-001.S1 skill/sdd/scripts/sdd.py
  - find: `    number = project.next_number() if last or taken else 0`
  - replace: `    number = project.next_number()`
- M2 REQ-BSL-001.B1 skill/sdd/scripts/sdd.py
  - find: `    number = project.next_number() if last or taken else 0`
  - replace: `    number = project.next_number() if last else 0`
- M3 REQ-BSL-001.N4 skill/sdd/scripts/sdd.py
  - find: `        if other["status"] not in TERMINAL and is_baseline(read_front_matter(`
  - replace: `        if False and is_baseline(read_front_matter(`
- M4 REQ-BSL-001.B3 skill/sdd/scripts/sdd.py
  - find: `        if any(r.tag is None for r in reqs):`
  - replace: `        if True:`
- M5 REQ-BSL-002.S1 skill/sdd/scripts/sdd.py
  - find: `    last = archived[-1] if archived else None`
  - replace: `    last = archived[0] if archived else None`
- M6 REQ-BSL-002.S1 skill/sdd/scripts/sdd.py
  - find: `"--diff-filter=A"`
  - replace: `"--diff-filter=M"`
- M7 REQ-BSL-002.B3 skill/sdd/scripts/sdd.py
  - find: `    paths = {p for p in changed + untracked if p and p.split("/", 1)[0] != "specs"}`
  - replace: `    paths = {p for p in changed + untracked if p}`
- M8 REQ-BSL-002.S1 skill/sdd/scripts/sdd.py
  - find: `run("ls-files", "--others", "--exclude-standard", "-z")`
  - replace: `run("ls-files", "--exclude-standard", "-z")`
- M9 REQ-BSL-002.B4 skill/sdd/scripts/sdd.py
  - find: `run("ls-files", "--others", "--exclude-standard", "-z")`
  - replace: `run("ls-files", "--others", "-z")`
- M10 REQ-BSL-002.N4 skill/sdd/scripts/sdd.py
  - find: `    except (OSError, ValueError):`
  - replace: `    except ValueError:`
- M11 REQ-BSL-003.S1 skill/sdd/scripts/sdd.py
  - find: `    if lines > cap and not is_baseline(fm):`
  - replace: `    if lines > cap:`
- M12 REQ-BSL-003.S2 skill/sdd/scripts/sdd.py
  - find: `                                                             if report.baseline else`
  - replace: `                                                             if False else`
- M13 REQ-BSL-004.N1 skill/sdd/scripts/sdd.py
  - find: `    if not findings.exists():`
  - replace: `    if False:`
- M14 REQ-BSL-004.N2 skill/sdd/scripts/sdd.py
  - find: `        if not any(line.strip() for line in lines):`
  - replace: `        if False:`
- M15 REQ-BSL-004.N2 skill/sdd/scripts/sdd.py
  - find: `            del lines[heading]`
  - replace: `            pass`
- M16 REQ-BSL-004.N5 skill/sdd/scripts/sdd.py
  - find: `            err(f"cannot read {FINDINGS}")`
  - replace: `            pass`
- M17 REQ-BSL-004.N3 skill/sdd/scripts/sdd.py
  - find: `        err('a baseline lists its gaps: add them under ## Known gaps, or "- None"')`
  - replace: `        pass`
- M18 REQ-BSL-004.B1 skill/sdd/scripts/sdd.py
  - find: `    if is_baseline(fm) and effective in UNLOCKED_STATUSES:`
  - replace: `    if effective in UNLOCKED_STATUSES:`
- M19 REQ-BSL-010.N7 skill/sdd/scripts/sdd.py
  - find: `    if not rows or rows[0] != ["Scenario", "Test"]:`
  - replace: `    if not rows:`
- M20 REQ-BSL-010.N11 skill/sdd/scripts/sdd.py
  - find: `        return {}, [f"cannot read {LINKS}"]`
  - replace: `        raise`
- M21 REQ-BSL-010.N6 skill/sdd/scripts/sdd.py
  - find: `            if not sep or not name.strip():`
  - replace: `            if False:`
- M22 REQ-BSL-010.N1 skill/sdd/scripts/sdd.py
  - find: `            elif ref not in refs:`
  - replace: `            elif False:`
- M23 REQ-BSL-010.N2 skill/sdd/scripts/sdd.py
  - find: `            elif ref in seen:`
  - replace: `            elif False:`
- M24 REQ-BSL-010.N4 skill/sdd/scripts/sdd.py
  - find: `            elif rel not in files:`
  - replace: `            elif rel not in files and rel.endswith(".py"):`
- M25 REQ-BSL-010.N5 skill/sdd/scripts/sdd.py
  - find: `            elif not all(part in files[rel] for part in name.split("::")):`
  - replace: `            elif False:`
- M26 REQ-BSL-010.N1 skill/sdd/scripts/sdd.py
  - find: `    for problem in read_links(path.parent, refs_of(reqs), files)[1]:`
  - replace: `    for problem in []:`
- M27 REQ-BSL-011.S1 skill/sdd/scripts/sdd.py
  - find: `    return len((tested_set & set(refs)) | linked), len(refs), len(linked - tested_set)`
  - replace: `    return len(tested_set & set(refs)), len(refs), len(linked - tested_set)`
- M28 REQ-BSL-011.B2 skill/sdd/scripts/sdd.py
  - find: `    return len((tested_set & set(refs)) | linked), len(refs), len(linked - tested_set)`
  - replace: `    return len((tested_set & set(refs)) | linked), len(refs), len(linked)`
- M29 REQ-BSL-011.N2 skill/sdd/scripts/sdd.py
  - find: `    return {rel: c for rel, c in project_text_files(project).items() if is_test_path(rel)}`
  - replace: `    return project_text_files(project)`
- M30 REQ-BSL-011.S2 skill/sdd/scripts/sdd.py
  - find: `        if report.baseline and change["status"] not in TERMINAL:`
  - replace: `        if change["status"] not in TERMINAL:`
- M31 REQ-BSL-005.N1 skill/sdd/scripts/sdd.py
  - find: `    if decision is None:`
  - replace: `    if False:`
- M32 REQ-BSL-005.N2 skill/sdd/scripts/sdd.py
  - find: `    if decision not in ("hold", "proceed"):`
  - replace: `    if False:`
- M33 REQ-BSL-005.N3 skill/sdd/scripts/sdd.py
  - find: `    if args.tests is not None:`
  - replace: `    if False:`
- M34 REQ-BSL-005.N5 skill/sdd/scripts/sdd.py
  - find: `    if destination.exists():  # REQ-BSL-005.N5: before anything is built`
  - replace: `    if False:`
- M35 REQ-BSL-005.N7 skill/sdd/scripts/sdd.py
  - find: `    if current is not None and current.problem:`
  - replace: `    if False:`
- M36 REQ-BSL-005.B3 skill/sdd/scripts/sdd.py
  - find: `    current = read_holds(project) if decision == "hold" else None`
  - replace: `    current = read_holds(project)`
- M37 REQ-BSL-005.S1 skill/sdd/scripts/sdd.py
  - find: `    current = read_holds(project) if decision == "hold" else None`
  - replace: `    current = read_holds(project)`
- M38 REQ-BSL-005.S1 skill/sdd/scripts/sdd.py
  - find: `            if n < m else []`
  - replace: `            if n <= m else []`
- M39 REQ-BSL-005.S4 skill/sdd/scripts/sdd.py
  - find: `            if n < m else []`
  - replace: `            if False else []`
- M40 REQ-BSL-005.B2 skill/sdd/scripts/sdd.py
  - find: `        n, m, _ = baseline_count([ref for ref in refs if ref.split("-")[1] in prefixes], found, links)`
  - replace: `        n, m, _ = baseline_count(refs, found, links)`
- M41 REQ-BSL-005.S1 skill/sdd/scripts/sdd.py
  - find: `    pending, actions, gaps, lexicon, merged = merge_plan(project, path, "baseline: recorded as observed", coverage)`
  - replace: `    pending, actions, gaps, lexicon, merged = merge_plan(project, path, None, coverage)`
- M42 REQ-BSL-005.S2 skill/sdd/scripts/sdd.py
  - find: `            write_atomic(holds, record)`
  - replace: `            pass`
- M43 REQ-BSL-005.S1 skill/sdd/scripts/sdd.py
  - find: `    main = with_approval(path.read_text(), "spec", f"{evidence} · tests: {decision}")`
  - replace: `    main = with_approval(path.read_text(), "spec", evidence)`
- M44 REQ-BSL-007.B1 skill/sdd/scripts/sdd.py
  - find: `rows = [row for row in record.rows if row["status"] == "open"]`
  - replace: `rows = list(record.rows)`
- M45 REQ-BSL-009.B1 skill/sdd/scripts/sdd.py
  - find: `r.tag in (None, "MODIFIED") and r.id in living`
  - replace: `r.tag in (None, "MODIFIED") and (r.id in living or living.setdefault(r.id, [s["id"] for s in r.scenarios]))`
- M46 REQ-BSL-009.B3 skill/sdd/scripts/sdd.py
  - find: `                    for sid in living[r.id]]`
  - replace: `                    for sid in [s["id"] for s in r.scenarios]]`
- M47 REQ-BSL-009.S3 skill/sdd/scripts/sdd.py
  - find: `        links = read_links(folder, refs, files)[0] if text is not None else {}`
  - replace: `        links = {}`
- M48 REQ-BSL-009.N2 skill/sdd/scripts/sdd.py
  - find: `"closed": text is not None and n == m,`
  - replace: `"closed": n == m,`
- M49 REQ-BSL-009.S1 skill/sdd/scripts/sdd.py
  - find: `"closed": text is not None and n == m,`
  - replace: `"closed": False,`
- M50 REQ-BSL-006.N4 skill/sdd/scripts/sdd.py
  - find: `    if record.problem:  # REQ-BSL-006.N4: fail closed`
  - replace: `    if False:`
- M51 REQ-BSL-006.N1 skill/sdd/scripts/sdd.py
  - find: `for state in hold_states(project, record) if not state["closed"]]`
  - replace: `for state in hold_states(project, record) if False]`
- M52 REQ-BSL-006.B3 skill/sdd/scripts/sdd.py
  - find: `{', '.join(waiting)} (sdd.py`
  - replace: `{waiting[0]} (sdd.py`
- M53 REQ-BSL-006.B2 skill/sdd/scripts/sdd.py
  - find: `        if fm.get("type", "feature") == "feature":  # REQ-BSL-006`
  - replace: `        if True:`
- M54 REQ-BSL-006.N2 skill/sdd/scripts/sdd.py
  - find: `        if fm.get("type", "feature") == "feature":  # REQ-BSL-006`
  - replace: `        if False:`
- M55 REQ-BSL-009.S2 skill/sdd/scripts/sdd.py
  - find: `        if hold["closed"]:`
  - replace: `        if False:`
- M56 REQ-BSL-007.S1 skill/sdd/scripts/sdd.py
  - find: `    for hold in data["holds"]:`
  - replace: `    for hold in []:`
- M57 REQ-BSL-013.N1 skill/sdd/scripts/sdd.py
  - find: `        print(f"holds: {holds.problem}")`
  - replace: `        pass`
- M58 REQ-BSL-007.S2 skill/sdd/scripts/sdd.py
  - find: `    data["holds"] = hold_states(project, holds)`
  - replace: `    data["holds"] = []`
- M59 REQ-BSL-008.N1 skill/sdd/scripts/sdd.py
  - find: `        raise SddError("hold lift needs --evidence: the operator's words and where they were given")`
  - replace: `        pass`
- M60 REQ-BSL-008.N6 skill/sdd/scripts/sdd.py
  - find: `    if record.problem:  # REQ-BSL-008.N6; no record has no row, so no open hold`
  - replace: `    if False:`
- M61 REQ-BSL-008.N2 skill/sdd/scripts/sdd.py
  - find: `    if row is None:`
  - replace: `    if False:`
- M62 REQ-BSL-008.N5 skill/sdd/scripts/sdd.py
  - find: `    if not (writable(path) and writable(path.parent)):`
  - replace: `    if False:`
- M63 REQ-BSL-008.N3 skill/sdd/scripts/sdd.py
  - find: `r["baseline"] == args.baseline and r["status"] == "open"`
  - replace: `r["baseline"] == args.baseline`
- M64 REQ-BSL-008.S1 skill/sdd/scripts/sdd.py
  - find: `row["evidence"], today(),`
  - replace: `row["evidence"], "",`
- M65 REQ-BSL-013.S2 skill/sdd/scripts/sdd.py
  - find: `"lifted", row["since"]`
  - replace: `"open", row["since"]`
- M66 REQ-APR-005.N8 skill/sdd/scripts/sdd.py
  - find: `    if args.ultra:  # REQ-APR-005.N8`
  - replace: `    if False:`
