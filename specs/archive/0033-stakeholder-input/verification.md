<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-04 · Verifier: subagent (strong)
- Tests: `python3 -m tests.junit_run tests.test_sdd` (`sdd.py test full`, pinned 1.6.0 tool) → result: 914 passed, 0 failed, 0 errors, 0 skipped (914 tests) in 66.8s
- Check: `sdd.py check --stage verify` → 6 errors before the gap tasks: no test names REQ-STK-001.S2, REQ-STK-002.B3, REQ-STK-003.B1, REQ-STK-003.B3, REQ-STK-004.B3, REQ-STK-004.B4 (→ F1); 38 warnings, all `pre-existing` red lines (reviewed under Red evidence)
- Replay: `sdd.py replay --base HEAD` → replay: 88 confirmed, 7 mismatch, 0 skipped (T51, T68, T83, T88, T89, T94, T95 → F2)
- Mutate: `sdd.py mutate` → mutate: 88 caught, 0 survived or invalid
- Red evidence: every red line that is not `pre-existing` is an assertion or error about the missing behavior. The 31 `pre-existing (after T<n>)` claims hold (replay confirms them in the working tree). The 7 claims without `(after T<n>)` are unsound as written: their tests fail at the base → F2.
- Coverage: not available (no coverage.py or pytest-cov installed). Read by hand: every new `except`/error branch of the stakeholders code is exercised (REQ-STK-001.N6, REQ-STK-003.N1, N12, N14, N18, N19) except `except (UnicodeDecodeError, SddError)` in check_stakeholders, which is reachable (a stored return overwritten with non-UTF-8 bytes) and so a missing case of REQ-STK-004.N12 → F6
- Method text (project rule 1), reviewed against design.md "Method changes" and the operator's words in proposal.md: templates/stakeholder-interview.md is generic (one file for every stakeholder, no role or topic per stakeholder), self-contained (no SDD command, no other source), forbids invented answers and never asks for or writes names, emails, phone numbers, paths, code or secrets, and ends with the exact return layout (`# Stakeholder return`, `Change: {{id}}`, `Stakeholder: <label>`, blank, `## Points`, `- P<n> <text>`), which matches read_return and format.md. method/stakeholders.md carries every must-never: no point dropped (every point a row; every non-point line of a return shown), no conflict merged without the product owner (`conflict` until they decide; drift only once they agree), the intent approved only by the product owner, the product owner reading the whole emailed file; drift as new drafts (`SDD new` then `SDD use` at once); moving on without every reply (the no-reply line); returns never edited or deleted. Pointers in propose, quick, interview, SKILL, format, overview, ultra, approve and amend agree with the design. Findings F3 to F5 below.
- Release figures: 9 requirements (6 new, 3 modified), 133 scenarios (16 happy, 87 negative, 30 boundary), 95 tasks, 914 tests, sdd.py 4,461 lines ("about 4,500"), 19 top-level commands: all match the real counts at the time of this verification. The task count becomes 101 with T96-T101 (RELEASE_NOTES.md must follow).

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-STK-001.S1 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change | pass | yes |
| REQ-STK-001.N9 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_001_N9_an_uncovered_interview_with_a_private_detail_prints_both_and_the_first_error | pass | yes |
| REQ-STK-001.N10 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N10_a_defect_change_at_spec_approved_gets_the_status_error | pass | yes |
| REQ-STK-001.S2 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change | pass | weak: asserted inside the grouped test, but no test names REQ-STK-001.S2 (check error) → F1 |
| REQ-STK-001.N1 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N1_an_intent_holding_only_the_template_comment_is_refused | pass | yes |
| REQ-STK-001.N2 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N2_a_scope_holding_only_the_template_comment_is_refused | pass | yes |
| REQ-STK-001.N7 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N7_an_uncovered_interview_is_refused_with_its_topic_line | pass | yes |
| REQ-STK-001.N8 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N8_a_change_with_no_topics_section_is_refused | pass | yes |
| REQ-STK-001.N3 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N3_a_round_after_approve_intent_is_refused | pass | yes |
| REQ-STK-001.N4 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N4_a_feature_change_at_spec_approved_gets_the_status_error | pass | yes |
| REQ-STK-001.N5 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N5_a_defect_draft_is_refused | pass | yes |
| REQ-STK-001.N6 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_N6_a_read_only_change_folder_gives_the_write_error | pass | yes |
| REQ-STK-001.S3 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_S3_a_second_run_rewrites_the_file_from_the_current_scope | pass | yes |
| REQ-STK-001.S4 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_S4_an_interview_at_clarifying_keeps_the_status | pass | yes |
| REQ-STK-001.B1 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B1_sources_and_the_stakeholders_answer_never_reach_the_file | pass | yes |
| REQ-STK-001.B2 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B2_no_terms_section_and_nothing_else_of_the_change_is_carried | pass | yes |
| REQ-STK-001.B3 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B3_an_html_comment_in_the_intent_is_not_carried | pass | yes |
| REQ-STK-001.B4 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B4_an_open_marker_in_the_scope_is_carried_and_does_not_refuse | pass | yes |
| REQ-STK-002.N1 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N1_a_path_in_the_scope_is_refused | pass | yes |
| REQ-STK-002.N2 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N2_a_home_folder_path_in_the_intent_is_refused | pass | yes |
| REQ-STK-002.N3 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N3_a_drive_path_in_a_topic_answer_is_refused | pass | yes |
| REQ-STK-002.N4 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N4_an_email_address_in_a_topic_answer_is_refused | pass | yes |
| REQ-STK-002.N5 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N5_a_fenced_code_block_in_the_intent_is_refused | pass | yes |
| REQ-STK-002.N7 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N7_etc_hosts_in_the_scope_is_refused | pass | yes |
| REQ-STK-002.N8 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N8_a_path_in_backticks_is_refused_without_the_backticks | pass | yes |
| REQ-STK-002.N6 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N6_a_refused_second_run_leaves_the_first_file_unchanged | pass | yes |
| REQ-STK-002.B1 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass | pass | yes |
| REQ-STK-002.B2 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B2_two_findings_in_one_scope_print_two_lines_and_one_error | pass | yes |
| REQ-STK-002.B4 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B4_a_two_segment_product_route_is_refused_like_a_path | pass | yes |
| REQ-STK-002.B3 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass | pass | weak: asserted inside the grouped test, but no test names REQ-STK-002.B3 (check error) → F1 |
| REQ-STK-003.S1 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint | pass | yes |
| REQ-STK-003.S2 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S2_a_second_return_is_stored_beside_the_first | pass | yes |
| REQ-STK-003.S3 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S3_a_return_stored_after_the_intent_approval_leaves_the_row_and_fails_check | pass | yes |
| REQ-STK-003.N1 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N1_a_missing_return_file_cannot_be_read | pass | yes |
| REQ-STK-003.N2 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N2_a_return_naming_another_change_is_refused | pass | yes |
| REQ-STK-003.N13 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N13_a_return_with_no_change_line_is_refused | pass | yes |
| REQ-STK-003.N3 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N3_a_return_with_no_stakeholder_line_is_refused | pass | yes |
| REQ-STK-003.N4 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N4_a_label_with_capitals_and_a_space_is_refused | pass | yes |
| REQ-STK-003.N5 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N5_a_return_with_no_point_line_is_refused | pass | yes |
| REQ-STK-003.N6 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N6_a_return_listing_p1_twice_is_refused | pass | yes |
| REQ-STK-003.N7 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N7_a_binary_file_is_refused_as_not_text | pass | yes |
| REQ-STK-003.N14 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N14_a_latin_1_byte_is_refused_as_not_text | pass | yes |
| REQ-STK-003.N15 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N15_a_near_point_with_a_colon_is_refused | pass | yes |
| REQ-STK-003.N16 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N16_a_near_point_with_a_star_and_lowercase_is_refused | pass | yes |
| REQ-STK-003.N8 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N8_a_different_return_under_a_stored_label_is_refused | pass | yes |
| REQ-STK-003.N9 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N9_no_interview_file_asks_for_it_first | pass | yes |
| REQ-STK-003.N11 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N11_a_return_at_spec_approved_is_refused_with_the_status_error | pass | yes |
| REQ-STK-003.N17 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N17_a_hand_put_return_file_is_refused_and_never_overwritten | pass | yes |
| REQ-STK-003.N18 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N18_a_read_only_stakeholders_folder_gives_the_write_error | pass | yes |
| REQ-STK-003.N19 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N19_a_read_only_main_file_leaves_no_copy_behind | pass | yes |
| REQ-STK-003.N12 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N12_a_folder_given_as_the_return_file_cannot_be_read | pass | yes |
| REQ-STK-003.B1 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint | pass | weak: asserted inside the grouped test, but no test names REQ-STK-003.B1 (check error) → F1 |
| REQ-STK-003.B2 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_B2_a_41_character_label_is_refused | pass | yes |
| REQ-STK-003.B3 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint | pass | weak: asserted inside the grouped test, but no test names REQ-STK-003.B3 (check error) → F1 |
| REQ-STK-003.B4 | tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_B4_the_same_file_again_is_reported_as_already_stored | pass | yes |
| REQ-STK-004.S1 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes | pass | yes |
| REQ-STK-004.N1 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N1_a_stored_point_with_no_row_is_reported | pass | yes |
| REQ-STK-004.N2 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N2_a_conflict_row_is_an_open_conflict | pass | yes |
| REQ-STK-004.N3 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N3_a_drift_change_that_does_not_exist_is_reported | pass | yes |
| REQ-STK-004.N13 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N13_a_drift_naming_the_change_itself_is_reported | pass | yes |
| REQ-STK-004.N4 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N4_a_row_naming_no_stored_point_is_reported | pass | yes |
| REQ-STK-004.N5 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N5_two_rows_for_one_point_are_reported | pass | yes |
| REQ-STK-004.N14 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N14_a_row_with_no_input_text_is_reported | pass | yes |
| REQ-STK-004.N6 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N6_an_unknown_disposition_is_reported | pass | yes |
| REQ-STK-004.N7 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N7_decided_with_no_decision_is_reported | pass | yes |
| REQ-STK-004.N8 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N8_a_missing_section_is_reported | pass | yes |
| REQ-STK-004.N9 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N9_a_table_without_the_header_is_reported | pass | yes |
| REQ-STK-004.N11 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N11_a_deleted_return_is_one_error | pass | yes |
| REQ-STK-004.N12 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N12_an_edited_return_fails_its_fingerprint | pass | yes |
| REQ-STK-004.N10 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N10_a_missing_row_is_reported_after_the_spec_gate | pass | yes |
| REQ-STK-004.S2 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S2_an_archived_drift_change_is_found | pass | yes |
| REQ-STK-004.B1 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_B1_no_stakeholders_folder_and_no_section_is_not_checked | pass | yes |
| REQ-STK-004.B2 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_B2_an_interview_with_no_return_is_not_checked | pass | yes |
| REQ-STK-004.B3 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes | pass | weak: asserted inside the grouped test, but no test names REQ-STK-004.B3 (check error) → F1 |
| REQ-STK-004.B4 | tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes | pass | weak: asserted inside the grouped test, but no test names REQ-STK-004.B4 (check error) → F1 |
| REQ-STK-005.N1 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N1_an_open_conflict_refuses_the_intent_approval | pass | yes |
| REQ-STK-005.N2 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N2_a_stored_point_with_no_row_refuses_the_intent_approval | pass | yes |
| REQ-STK-005.N3 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N3_a_missing_section_refuses_the_intent_approval | pass | yes |
| REQ-STK-005.N4 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N4_a_deleted_stored_return_refuses_the_intent_approval | pass | yes |
| REQ-STK-005.N5 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N5_an_uncovered_interview_gives_the_interview_refusal_first | pass | yes |
| REQ-STK-005.B1 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B1_a_reconciled_change_is_approved_and_its_table_locked | pass | yes |
| REQ-STK-005.B2 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B2_an_interview_with_no_return_is_approved | pass | yes |
| REQ-STK-005.B3 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B3_no_stakeholders_folder_is_approved | pass | yes |
| REQ-STK-006.N1 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N1_a_round_with_no_intent_row_refuses_the_spec_gate | pass | yes |
| REQ-STK-006.N2 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N2_a_round_with_no_intent_row_refuses_the_mini_plan_gate | pass | yes |
| REQ-STK-006.N3 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N3_a_recorded_return_refuses_the_gate_with_the_interview_deleted | pass | yes |
| REQ-STK-006.N4 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N4_the_ultra_intent_error_comes_first | pass | yes |
| REQ-STK-006.S1 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_S1_the_spec_gate_passes_after_the_intent_approval | pass | yes |
| REQ-STK-006.B1 | tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_B1_no_round_and_no_intent_row_passes_the_spec_gate | pass | yes |
| REQ-APR-008.S1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.S2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status (subTest) | pass | yes |
| REQ-APR-008.S3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S3_approve_intent_on_a_defect_checks_its_fields_not_its_topics | pass | yes |
| REQ-APR-008.S4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status (subTest) | pass | yes |
| REQ-APR-008.N1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N1_empty_evidence_is_refused_and_the_file_is_unchanged | pass | yes |
| REQ-APR-008.N2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N2_an_uncovered_interview_is_refused_with_the_topic_line | pass | yes |
| REQ-APR-008.N3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N3_an_open_marker_in_the_scope_is_refused | pass | yes |
| REQ-APR-008.N4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N4_an_intent_with_only_the_template_comment_is_refused | pass | yes |
| REQ-APR-008.N8 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N8_an_intent_with_only_the_template_comment_in_the_scope_is_refused | pass | yes |
| REQ-APR-008.N5 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N5_a_defect_with_an_empty_field_is_refused_with_the_defect_line | pass | yes |
| REQ-APR-008.N6 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N6_a_change_past_clarifying_is_refused | pass | yes |
| REQ-APR-008.N7 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N7_a_second_intent_approval_is_refused | pass | yes |
| REQ-APR-008.N9 | tests/test_sdd.py::StakeholderIntentTests.test_REQ_APR_008_N9_a_return_with_no_stakeholder_input_section_is_not_reconciled | pass | yes |
| REQ-APR-008.B1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B1_a_marker_outside_the_intent_does_not_block_it | pass | yes |
| REQ-APR-008.B2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B2_an_unknown_topic_is_a_warning_not_a_refusal | pass | yes |
| REQ-APR-009.S1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S1_requirements_and_design_edits_raise_no_lock_error | pass | yes |
| REQ-APR-009.S2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S2_approve_amend_relocks_the_intent_of_an_open_change | pass | yes |
| REQ-APR-009.S3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S3_after_the_amendment_the_spec_gate_approves | pass | yes |
| REQ-APR-009.S4 | tests/test_sdd.py::StakeholderLockTests.test_REQ_APR_009_S4_a_late_return_reconciled_through_an_amendment_relocks_the_intent | pass | yes |
| REQ-APR-009.N1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N1_an_edited_intent_word_is_the_lock_error | pass | yes |
| REQ-APR-009.N2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N2_the_lock_covers_an_edited_topics_answer | pass | yes |
| REQ-APR-009.N3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N3_the_lock_covers_a_terms_row_added | pass | yes |
| REQ-APR-009.N4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N4_approve_spec_refuses_an_edited_intent | pass | yes |
| REQ-APR-009.N5 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N5_approve_amend_without_a_logged_amendment_is_refused | pass | yes |
| REQ-APR-009.N6 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N6_approve_amend_with_the_intent_unedited_has_nothing_to_amend | pass | yes |
| REQ-APR-009.N7 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N7_approve_amend_on_a_draft_with_no_intent_row_keeps_the_amendable_refusal | pass | yes |
| REQ-APR-009.N8 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N8_the_lock_covers_a_defect_symptom | pass | yes |
| REQ-APR-009.N9 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N9_the_lock_covers_a_mini_intent | pass | yes |
| REQ-APR-009.N10 | tests/test_sdd.py::StakeholderLockTests.test_REQ_APR_009_N10_a_changed_disposition_is_the_intent_lock_error | pass | yes |
| REQ-APR-009.N11 | tests/test_sdd.py::StakeholderLockTests.test_REQ_APR_009_N11_a_drift_row_changed_to_merged_is_the_intent_lock_error | pass | yes |
| REQ-APR-009.B1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B1_filling_in_the_root_cause_raises_no_lock_error | pass | yes |
| REQ-APR-009.B2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B2_a_rewrapped_scope_line_and_a_comment_raise_no_lock_error | pass | yes |
| REQ-APR-009.B3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B3_after_approve_spec_an_edited_scope_shows_only_the_spec_lock | pass | yes |
| REQ-APR-009.B4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B4_an_edit_undone_exactly_raises_no_lock_error | pass | yes |
| REQ-APR-009.B5 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B5_a_160_intent_lock_without_stakeholder_input_holds | pass | yes |
| REQ-PRP-002.S1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S1_S2_topics_and_terms_edits_are_spec_changes | pass | yes |
| REQ-PRP-002.S2 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S1_S2_topics_and_terms_edits_are_spec_changes (subTest) | pass | yes |
| REQ-PRP-002.S4 | tests/test_sdd.py::StakeholderLockTests.test_REQ_PRP_002_S4_an_edited_decision_after_the_spec_gate_is_the_spec_lock_error | pass | yes |
| REQ-PRP-002.N1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_N1_a_planned_mini_topics_row_added_is_a_spec_change | pass | yes |
| REQ-PRP-002.N2 | tests/test_sdd.py::StakeholderLockTests.test_REQ_PRP_002_N2_a_row_deleted_from_a_planned_mini_is_the_spec_lock_error | pass | yes |
| REQ-PRP-002.S3 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S3_a_121_lock_without_topics_or_terms_holds | pass | yes |
| REQ-PRP-002.B1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B1_spacing_inside_a_topics_row_keeps_the_lock | pass | yes |
| REQ-PRP-002.B2 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B2_a_comment_only_terms_heading_keeps_a_121_lock | pass | yes |
| REQ-PRP-002.B3 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B3_a_160_spec_lock_without_stakeholder_input_holds | pass | yes |

Findings:
- F1 (untested by name) REQ-STK-001.S2, REQ-STK-002.B3, REQ-STK-003.B1, REQ-STK-003.B3, REQ-STK-004.B3, REQ-STK-004.B4: each is asserted inside a grouped test (test_REQ_STK_001_S1_S2_…, test_REQ_STK_002_B1_B3_…, test_REQ_STK_003_S1_B1_B3_…, test_REQ_STK_004_S1_B3_B4_…) but no test text names the scenario ID, so `check --stage verify` fails with 6 errors. The implement-time "check OK" did not show it. → tasks T96-T99 (label each part with `self.subTest("REQ-…")`, the convention REQ-APR-008.S1_S2_S4 uses, or split the tests).
- F2 (replay mismatch) T51, T68, T83, T88, T89, T94, T95: their red lines say `pre-existing` with no `(after T<n>)`, so replay runs them at the base, where they fail: the `stakeholders` command does not exist there, and IntentLockTests and TopicsLockTests now hold new tests with the new lock texts. The claims are true only after earlier tasks. → task T100 (add `(after T<n>)` to each red line; replay to 0 mismatch).
- F3 (spec gap, scope) REQ-STK-003 and the Known gaps line "A return that arrives after the spec gate is refused and not stored": Scope says "Each stakeholder's return file preserved with the change" and the operator answered "Their individual input files must be preserved". A return that comes back after the spec gate is kept nowhere (method/stakeholders.md, "Late returns", only says to read it). The narrowing came from the Critic's Q2, answered in ultra with the recommended option, not by the operator. → for the operator: A) amend: `stakeholders return` also stores a return while the change is planned, implementing or verifying (its rows then need an amendment, as the spec lock already forces), or B) accept the known gap, and method/stakeholders.md tells the product owner where to keep the file (for example, with the drift draft or the amendment).
- F4 (method rule gap) method/phases/quick.md: a `mini` change writes its Requirements and Known gaps in step 4, and the stakeholder round runs in step 5, after them. Nothing says to update the Requirements to the reconciled intent, so a merged or decided point can be missing from the spec that the plan gate locks (must-never: no stakeholder point silently dropped). → method text: in quick.md step 5 (and method/stakeholders.md "When"), after the reconciliation, update Requirements and Known gaps to the reconciled Intent and Scope and rerun `SDD check --stage spec` before the intent approval; or run the round before writing Requirements.
- F5 (wrong fact) design.md Contracts "stakeholder_returns" and method/format.md say the front matter reads `<label>=<fingerprint>, <label>=<fingerprint>` (a comma and a space); sdd.py writes `finance=…,support=…` with no space (cmd_stakeholders_return joins with ","). → fix the two texts to the written form (no behavior change), or join with ", " in sdd.py (the reader already trims).
- F6 (weak test) REQ-STK-004.N12: the branch that turns a stored return no longer readable as UTF-8 into the "changed since it was stored" error (`except (UnicodeDecodeError, SddError)` in check_stakeholders) has no test and no mutation entry (rule 4); removing it gives a traceback in check and in every gate, and the suite stays green. → task T101.

Notes (not findings):
- The template does not say what to write when a stakeholder has no input at all; a return with no point is refused (REQ-STK-003.N5), so a chat may invent a point or produce a file that cannot be loaded. Suggest one line: "If they have nothing to add, write one point in their words, such as `- P1 No change needed from our side`."
- `SDD next` is unchanged (design): after a round with no intent row it still lists `specify` and `gate: spec`, and `approve spec` then refuses (REQ-STK-006). The refusal names the fix, so nothing is lost; a later change could make `next` name the intent approval.
- `stakeholders return` given the same file again reports "already stored, unchanged" even when the stored copy was deleted; check then reports the missing return (REQ-STK-004.N11), so nothing is silently lost.
- Decisions settled in the run (design.md, "Decisions settled without the operator", and the method writer's decisions in the execution log) are listed for the findings report; none conflicts with the spec.

Verdict: GAPS — 6 findings (F1, F2, F6 → tasks T96-T101; F3 awaiting the operator; F4, F5 method and design text to fix)

### Round 2

- Date: 2026-12-04 · Verifier: subagent (strong)
- Tests: `python3 -m tests.junit_run tests.test_sdd` (`sdd.py test full`, pinned 1.6.0 tool) → result: 915 passed, 0 failed, 0 errors, 0 skipped (915 tests) in 68.3s
- Check: `sdd.py check --stage verify` → result: OK (0 errors; 43 warnings: the size cap, 549 lines > 400, and 42 `pre-existing` red lines, reviewed under Red evidence)
- Replay: `sdd.py replay --base HEAD` → replay: 101 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 89 caught, 0 survived or invalid
- Red evidence: every red line that is not `pre-existing` is an assertion or error about the missing behavior. Every `pre-existing` line now carries `(after T<n>)`, and replay confirms each in the working tree. T96-T99 (subTest labels only) and T101 (the except clause existed since T64; M89, the clause narrowed to `SddError`, is caught by its test) are sound. T100 is evidence only: its test line reuses T51's test, and its real proof is the replay line above.
- Coverage: not available (no coverage.py or pytest-cov installed). Read by hand: every error branch of the stakeholders code now has a scenario test, `except (UnicodeDecodeError, SddError)` in check_stakeholders included (T101).
- Round-1 fixes: F1 fixed (T96-T99: each part of the four grouped tests runs under `self.subTest("REQ-…")` naming its scenario; check reports no unnamed scenario). F2 fixed (T100: replay 101 confirmed, 0 mismatch). F6 fixed (T101 and M89). F4 fixed in method text: quick.md step 5 and method/stakeholders.md "When" have a `mini` change update its Requirements and Known gaps to the reconciled Intent and Scope and rerun `SDD check --stage spec` before the intent approval. F5 fixed: design.md Contracts and format.md now show `<label>=<fingerprint>,<label>=<fingerprint>`, a comma with no space, as sdd.py writes it. The round-1 note on a stakeholder with no input is taken up in the template (one agreed point "- P1 No change needed from our side", never an invented one). F3 is unchanged and stays open for the operator (below).
- Code, read in full against design.md: round_refusal (status, intent row, type, in the order the spec gives), interview_parts, private_findings, read_return, cmd_stakeholders_return (writable check before any write, the copy removed on a failed front matter write), check_stakeholders (the errors in the Contracts order; rows of a missing or changed return skipped), intent_problems (the stakeholder refusal after every REQ-APR-008 refusal), require_intent_for_round (after require_intent_for_ultra, spec gate and the mini plan gate only), OPTIONAL_LOCKED and both lock messages. No conflict with the spec or the design.
- Method text (project rule 1), against design.md "Method changes" and the operator's words in proposal.md: templates/stakeholder-interview.md is one generic interview (no role or topic per stakeholder), self-contained, never invents an answer, keeps personal details, paths, links, code and secrets out, and ends with the return layout that read_return and format.md describe. method/stakeholders.md carries every must-never (no point dropped, no conflict merged without the product owner, the intent approved only by the product owner, the whole emailed file read by the product owner, returns never edited), drift as new drafts (`SDD new` then `SDD use` at once), moving on without every reply (the "Stakeholder round:" line in the Intent) and the late-return paths. The pointers in propose (step 6, approval renumbered 7), quick, interview, SKILL, format, overview, ultra, approve and amend agree with it and with the code.
- Release figures: 9 requirements (6 new, 3 modified), 133 scenarios, 101 tasks, 89 mutations, 915 tests, sdd.py 4,461 lines ("about 4,500"), 19 top-level commands (18 at HEAD plus `stakeholders`), SKILL.md version 1.7.0: README and RELEASE_NOTES.md match the real counts.

| Requirement | Scenarios | Tests | Result | Then fully asserted |
| --- | --- | --- | --- | --- |
| REQ-STK-001 | S1-S4, N1-N10, B1-B4 (18) | StakeholderInterviewTests, StakeholderInterviewWriteTests, StakeholderPrivateTests (N9) | pass | yes (S2 now under subTest "REQ-STK-001.S2") |
| REQ-STK-002 | N1-N8, B1-B4 (12) | StakeholderPrivateTests | pass | yes (B1, B3 now under their own subTests) |
| REQ-STK-003 | S1-S3, N1-N19, B1-B4 (26) | StakeholderReturnTests | pass | yes (B1 and B3 now under subTest "REQ-STK-003.B1 REQ-STK-003.B3") |
| REQ-STK-004 | S1, S2, N1-N14, B1-B4 (20) | StakeholderCheckTests (N12 twice: an edited return, and one no longer UTF-8) | pass | yes (B3, B4 now under their own subTests) |
| REQ-STK-005 | N1-N5, B1-B3 (8) | StakeholderIntentTests | pass | yes |
| REQ-STK-006 | S1, N1-N4, B1 (6) | StakeholderGateTests | pass | yes |
| REQ-APR-008 | S1-S4, N1-N9, B1, B2 (15) | IntentApproveTests, StakeholderIntentTests (N9) | pass | yes |
| REQ-APR-009 | S1-S4, N1-N11, B1-B5 (20) | IntentLockTests, StakeholderLockTests (S4, N10, N11) | pass | yes |
| REQ-PRP-002 | S1-S4, N1, N2, B1-B3 (9) | TopicsLockTests, StakeholderLockTests (S4, N2) | pass | yes |

The per-scenario test names are those of round 1, with the six formerly weak rows now named by their subTests; all 133 scenarios are `yes`.

Findings:
- F3 (spec gap, scope; carried from round 1, held for the operator) REQ-STK-003 and the Known gaps line "A return that arrives after the spec gate is refused and not stored by sdd.py": Scope says "Each stakeholder's return file preserved with the change" and the operator answered "Their individual input files must be preserved", but a return that comes back after the spec gate (plan gate for a `mini`) is kept nowhere; method/stakeholders.md, "Late returns", only says to read it with the product owner. The narrowing came from the Critic's Q2, answered in ultra with the recommended option, not by the operator. → for the operator: A) amend: `stakeholders return` also stores a return while the change is planned, implementing or verifying (its rows then need an amendment, which the spec lock already forces), with scenarios and tasks; or B) accept the known gap, and method/stakeholders.md tells the product owner where to keep the file (for example in the drift draft's folder or with the amendment).

Notes (not findings):
- `stakeholders return` given the same file again reports "already stored, unchanged" even when the stored copy was deleted; check then reports the missing return (REQ-STK-004.N11), so nothing is lost silently. (Carried from round 1.)
- A disposition such as "conflict: waiting on finance" is reported as an unknown disposition, not as an open conflict; it is refused either way.
- method/phases/approve.md points to "method/stakeholders.md, step 5", which is the section "5. The updated intent and its approval".
- `SDD next` is unchanged (design): after a round with no intent row it still lists `gate: spec`, which `approve spec` then refuses with a message naming the fix. (Carried from round 1.)
- The SKILL.md `description` does not name the stakeholder round; it is reached through `propose` and the phase table row.

Verdict: GAPS — 1 open finding, F3 (spec gap), held for the operator's decision at the findings discussion; no gap left for a task, every scenario yes

### Round 3

- Date: 2026-12-06 · Verifier: subagent (strong) · after amendment A1 (the stakeholder returns cut-off: REQ-STK-007, the closed refusals, the open-round refusal, the late-return path removed)
- Tests: `python3 -m tests.junit_run tests.test_sdd` (`sdd.py test full`) → result: 924 passed, 0 failed, 0 errors, 0 skipped (924 tests) in 60.1s; rerun after the release-file edits: 924 passed, 0 failed, 0 errors, 0 skipped (924 tests) in 61.6s
- Check: `sdd.py check --stage verify` → result: OK (0 errors; 37 warnings: the size cap, 646 lines > 400, and 36 `pre-existing` red lines, reviewed under Red evidence); same result after the release-file edits
- Replay: `sdd.py replay --base HEAD` → replay: 110 confirmed, 0 mismatch, 0 skipped (110 tasks: T1-T112 without T91, T92, removed by A1)
- Mutate: `sdd.py mutate` → mutate: 102 caught, 0 survived or invalid (M90-M102 cover the new rules: the close row and its output, each close refusal in order, the second close, the closed refusals of return (N20, N21) and interview (N11), the open-round refusal (N6, N7, N8) and B2)
- Red evidence: T102-T107 and T109-T111 are assertion failures about the missing close behavior; T108 (after T107) and T112 (after T110) are sound pre-existing claims. The 14 reopened tasks (T65, T69, T70, T73, T74, T76-T83, T89) record the red seen at HEAD, `('stakeholders', 'interview') failed (2)`, because replay accepts `(after T<n>)` only for an earlier task and the close command comes from T102, listed after them → F7.
- Coverage: not available (no coverage.py or pytest-cov installed). Read by hand: every branch of cmd_stakeholders_close is exercised (empty evidence N1, status N3, no interview N2, already closed S2, the row S1 and B1) except the type refusal, shared with the interview through round_refusal and tested there (REQ-STK-001.N5); a defect change cannot get an interview file through sdd.py. The closed branches of return and interview and the open-round branch of intent_problems are tested (N20, N21, N11, N6-N8).
- Code against the A1 text: round_refusal (status, intent row, type) then the close for `stakeholders interview` (REQ-STK-001: "status, intent row, type, close"); for `stakeholders return`, status and type, the interview file, then the close before the file is read (REQ-STK-003: "checked after the interview file", "reading no file"); `stakeholders close` checks the evidence, then status and type, then the interview file, then the already-closed case (REQ-STK-007, in that order); intent_problems appends the open-round error after every REQ-APR-008 refusal and checks the reconciliation only when the round is closed (REQ-STK-005). Every message matches the spec text exactly. The "returns closed" row is read as an exact gate cell (approvals()).
- Method text: no mention of a late return through an amendment is left in skill/sdd or README.md (searched across line breaks); the one left in RELEASE_NOTES.md (lines 79-80) is removed in this round. method/stakeholders.md, "The cut-off" (section 2): wait while the returns come in, close with `SDD stakeholders close --evidence "<their words>"` when the product owner says every return is in and to start the reconciliation, then reconcile (section 3); a file after the close is not stored and its content can only start a new draft (`SDD new`, then at once `SDD use`); never close without the product owner's word. Section 4 makes moving on without every reply the cut-off. format.md ("The cut-off"), propose.md step 6, approve.md, SKILL.md (phase table and the paragraph on the round), overview.md (the command table) and sdd.py's usage name the close and agree with the code.
- Release figures (from the spec-delta, `check`, the suite, `--help` and `wc -l`): 10 requirements (7 new, 3 modified), 143 scenarios (16 happy, 31 boundary, 51 state, 41 validation, 4 dependency), 110 tasks, 102 mutations, 924 tests, sdd.py 4,504 lines ("about 4,500"), 19 top-level commands (`close` is a subcommand of `stakeholders`), SKILL.md version 1.7.0. Edited in this round: RELEASE_NOTES.md 1.7.0 (10 requirements (7 new, 3 modified), 143 scenarios, 110 tasks, 924 tests; the close described, with the closed refusals of return and interview and the open-round refusal of approve intent; the cut-off in the method entry; "late returns through an amendment" removed) and README.md (924 tests; the close in the stakeholder paragraph; `stakeholders interview|return <file>|close` in the command list). SKILL.md needed no change.
- Round-2 finding F3 is closed by amendment A1 (operator ruling, approved 2026-12-06): a return after the cut-off is refused and its content starts a new draft, so no late return is kept half-way; the Scope names the cut-off.

| Requirement | Scenarios | Tests | Result | Then fully asserted |
| --- | --- | --- | --- | --- |
| REQ-STK-001 | S1-S4, N1-N11, B1-B4 (19) | StakeholderInterviewTests, StakeholderInterviewWriteTests, StakeholderPrivateTests (N9), StakeholderCloseTests (N11) | pass | yes (N11: the one error line, interview.md and every file unchanged) |
| REQ-STK-002 | N1-N8, B1-B4 (12) | StakeholderPrivateTests | pass | yes |
| REQ-STK-003 | S1, S2, N1-N9, N11-N21, B1-B4 (26) | StakeholderReturnTests, StakeholderCloseTests (N20, N21) | pass | yes (N20: no support.md, `stakeholder_returns` finance only, nothing changed; N21: the closed error, not "already stored") |
| REQ-STK-004 | S1, S2, N1-N14, B1-B4 (20) | StakeholderCheckTests (N10 closes the round before the intent approval) | pass | yes |
| REQ-STK-005 | N1-N8, B1-B3 (11) | StakeholderIntentTests | pass | yes (N1-N5, B1, B2 close the round first; N6 the open-round error; N7 no stakeholder point line and no reconciled error; N8 the not-covered refusal and no open-round error) |
| REQ-STK-006 | S1, N1-N4, B1 (6) | StakeholderGateTests | pass | yes (S1: Approvals "returns closed", "intent", "spec") |
| REQ-STK-007 | S1, S2, N1-N3, B1 (6) | StakeholderCloseTests | pass | yes (S1: the exact output, one row with the evidence, status draft, no intent row, front matter and returns unchanged; N1 empty and spaces only; S2 the first evidence kept, nothing changed) |
| REQ-APR-008 | S1-S4, N1-N9, B1, B2 (15) | IntentApproveTests, StakeholderIntentTests (N9, round closed) | pass | yes |
| REQ-APR-009 | S1-S3, N1-N11, B1-B5 (19) | IntentLockTests, StakeholderLockTests (N10, N11 via intent_approved, which closes the round) | pass | yes |
| REQ-PRP-002 | S1-S4, N1, N2, B1-B3 (9) | TopicsLockTests, StakeholderLockTests (S4, N2, round closed) | pass | yes |

All 143 scenarios are `yes`. The tests of the removed scenarios (REQ-STK-003.S3, REQ-APR-009.S4) are gone; the scenario tests untouched by A1 are those reviewed in rounds 1 and 2.

Findings:
- F7 (workaround, red evidence; accepted by the Verifier, for the operator to confirm) T65, T69, T70, T73, T74, T76-T83, T89, reopened by A1 only because their Givens now close the round, record as red `('stakeholders', 'interview') failed (2)` at HEAD (the command does not exist before 0033), not a failure about each scenario's behavior. The Implementer could not write "pre-existing (after T102)": replay accepts `(after T<n>)` only for an earlier task, and T102 is listed after them. Judged acceptable: the red is real and replay confirms it; A1 changed only their Givens, not the behavior they prove; the behavior-specific red runs of the first implementation are in the execution log (2026-12-04T19:07:11Z to 19:22:13Z, e.g. T65 "the has-no-row error is printed, no spec lock error"); and every rule these tests hold has a mutation that is caught (102 caught). → proposed disposition: accept as is. For a later change (not this one): let the Planner place the new command's task before reopened tasks that need it, or let replay accept `(after T<n>)` for a task listed later, so that such tasks can keep a behavior-level red line.

Notes (not findings):
- T100 stays ticked though it names REQ-STK-005.B2 and REQ-STK-006.S1, whose Givens A1 changed: it is evidence only (the replay red lines) and T83, T89 prove those scenarios again (Planner decision, execution log 2026-12-04T21:54:11Z).
- The type refusal of `stakeholders close` is not exercised by a REQ-STK-007 scenario; it is the shared round_refusal branch, tested by REQ-STK-001.N5, and unreachable through sdd.py (a defect change cannot get an interview file).
- The 1.7.0 entry is dated 2026-12-04; the release happens at the results approval, which may move the date.
- Carried from round 2: `stakeholders return` of a file already stored says "already stored, unchanged" even when the stored copy was deleted (check then reports it missing); "conflict: waiting on finance" is an unknown disposition, refused either way; approve.md points to "method/stakeholders.md, step 5", the section "5. The updated intent and its approval"; `SDD next` still lists `gate: spec` after a round with no intent row; the SKILL.md description does not name the round.

Verdict: PASS — every scenario yes, tests 924 passed, check OK, replay 110 confirmed, mutate 102 caught; F7 accepted (sound evidence, non-blocking) for the operator to confirm at the findings discussion
