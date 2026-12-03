<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 808 passed, 0 failed, 0 errors, 0 skipped (808 tests) in 70.8s
- Check: `sdd.py check --stage verify` → result: FAIL, 3 errors: REQ-ORC-013.S2, REQ-ORC-013.S4 and REQ-ORC-014.S2: no test names this scenario (finding F1); 52 warnings (49 pre-existing tasks with no red run, the Verifier line, size 499 > 400 lines)
- Replay: `sdd.py replay --base HEAD` → replay: 70 confirmed, 7 mismatch, 0 skipped (finding F4)
- Mutate: `sdd.py mutate` → mutate: 26 caught, 0 survived or invalid
- Coverage: not available (coverage.py is not installed). Read by hand instead: the new error branches with no scenario and no test are `intent_problems` "the Scope section is empty" (F5) and `amend_intent`'s analyze failure that restores the file (F6).
- Method text (project rule 1, reviewed against design.md "Method changes" and the operator's words in proposal.md): the intent approval as the operator's only point of control, the prime session as orchestrator with every role in a background subagent, the log mined for progress, the pauses (amendment, constitution change, 5 analyses in fresh sessions, plus the UI design approval of Article 3), Critic answers and every decision logged and listed as findings, the end of verification (findings, process summary, each Verifier finding with the operator, the results approval making the change ready to archive and deploy) and "never suggest ultra" are all present in method/ultra.md, SKILL.md and the phases. Findings F8 and F9.
- DEF-007 rows S1-N7 and B1-B5 are the existing DefectBlockTests, unchanged by this change; only the statement's run-in-ultra clause is new (N8, N9 read in full).

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-APR-005.S1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S4_a_marked_spec_row_counts_as_the_spec_approval_in_check | pass | yes |
| REQ-APR-005.N1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N1_spec_ultra_with_empty_evidence_is_refused | pass | yes |
| REQ-APR-005.N2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N2_spec_ultra_with_an_open_question_is_refused | pass | yes |
| REQ-APR-005.N3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N3_spec_ultra_on_an_already_approved_change_is_refused | pass | weak: the Given approves the spec unmarked, so "still one 'spec (ultra)' row" is not set up or asserted |
| REQ-APR-005.N4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N4_plan_ultra_before_design_is_refused | pass | yes |
| REQ-APR-005.N5 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N5_plan_ultra_while_the_analysis_has_an_error_is_refused | pass | yes |
| REQ-APR-005.N6 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N6_spec_ultra_with_no_intent_row_is_refused_and_nothing_is_written | pass | yes |
| REQ-APR-005.N7 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N7_plan_ultra_on_a_mini_draft_with_no_intent_row_is_refused | pass | yes |
| REQ-APR-005.B1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B1_a_plan_ultra_after_an_unmarked_spec_row_keeps_both_rows | pass | yes |
| REQ-APR-005.B2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B2_an_approval_without_ultra_still_writes_the_unmarked_row | pass | yes |
| REQ-APR-005.B3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B3_a_hand_edited_plan_ultra_cell_is_not_marked | pass | weak: a standard change at planned with three rows, not a mini at implementing with one; the 'implementing' error text and "no file changed" are not asserted |
| REQ-APR-005.B4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B4_a_gate_cell_intent_in_another_case_is_not_the_intent_row | pass | yes |
| REQ-APR-006.N1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N1_N2_results_ultra_is_refused_for_a_standard_and_a_mini_change_run_in_ultra | pass | weak: the Given is a change at spec-approved, not verify-ready; "status stays verifying" is not set up |
| REQ-APR-006.N2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N1_N2_results_ultra_is_refused_for_a_standard_and_a_mini_change_run_in_ultra | pass | weak: the Given is a mini change at planned, not verify-ready |
| REQ-APR-006.N3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N3_amend_ultra_is_refused_and_the_spec_hash_and_rows_are_unchanged | pass | weak: the Given is at spec-approved, not implementing |
| REQ-APR-006.N4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N4_constitution_ultra_is_refused_and_the_constitution_is_untouched | pass | yes |
| REQ-APR-006.N5 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N5_design_ultra_is_refused_and_the_design_approvals_are_untouched | pass | weak: no UI is set up and no design changed; the error could come from any path that refuses first |
| REQ-APR-006.N6 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N6_the_refusal_comes_before_the_status_error | pass | yes |
| REQ-APR-006.N8 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N8_the_refusal_comes_before_the_evidence_error | pass | weak: the Given is at spec-approved, not verify-ready |
| REQ-APR-006.N9 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N9_intent_ultra_is_refused_and_no_intent_row_is_written | pass | yes |
| REQ-APR-006.N7 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N7_a_hand_written_results_ultra_row_does_not_pass_the_results_gate | pass | weak: the Given holds an unmarked "plan" row, not "plan (ultra)"; "no file changed" is not asserted |
| REQ-APR-007.S1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S1_approve_results_is_accepted_for_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-007.S2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S2_archive_accepts_a_mini_change_run_in_ultra_after_its_results_approval | pass | yes |
| REQ-APR-007.S3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S3_a_standard_change_run_in_ultra_still_approves_results | pass | yes |
| REQ-APR-007.N1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N1_advance_verified_is_refused_for_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-007.N2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N2_archive_refuses_a_mini_change_run_in_ultra_still_at_verifying | pass | yes |
| REQ-APR-007.N3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N3_archive_refuses_a_hand_set_verified_change_run_in_ultra_with_no_results_row | pass | yes |
| REQ-APR-007.N8 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N8_check_reports_the_missing_results_row_at_verified | pass | yes |
| REQ-APR-007.N4 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N4_approve_results_with_a_gaps_verdict_is_refused | pass | yes |
| REQ-APR-007.N5 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N5_approve_results_at_implementing_is_refused | pass | yes |
| REQ-APR-007.N7 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N7_a_mini_change_not_run_in_ultra_keeps_the_no_results_gate_refusal | pass | yes |
| REQ-APR-007.N9 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N9_a_standard_change_run_in_ultra_keeps_its_own_advance_verified_refusal | pass | yes |
| REQ-APR-007.N10 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N10_advance_verified_from_blocked_with_no_results_row_fails_the_verify_check | pass | yes |
| REQ-APR-007.B1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B1_advance_verified_still_works_for_a_mini_change_not_run_in_ultra | pass | yes |
| REQ-APR-007.B2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B2_check_at_verifying_does_not_ask_for_the_results_row | pass | yes |
| REQ-APR-007.B3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B3_a_change_run_in_ultra_blocked_from_verified_returns_with_advance_verified | pass | yes |
| REQ-APR-007.B4 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B4_advance_implementing_from_verifying_is_not_refused_in_ultra | pass | yes |
| REQ-APR-008.S1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.S2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.S3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S3_approve_intent_on_a_defect_checks_its_fields_not_its_topics | pass | yes |
| REQ-APR-008.S4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.N1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N1_empty_evidence_is_refused_and_the_file_is_unchanged | pass | yes |
| REQ-APR-008.N2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N2_an_uncovered_interview_is_refused_with_the_topic_line | pass | yes |
| REQ-APR-008.N3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N3_an_open_marker_in_the_scope_is_refused | pass | yes |
| REQ-APR-008.N4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N4_an_intent_with_only_the_template_comment_is_refused | pass | yes |
| REQ-APR-008.N5 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N5_a_defect_with_an_empty_field_is_refused_with_the_defect_line | pass | yes |
| REQ-APR-008.N6 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N6_a_change_past_clarifying_is_refused | pass | yes |
| REQ-APR-008.N7 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N7_a_second_intent_approval_is_refused | pass | yes |
| REQ-APR-008.B1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B1_a_marker_outside_the_intent_does_not_block_it | pass | yes |
| REQ-APR-008.B2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B2_an_unknown_topic_is_a_warning_not_a_refusal | pass | yes |
| REQ-APR-009.S1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S1_requirements_and_design_edits_raise_no_lock_error | pass | yes |
| REQ-APR-009.S2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S2_approve_amend_relocks_the_intent_of_an_open_change | pass | yes |
| REQ-APR-009.S3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S3_after_the_amendment_the_spec_gate_approves | pass | yes |
| REQ-APR-009.N1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N1_an_edited_intent_word_is_the_lock_error | pass | yes |
| REQ-APR-009.N2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N2_the_lock_covers_an_edited_topics_answer | pass | yes |
| REQ-APR-009.N3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N3_the_lock_covers_a_terms_row_added | pass | yes |
| REQ-APR-009.N4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N4_approve_spec_refuses_an_edited_intent | pass | yes |
| REQ-APR-009.N5 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N5_approve_amend_without_a_logged_amendment_is_refused | pass | yes |
| REQ-APR-009.N6 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N6_approve_amend_with_the_intent_unedited_has_nothing_to_amend | pass | yes |
| REQ-APR-009.N7 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N7_approve_amend_on_a_draft_with_no_intent_row_keeps_the_amendable_refusal | pass | yes |
| REQ-APR-009.N8 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N8_the_lock_covers_a_defect_symptom | pass | yes |
| REQ-APR-009.N9 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N9_the_lock_covers_a_mini_intent | pass | yes |
| REQ-APR-009.B1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B1_filling_in_the_root_cause_raises_no_lock_error | pass | yes |
| REQ-APR-009.B2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B2_a_rewrapped_scope_line_and_a_comment_raise_no_lock_error | pass | yes |
| REQ-APR-009.B3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B3_after_approve_spec_an_edited_scope_shows_only_the_spec_lock | pass | yes |
| REQ-APR-009.B4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B4_an_edit_undone_exactly_raises_no_lock_error | pass | yes |
| REQ-DEF-007.S1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S1_later_and_wont_fix_defects_dont_block_results_approval | pass | yes |
| REQ-DEF-007.S2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S2_and_REQ_DEF_007_B1_a_closed_defect_or_no_log_doesnt_block_advance | pass | yes |
| REQ-DEF-007.S3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S3_archive_passes_with_later_and_wont_fix_defects | pass | yes |
| REQ-DEF-007.N1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N1_results_approval_refuses_a_critical_fix_now_defect | pass | yes |
| REQ-DEF-007.N2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N2_advance_verified_refuses_a_major_undecided_defect | pass | yes |
| REQ-DEF-007.N3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N3_archive_refuses_a_defect_added_after_verified | pass | yes |
| REQ-DEF-007.N4 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N4_archive_shows_only_the_blocking_defects_in_order_and_without_the_minor_before_the_verify_check | pass | yes |
| REQ-DEF-007.N5 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N5_deciding_later_clears_the_block | pass | yes |
| REQ-DEF-007.N6 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N6_results_approval_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict | pass | yes |
| REQ-DEF-007.N7 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N7_advance_verified_back_from_blocked_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict | pass | yes |
| REQ-DEF-007.N8 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N8_approve_results_on_a_mini_change_run_in_ultra_is_refused_for_a_blocking_defect | pass | yes |
| REQ-DEF-007.N9 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N9_advance_verified_on_a_mini_change_run_in_ultra_shows_the_ultra_error_and_no_defect_line | pass | yes |
| REQ-DEF-007.B1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S2_and_REQ_DEF_007_B1_a_closed_defect_or_no_log_doesnt_block_advance | pass | yes |
| REQ-DEF-007.B2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B2_and_REQ_DEF_007_B3_minor_and_other_change_defects_dont_block | pass | yes |
| REQ-DEF-007.B3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B2_and_REQ_DEF_007_B3_minor_and_other_change_defects_dont_block | pass | yes |
| REQ-DEF-007.B4 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B4_the_plan_gate_and_other_moves_ignore_defects | pass | yes |
| REQ-DEF-007.B5 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B5_advance_implementing_from_verifying_isnt_refused | pass | yes |
| REQ-ORC-013.S1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | yes |
| REQ-ORC-013.S2 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | weak: the test does not name the scenario (check --stage verify error) |
| REQ-ORC-013.S4 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | weak: the test does not name the scenario (check --stage verify error) |
| REQ-ORC-013.S3 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S3_archive_carries_the_log_with_the_folder_byte_for_byte | pass | yes |
| REQ-ORC-013.N1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N1_rows_added_to_the_log_after_approval_are_no_amendment | pass | yes |
| REQ-ORC-013.N2 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N2_a_malformed_log_row_is_read_by_no_check | pass | yes |
| REQ-ORC-013.N3 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N3_a_deleted_log_does_not_stop_approve_results_and_is_not_recreated | pass | yes |
| REQ-ORC-013.N4 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N4_a_refused_new_leaves_no_change_folder_and_no_log | pass | yes |
| REQ-ORC-013.B1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_B1_a_change_created_before_this_version_checks_clean_and_no_log_is_created | pass | yes |
| REQ-ORC-014.S1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_S1_S2_init_writes_the_new_break_rule_on_a_fresh_folder_and_refreshes_a_140_section | pass | yes |
| REQ-ORC-014.S2 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_S1_S2_init_writes_the_new_break_rule_on_a_fresh_folder_and_refreshes_a_140_section | pass | weak: the test does not name the scenario (check --stage verify error) |
| REQ-ORC-014.N1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_N1_init_without_force_leaves_a_140_agents_file_unchanged | pass | yes |
| REQ-ORC-014.B1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_B1_init_force_appends_one_section_when_the_markers_are_missing | pass | yes |

Findings:
- F1 (weak test) REQ-ORC-013.S2, REQ-ORC-013.S4, REQ-ORC-014.S2: the combined tests cover the behavior but don't name these scenarios, so `check --stage verify` fails → task T78.
- F2 (weak test) REQ-APR-005.N3: the Given approves the spec without --ultra, so "still one spec (ultra) row" is never tested; REQ-APR-005.B3: a standard change at planned with three rows instead of a mini at implementing with one, and neither the exact 'implementing' error nor "no file changed" is asserted → task T79.
- F3 (weak test) REQ-APR-006.N1, N2, N8 aren't set up as verify-ready; N3 is at spec-approved, not implementing; N5 has no UI and no changed design; N7 has an unmarked "plan" row instead of "plan (ultra)" and doesn't assert "no file changed" → task T80.
- F4 (evidence) the replay reports 7 mismatches: T12, T51, T52, T57, T58 and T64 are marked `pre-existing` without `(after T<n>)`, but their tests need code from this change (approve intent, --ultra, run_in_ultra), so they fail at the base. T67 runs the whole DefectBlockTests class, which now also holds the new N8 and N9 tests. The behavior claims hold. The red lines need `(after T<n>)` (T1, T28, T29, T49 or T55, whichever applies), and T67's test line needs to name the existing DEF-007 tests only (or `(after T66)`). The Implementer fixes this; the Verifier doesn't edit evidence.
- F5 (spec gap) REQ-APR-008's statement and the code refuse a Scope with no text ("intent approval refused: the Scope section is empty"), but no scenario, test or mutation covers it (project rule 4 asks for one per new rule) → asked the operator: A) amend now: a scenario (N8, say) with a task and a mutation, or B) accept it as a known gap.
- F6 (spec gap) `approve amend` on an open change runs the full check, so an intent edited before any requirement exists is refused: "no requirements yet" and then "amendment refused: fix the check errors first (nothing was recorded)". The spec's "with its usual checks" allows this, but no scenario shows it and the restore branch is untested. In practice, an intent change found right after the intent approval can't be amended until a requirement is written → asked the operator: A) amend now: a scenario for this case, or a check limited to the intent, or B) accept it as a known gap.
- F7 (spec gap: a Known gaps line is wrong) the Known gaps line says an intent edited after its approval "shows in next as a check error". It doesn't: `next` prints "1. sdd specify" and the spec gate, exits 0, and never mentions the lock. Only `status` shows "check (spec): 1 errors" → asked the operator: A) amend the Known gaps line to say what happens, or B) amend `next` to show the error.
- F8 (method text) only the Implementer role says to append execution-log entries. SKILL.md (Orchestration) says each subagent appends its own, but the Spec Author, Critic, Architect, Planner and Spec Steward roles don't say so. The Verifier role is read-only and "writes only Verification and gap tasks", which contradicts that rule. The operator asked for "every action, every decision, every test, every plan, every result" to be logged, and subagents read their role file, so these steps would go unlogged. Proposed: add a log line to each role, and allow the Verifier to write the log.
- F9 (method text) method/ultra.md "Pauses" says the run stops "in these cases only", but two other stops aren't listed: the spec or plan gate left with the operator when a change past clarifying has no "intent" row (in the same file), and the Verifier role's "Don't loop forever" stop after a second verify round with gaps on the same scenario (verify.md step 7 has the ultra loop go back to implement with no limit). Proposed: list both, or tie the verify loop to the 5-analyses rule.

Verdict: GAPS — 9 findings (T78-T80 added for F1-F3; F4 evidence for the Implementer; F5-F7 awaiting the operator; F8-F9 method text to fix)

### Round 2 — 2026-12-03 · Verifier: subagent (strong)

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 809 passed, 0 failed, 0 errors, 0 skipped (809 tests) in 65.0s
- Check: `sdd.py check --stage verify` → result: OK; 55 warnings (54 pre-existing tasks with no red run, size 501 > 400 lines)
- Replay: `sdd.py replay --base HEAD` → replay: 81 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 27 caught, 0 survived or invalid
- Coverage: not available (coverage.py is not installed). The `amend_intent` analyze-failure branch stays untested: the operator accepted it as a known gap (A3, round 1 F6).
- Round 1 findings: F1 closed (T78: subTest labels name REQ-ORC-013.S2, S4 and REQ-ORC-014.S2; check OK). F2 closed (T79: N3 approves with --ultra first and asserts one "spec (ultra)" row; B3 is a mini at implementing with one "Plan (Ultra)" row, the exact error and no file changed). F3 closed (T80: N1, N2, N8 verify-ready and asserted still verifying; N3 at implementing; N5 a UI with a changed design and design-approvals.md unchanged; N7 "spec (ultra)", "plan (ultra)", "results (ultra)" and no file changed). F4 closed (red lines carry `(after T<n>)`; replay 0 mismatch). F5 closed (A3: REQ-APR-008.N8, T81, M27 caught; the pre-existing claim holds, M27 shows the test fails without the rule). F6 closed (Known gaps line; reproduced: `approve amend` with no requirement prints "no requirements yet" and exits 1). F7 closed (reproduced: `next` prints "1. sdd specify" and the spec gate, `status` "check (spec): 1 errors", `check` the intent lock error, as the corrected line says). F8 closed (all seven role files have "Log your steps"; the Verifier and Spec Critic header lines allow their log entries). F9 closed (ultra.md "Pauses" lists the 5-round verify limit and the gate left with the operator; verify.md step 7 has the limit).
- Method text (project rule 1), reviewed against design.md "Method changes" and the operator's words in proposal.md: ultra.md, SKILL.md, format.md, overview.md, the phases and the roles carry the design (operator-requested only and never suggested, the intent approval as the only control point, spec and plan recorded `--ultra` with the intent row's evidence, the operator-only gates, Critic answers as assumptions, every decision logged and listed, the pauses, the findings report, process summary and discussion, nothing archived, merged, pushed or tagged before the results approval, replan and 5 analyses, escalation per failed analysis, the execution log in both modes). Findings F10-F12.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-APR-005.S1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks | pass | yes |
| REQ-APR-005.S4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_S4_a_marked_spec_row_counts_as_the_spec_approval_in_check | pass | yes |
| REQ-APR-005.N1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N1_spec_ultra_with_empty_evidence_is_refused | pass | yes |
| REQ-APR-005.N2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N2_spec_ultra_with_an_open_question_is_refused | pass | yes |
| REQ-APR-005.N3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N3_spec_ultra_on_an_already_approved_change_is_refused | pass | yes |
| REQ-APR-005.N4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N4_plan_ultra_before_design_is_refused | pass | yes |
| REQ-APR-005.N5 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N5_plan_ultra_while_the_analysis_has_an_error_is_refused | pass | yes |
| REQ-APR-005.N6 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N6_spec_ultra_with_no_intent_row_is_refused_and_nothing_is_written | pass | yes |
| REQ-APR-005.N7 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_N7_plan_ultra_on_a_mini_draft_with_no_intent_row_is_refused | pass | yes |
| REQ-APR-005.B1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B1_a_plan_ultra_after_an_unmarked_spec_row_keeps_both_rows | pass | yes |
| REQ-APR-005.B2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B2_an_approval_without_ultra_still_writes_the_unmarked_row | pass | yes |
| REQ-APR-005.B3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B3_a_hand_edited_plan_ultra_cell_is_not_marked | pass | yes |
| REQ-APR-005.B4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_005_B4_a_gate_cell_intent_in_another_case_is_not_the_intent_row | pass | yes |
| REQ-APR-006.N1 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N1_N2_results_ultra_is_refused_for_a_standard_and_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-006.N2 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N1_N2_results_ultra_is_refused_for_a_standard_and_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-006.N3 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N3_amend_ultra_is_refused_and_the_spec_hash_and_rows_are_unchanged | pass | yes |
| REQ-APR-006.N4 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N4_constitution_ultra_is_refused_and_the_constitution_is_untouched | pass | yes |
| REQ-APR-006.N5 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N5_design_ultra_is_refused_and_the_design_approvals_are_untouched | pass | yes |
| REQ-APR-006.N6 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N6_the_refusal_comes_before_the_status_error | pass | yes |
| REQ-APR-006.N8 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N8_the_refusal_comes_before_the_evidence_error | pass | yes |
| REQ-APR-006.N9 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N9_intent_ultra_is_refused_and_no_intent_row_is_written | pass | yes |
| REQ-APR-006.N7 | tests/test_sdd.py::UltraApproveTests.test_REQ_APR_006_N7_a_hand_written_results_ultra_row_does_not_pass_the_results_gate | pass | yes |
| REQ-APR-007.S1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S1_approve_results_is_accepted_for_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-007.S2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S2_archive_accepts_a_mini_change_run_in_ultra_after_its_results_approval | pass | yes |
| REQ-APR-007.S3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_S3_a_standard_change_run_in_ultra_still_approves_results | pass | yes |
| REQ-APR-007.N1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N1_advance_verified_is_refused_for_a_mini_change_run_in_ultra | pass | yes |
| REQ-APR-007.N2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N2_archive_refuses_a_mini_change_run_in_ultra_still_at_verifying | pass | yes |
| REQ-APR-007.N3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N3_archive_refuses_a_hand_set_verified_change_run_in_ultra_with_no_results_row | pass | yes |
| REQ-APR-007.N8 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N8_check_reports_the_missing_results_row_at_verified | pass | yes |
| REQ-APR-007.N4 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N4_approve_results_with_a_gaps_verdict_is_refused | pass | yes |
| REQ-APR-007.N5 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N5_approve_results_at_implementing_is_refused | pass | yes |
| REQ-APR-007.N7 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N7_a_mini_change_not_run_in_ultra_keeps_the_no_results_gate_refusal | pass | yes |
| REQ-APR-007.N9 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N9_a_standard_change_run_in_ultra_keeps_its_own_advance_verified_refusal | pass | yes |
| REQ-APR-007.N10 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_N10_advance_verified_from_blocked_with_no_results_row_fails_the_verify_check | pass | yes |
| REQ-APR-007.B1 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B1_advance_verified_still_works_for_a_mini_change_not_run_in_ultra | pass | yes |
| REQ-APR-007.B2 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B2_check_at_verifying_does_not_ask_for_the_results_row | pass | yes |
| REQ-APR-007.B3 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B3_a_change_run_in_ultra_blocked_from_verified_returns_with_advance_verified | pass | yes |
| REQ-APR-007.B4 | tests/test_sdd.py::UltraResultsTests.test_REQ_APR_007_B4_advance_implementing_from_verifying_is_not_refused_in_ultra | pass | yes |
| REQ-APR-008.S1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.S2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.S3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S3_approve_intent_on_a_defect_checks_its_fields_not_its_topics | pass | yes |
| REQ-APR-008.S4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status | pass | yes |
| REQ-APR-008.N1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N1_empty_evidence_is_refused_and_the_file_is_unchanged | pass | yes |
| REQ-APR-008.N2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N2_an_uncovered_interview_is_refused_with_the_topic_line | pass | yes |
| REQ-APR-008.N3 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N3_an_open_marker_in_the_scope_is_refused | pass | yes |
| REQ-APR-008.N4 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N4_an_intent_with_only_the_template_comment_is_refused | pass | yes |
| REQ-APR-008.N8 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N8_an_intent_with_only_the_template_comment_in_the_scope_is_refused | pass | yes |
| REQ-APR-008.N5 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N5_a_defect_with_an_empty_field_is_refused_with_the_defect_line | pass | yes |
| REQ-APR-008.N6 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N6_a_change_past_clarifying_is_refused | pass | yes |
| REQ-APR-008.N7 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_N7_a_second_intent_approval_is_refused | pass | yes |
| REQ-APR-008.B1 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B1_a_marker_outside_the_intent_does_not_block_it | pass | yes |
| REQ-APR-008.B2 | tests/test_sdd.py::IntentApproveTests.test_REQ_APR_008_B2_an_unknown_topic_is_a_warning_not_a_refusal | pass | yes |
| REQ-APR-009.S1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S1_requirements_and_design_edits_raise_no_lock_error | pass | yes |
| REQ-APR-009.S2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S2_approve_amend_relocks_the_intent_of_an_open_change | pass | yes |
| REQ-APR-009.S3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_S3_after_the_amendment_the_spec_gate_approves | pass | yes |
| REQ-APR-009.N1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N1_an_edited_intent_word_is_the_lock_error | pass | yes |
| REQ-APR-009.N2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N2_the_lock_covers_an_edited_topics_answer | pass | yes |
| REQ-APR-009.N3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N3_the_lock_covers_a_terms_row_added | pass | yes |
| REQ-APR-009.N4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N4_approve_spec_refuses_an_edited_intent | pass | yes |
| REQ-APR-009.N5 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N5_approve_amend_without_a_logged_amendment_is_refused | pass | yes |
| REQ-APR-009.N6 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N6_approve_amend_with_the_intent_unedited_has_nothing_to_amend | pass | yes |
| REQ-APR-009.N7 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N7_approve_amend_on_a_draft_with_no_intent_row_keeps_the_amendable_refusal | pass | yes |
| REQ-APR-009.N8 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N8_the_lock_covers_a_defect_symptom | pass | yes |
| REQ-APR-009.N9 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_N9_the_lock_covers_a_mini_intent | pass | yes |
| REQ-APR-009.B1 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B1_filling_in_the_root_cause_raises_no_lock_error | pass | yes |
| REQ-APR-009.B2 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B2_a_rewrapped_scope_line_and_a_comment_raise_no_lock_error | pass | yes |
| REQ-APR-009.B3 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B3_after_approve_spec_an_edited_scope_shows_only_the_spec_lock | pass | yes |
| REQ-APR-009.B4 | tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B4_an_edit_undone_exactly_raises_no_lock_error | pass | yes |
| REQ-DEF-007.S1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S1_later_and_wont_fix_defects_dont_block_results_approval | pass | yes |
| REQ-DEF-007.S2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S2_and_REQ_DEF_007_B1_a_closed_defect_or_no_log_doesnt_block_advance | pass | yes |
| REQ-DEF-007.S3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S3_archive_passes_with_later_and_wont_fix_defects | pass | yes |
| REQ-DEF-007.N1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N1_results_approval_refuses_a_critical_fix_now_defect | pass | yes |
| REQ-DEF-007.N2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N2_advance_verified_refuses_a_major_undecided_defect | pass | yes |
| REQ-DEF-007.N3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N3_archive_refuses_a_defect_added_after_verified | pass | yes |
| REQ-DEF-007.N4 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N4_archive_shows_only_the_blocking_defects_in_order_and_without_the_minor_before_the_verify_check | pass | yes |
| REQ-DEF-007.N5 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N5_deciding_later_clears_the_block | pass | yes |
| REQ-DEF-007.N6 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N6_results_approval_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict | pass | yes |
| REQ-DEF-007.N7 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N7_advance_verified_back_from_blocked_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict | pass | yes |
| REQ-DEF-007.N8 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N8_approve_results_on_a_mini_change_run_in_ultra_is_refused_for_a_blocking_defect | pass | yes |
| REQ-DEF-007.N9 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_N9_advance_verified_on_a_mini_change_run_in_ultra_shows_the_ultra_error_and_no_defect_line | pass | yes |
| REQ-DEF-007.B1 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_S2_and_REQ_DEF_007_B1_a_closed_defect_or_no_log_doesnt_block_advance | pass | yes |
| REQ-DEF-007.B2 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B2_and_REQ_DEF_007_B3_minor_and_other_change_defects_dont_block | pass | yes |
| REQ-DEF-007.B3 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B2_and_REQ_DEF_007_B3_minor_and_other_change_defects_dont_block | pass | yes |
| REQ-DEF-007.B4 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B4_the_plan_gate_and_other_moves_ignore_defects | pass | yes |
| REQ-DEF-007.B5 | tests/test_sdd.py::DefectBlockTests.test_REQ_DEF_007_B5_advance_implementing_from_verifying_isnt_refused | pass | yes |
| REQ-ORC-013.S1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | yes |
| REQ-ORC-013.S2 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | yes |
| REQ-ORC-013.S4 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type | pass | yes |
| REQ-ORC-013.S3 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_S3_archive_carries_the_log_with_the_folder_byte_for_byte | pass | yes |
| REQ-ORC-013.N1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N1_rows_added_to_the_log_after_approval_are_no_amendment | pass | yes |
| REQ-ORC-013.N2 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N2_a_malformed_log_row_is_read_by_no_check | pass | yes |
| REQ-ORC-013.N3 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N3_a_deleted_log_does_not_stop_approve_results_and_is_not_recreated | pass | yes |
| REQ-ORC-013.N4 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_N4_a_refused_new_leaves_no_change_folder_and_no_log | pass | yes |
| REQ-ORC-013.B1 | tests/test_sdd.py::ExecutionLogTests.test_REQ_ORC_013_B1_a_change_created_before_this_version_checks_clean_and_no_log_is_created | pass | yes |
| REQ-ORC-014.S1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_S1_S2_init_writes_the_new_break_rule_on_a_fresh_folder_and_refreshes_a_140_section | pass | yes |
| REQ-ORC-014.S2 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_S1_S2_init_writes_the_new_break_rule_on_a_fresh_folder_and_refreshes_a_140_section | pass | yes |
| REQ-ORC-014.N1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_N1_init_without_force_leaves_a_140_agents_file_unchanged | pass | yes |
| REQ-ORC-014.B1 | tests/test_sdd.py::AgentsRuleTests.test_REQ_ORC_014_B1_init_force_appends_one_section_when_the_markers_are_missing | pass | yes |

Findings:
- F10 (method text) The Verifier role still says "Don't loop forever. If a second verify round finds gaps again for the same scenario, stop. Report the pattern to the operator", with no ultra exception, while verify.md step 7 and ultra.md "Pauses" let ultra loop up to 5 rounds and list the pauses "in these cases only". A Verifier subagent reads its role, so in ultra it would stop the run at round 2, a pause ultra.md does not list. Proposed: one line in verifier.md saying that in ultra the limit is verify.md step 7 (5 rounds), or make the two limits the same.
- F11 (method text) Without subagents (Codex), ultra.md keeps "the fresh-session rule for the Critic and the Verifier", and SKILL.md section 3 runs each of the 5 analyses "in a fresh session or subagent". A fresh session is a new chat the operator opens (verify.md step 2 asks the operator), so the run needs the operator there, which "Pauses" ("in these cases only") does not list. Proposed: list it as a pause for hosts without subagents, or say how ultra meets the fresh-session rule there.
- F12 (release text) RELEASE_NOTES 1.5.0 still says "99 scenarios, 77 tasks" and "808 tests" (now 100, 81 and 809), and README says 808 tests. Its Method paragraph lists four pauses (not the 5-round verify limit or the gate left with the operator) and says only "the Implementer and Planner roles" point to the log, where all seven roles now carry the log rule. verifier.md's "**You write:**" line doesn't name its log entries (its header line does).

Verdict: GAPS — 3 findings (F10-F12 method and release text to fix; no task added: no sdd.py behavior is untested)

### Round 3 — 2026-12-03 · Verifier: subagent (strong)

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 809 passed, 0 failed, 0 errors, 0 skipped (809 tests) in 63.5s
- Check: `sdd.py check --stage verify` → result: OK; 55 warnings (the same as round 2)
- Replay and mutate: not rerun. Since round 2 was logged (16:31:31 local), only README.md, RELEASE_NOTES.md, skill/sdd/method/roles/verifier.md and skill/sdd/method/ultra.md changed (file times; sdd.py last changed 14:53, tests/test_sdd.py 16:22, both before round 2). Round 2 stands: replay 81 confirmed, 0 mismatch; mutate 27 caught, 0 survived or invalid.
- Coverage: not available (unchanged from round 2).
- Scenarios: no code or test changed; all 100 scenarios stay `yes` as in round 2's matrix.

Round 2 findings:
- F10 closed. verifier.md "Don't loop forever" now says that in ultra the limit is 5 rounds (verify.md step 7) and the run pauses after the fifth, as ultra.md "Pauses" says.
- F11 closed. ultra.md "Pauses" lists a fresh session on a host without subagents: the run pauses until the operator has opened it and the work there is done. This matches verify.md step 2, clarify.md step 2 and SKILL.md section 3 ("each run in a fresh session or subagent").
- F12 closed. RELEASE_NOTES 1.5.0 says 8 requirements, 100 scenarios, 81 tasks and 809 tests (counted: 8 requirement headings, 100 scenario rows in spec-delta.md, 81 tasks, 809 tests run); its Method paragraph lists all seven pauses as ultra.md does and says every role appends its own log entries (all seven role files carry the log rule). README says 809 tests and about 4,100 lines (sdd.py has 4,113). verifier.md's "You write" line names its execution-log entries.

Findings:
- F13 (method text) The new ultra.md pause says "The Critic, the Verifier and each of the 5 analyses need a fresh session", with no assurance qualifier. The paragraph above it in ultra.md ("keep the fresh-session rule for the Critic and the Verifier where the assurance level needs it"), verify.md step 2 and clarify.md step 2 all limit that rule to `production` and `critical`; at `prototype` and `internal` the same session is fine. Read as written, an ultra run on Codex at `internal` would pause for the Critic and the Verifier when nothing requires it, against the proposal's intent that every step after the intent approval runs without the operator. Proposed: "The Critic and the Verifier (where the assurance level needs it) and each of the 5 analyses need a fresh session". The RELEASE_NOTES pause list ("a fresh session on a host without subagents") is fine as it is.

Verdict: GAPS — 1 finding (F13 method text to fix; no task added: no sdd.py behavior is untested)

### Round 4 — 2026-12-03 · Verifier: subagent (strong)

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 809 passed, 0 failed, 0 errors, 0 skipped (809 tests) in 62.7s
- Check: `sdd.py check --stage verify` → result: OK; 55 warnings (the same as rounds 2 and 3)
- Replay and mutate: not rerun. sdd.py last changed 14:53 and tests/test_sdd.py 16:22 local time, both before round 2 was logged (15:31:31Z, 16:31:31 local). Since round 3 only skill/sdd/method/ultra.md changed (16:35:47). Round 2 stands: replay 81 confirmed, 0 mismatch; mutate 27 caught, 0 survived or invalid.
- Coverage: not available (unchanged from round 2).
- Scenarios: no code or test changed; all 100 scenarios stay `yes` as in round 2's matrix.

Round 3 findings:
- F13 closed. The ultra.md pause now reads "The Critic and the Verifier (where the assurance level needs it) and each of the 5 analyses need a fresh session". The qualifier covers the Critic and the Verifier only, as in ultra.md "The prime session orchestrates" ("where the assurance level needs it"), verify.md step 2 and clarify.md step 2 (`production` and `critical`). The 5 analyses stay unqualified, as SKILL.md section 3 and the "5 analyses" pause above it say. At `internal` on Codex, an ultra run no longer pauses for the Critic or the Verifier.

Findings:
- F14 (method text) design.md step 4 runs the failure-mode review of every `standard` change, at every assurance level, in a strong read-only subagent, or "in a **fresh session** (a new chat)" without subagents. ultra.md's Codex pause lists only the Critic, the Verifier and the 5 analyses, and "Pauses" says "in these cases only", so a `standard` ultra run on Codex either pauses where the list does not say so or skips the fresh session design.md asks for. The paragraph "The prime session orchestrates" ("keep the fresh-session rule for the Critic and the Verifier") leaves it out too. SKILL.md "Where the host has no subagents" names only the Critic and the Verifier as well, but that text predates this change. Proposed: name the design failure-mode review in the Codex pause (and in the orchestration paragraph), e.g. "The Critic and the Verifier (where the assurance level needs it), the design's failure-mode review and each of the 5 analyses need a fresh session".

Verdict: GAPS — 1 finding (F14 method text to fix; no task added: no sdd.py behavior is untested)

### Round 5 — 2026-12-03 · Verifier: subagent (strong)

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 809 passed, 0 failed, 0 errors, 0 skipped (809 tests) in 67.2s
- Check: `sdd.py check --stage verify` → result: OK (the same warnings as rounds 2 to 4)
- Replay and mutate: not rerun. sdd.py last changed 14:53 and tests/test_sdd.py 16:22 local time, both before round 2 was logged (16:31:31 local). Since round 4 only skill/sdd/method/ultra.md and skill/sdd/SKILL.md changed (16:38:24). Round 2 stands: replay 81 confirmed, 0 mismatch; mutate 27 caught, 0 survived or invalid.
- Coverage: not available (unchanged from round 2).
- Scenarios: no code or test changed; all 100 scenarios stay `yes` as in round 2's matrix.

Round 4 findings:
- F14 closed. ultra.md "The prime session orchestrates" now keeps the fresh-session rule for "the Critic and the Verifier where the assurance level needs it, the design's failure-mode review (`method/phases/design.md`, step 4) and each of the 5 analyses", and the Codex pause names the same four steps. SKILL.md's no-subagents paragraph names the Spec Critic, the Verifier and the failure-mode review. These are the only fresh-session steps in the method (design.md step 4, clarify.md step 2, verify.md step 2, SKILL.md section 3; quick.md step 8 is the Critic).

Full sweep: ultra.md read against SKILL.md, overview.md, format.md, interview.md, every phase and role file, design.md and the operator's words in proposal.md.

Findings:
- F15 (method text) The end of a run with a GAPS verdict. verify.md step 7 and ultra.md "The end of verification" end the run "whatever the verdict", and ultra.md steps 3 and 4 go from the discussion straight to `SDD approve results`. With a GAPS verdict (a spec gap waiting as a finding, or any open Verifier finding), that command refuses (REQ-APR-007.N4 for a mini, the PASS rule for a standard), and once the operator has chosen an amendment or more tasks, nothing says that implement and verify run again to reach a PASS verdict (`SDD next` prints "the operator decides on the gaps (amend or accept), then sdd verify", but ultra.md doesn't). Proposed: in ultra.md step 3 (and verify.md step 7), add "When a disposition amends the spec or adds tasks, or the verdict is GAPS, run implement and verify again until the Verifier writes PASS, then ask for the results approval."
- F16 (method text) A `mini` change asked into ultra after its plan gate has no marked row, so sdd.py doesn't see it as run in ultra (Known gaps, last line): `SDD approve results` refuses it ("mini changes have no results gate", REQ-APR-007.N7) and `SDD advance verified` accepts it. verify.md step 7 tells the agent not to run `advance verified` and to end with `SDD approve results` "at any size", and ultra.md "Results" and "The end of verification" step 4 say the same, so the agent is sent to a refused command and given no way to record the end; ultra.md "Resuming" also ends a run only on a results approval or an entry saying the operator ended it. Proposed: in ultra.md "Results" (and verify.md step 7), "A `mini` change with no `plan (ultra)` row (ultra asked after its plan gate) has no results gate: after the discussion, the operator's yes is recorded with `SDD advance verified`, and that ends the run."
- F17 (method text) implement.md step 6 lists three cases that stop and ask the operator, and gives an ultra rule for the first only ("in ultra the run pauses here"). The second (a regression the task can't explain) and the third (the spec is ambiguous or wrong, or the work needs something outside the Design notes, such as a new dependency or another module) still read "stop and ask the operator", while ultra.md "Pauses" lists its cases "only". A spec problem maps to the amendment pause and an unexplained regression to the 5-analyses pause, but a new dependency or another module is neither: an ultra run on it would either pause where ultra.md says it doesn't, or decide it silently. Proposed: in implement.md step 6, "In ultra: an unexplained regression is a break (SKILL.md section 3) and pauses after 5 analyses; a spec problem is an amendment (a pause); work outside the Design notes is a decision, logged and listed in the findings, unless the constitution needs an exception (a pause)." The operator may prefer to make it a pause instead; either way ultra.md "Pauses" and implement.md must say the same.

Notes (wording clear enough, not findings):
- design.md steps 3 and 4 and architect.md ("raise it with the operator", "If they want it, it goes through `sdd amend`") have no ultra line; in ultra this is the amendment pause of ultra.md, and amend.md step 1 says so.
- format.md "Open questions" records an answer as `(operator, <date>)`, and ultra.md gives an answer form only for Critic questions. A Spec Author's open question answered in ultra (specify step 5, quick step 6, tasks step 4) follows by analogy the Critic form (`assumption (ultra: the recommended option)`); overview.md "Asking questions" covers the rule. One line in format.md would remove the doubt.
- specify.md's spec gate (step 6) has no ultra line, where tasks.md step 5 has one; ultra.md "Gates" and next.md step 4 cover it.
- SKILL.md's no-subagents paragraph names the Critic and the Verifier without the assurance qualifier, but defers to the phases ("as `clarify`, `verify` and `design` say"), which carry it.
- ultra.md "Every role runs as a background subagent" could be read to include the interview; the section follows the intent approval, and SKILL.md section 4 has subagents never ask the operator, so the interview stays with the prime session.
- approve.md step 4 ("Don't start the next phase in the same turn") and implement.md step 2 ("The operator authorizes the selection once") are superseded in ultra by tasks.md step 5 and ultra.md.
- spec-author.md "If you disagree, say why to the operator" has no ultra rule; ultra.md "Every decision is logged" covers it.
- A mid-change request at `draft` or `clarifying` with no intent row needs the intent approval before the run goes on; "once the intent is approved" (ultra.md "Gates") implies it.
- The `ultra requested` Action has no role prefix, where format.md says "the role, then the step"; ultra.md names the exact Action.
- Older wording outside this change: quick.md step 8 says "in a fresh session" even where subagents exist (clarify.md step 2 governs), and clarify.md step 9 points to specify.md "step 5" for the spec gate, which is step 6.

Verdict: GAPS — 3 findings (F15-F17 method text to fix; no task added: no sdd.py behavior is untested)

### Round 6 — 2026-12-03 · Verifier: subagent (strong)

- Date: 2026-12-03 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 809 passed, 0 failed, 0 errors, 0 skipped (809 tests) in 60.6s
- Check: `sdd.py check --stage verify` → result: OK (the same warnings as rounds 2 to 5)
- Replay and mutate: not rerun. sdd.py last changed 14:53 and tests/test_sdd.py 16:22 local time, both before round 2 was logged (16:31:31 local). Since round 5 only skill/sdd/method/ultra.md, phases/verify.md, phases/implement.md and format.md changed (16:44). Round 2 stands: replay 81 confirmed, 0 mismatch; mutate 27 caught, 0 survived or invalid.
- Coverage: not available (unchanged from round 2).
- Scenarios: no code or test changed; all 100 scenarios stay `yes` as in round 2's matrix.

Round 5 findings:
- F15 closed. ultra.md "The end of verification" step 3 and verify.md step 7 now say: when a disposition amends the spec or adds tasks, or the verdict is GAPS, run `implement` and `verify` again until the Verifier writes PASS; ultra.md adds that `approve results` refuses any other verdict. This matches `verdict_problem()` in both `approve results` and `advance verified` (sdd.py, cmd_approve and cmd_advance) and the Verifier role (PASS only with no open findings; a spec gap closes once the operator decides).
- F16 closed. ultra.md "Gates", "Results", "The end of verification" step 4 and verify.md step 7 now say that a `mini` change with no "plan (ultra)" row has no results gate and ends with `SDD advance verified` on the operator's yes. Checked against the code: `run_in_ultra()` is true only for a "spec (ultra)" or "plan (ultra)" cell, and a mini has only the plan gate (`REQUIRED_APPROVALS["mini"]`; `approve spec` refuses a mini), so with no "plan (ultra)" row `approve results` raises "mini changes have no results gate: use sdd.py advance verified" and `advance verified` passes (after the defect gate, the verify check and the PASS verdict). Matches spec-delta Known gaps (last line).
- F17 closed. implement.md step 6 gains an "In ultra" paragraph: an unexplained regression is a break that pauses after 5 analyses; a spec that is ambiguous or wrong is an amendment and pauses; work outside the Design notes is a decision, logged and listed in the findings, and pauses only when the constitution would need an exception. ultra.md "Pauses" lists the same constitution-exception pause and points back to implement.md step 6, so the two say the same. This fits the operator's words (proposal.md Open questions: "Only the operator can approve an amendment to the change or to the constitution ... If they do then yes the process should stop") and the "5 analyses" answer.
- Round 5 note on format.md: "Open questions" now gives the ultra form `- <question> → <answer> (assumption, ultra, <date>)`, listed in the findings. sdd.py doesn't parse that line (no read of `(operator, ` or Open questions answers), and overview.md "Asking questions" and ultra.md "Every decision is logged" agree.

Consistency of the changed text: checked against SKILL.md, overview.md, next.md step 4, archive.md, amend.md, approve.md, the Verifier role, design.md (Approach "The end of verification" and the phase list) and proposal.md (Scope and must-never: the agent never records the results approval itself; `advance verified` on the operator's yes is their decision, run by the agent as for every gate). No rule conflict found.

Findings: none.

Notes (wording clear enough, not findings):
- ultra.md "Resuming" ends a run only on "the operator's results approval, or an entry saying the operator ended the run", and archive.md step 1 archives a change run in ultra "only after the operator's results approval". The new end for a `mini` change with no "plan (ultra)" row is `advance verified`, which writes no Approvals row. A resumed session at `verified` would read it as still in ultra unless the prime session logged the operator's yes as an entry ending the run. Adding "or, for a `mini` change with no plan (ultra) row, the `advance verified` on their yes" to "Resuming" and archive.md would remove the doubt; the worst case today is a second findings report or a question to the operator, not a wrong delivery.
- The ultra.md constitution-exception pause gives "such as a dependency rule 2 forbids". Rule 2 is this repository's constitution (Stack); the shipped templates/constitution.md has no numbered dependency rule, so in another project the example points nowhere. It is an example only ("such as"); "such as a dependency the constitution forbids" would be portable.
- ultra.md "Results" says first that a `mini` change run in ultra needs the results approval, then that one with no "plan (ultra)" row has none. The second sentence is the narrower case and reads as the exception; "A `mini` change with a plan (ultra) row" in the first would make that explicit.
- Round 5's other notes stand unchanged (design.md and architect.md "raise it with the operator", specify.md step 6, SKILL.md's no-subagents paragraph, the interview staying with the prime session, approve.md step 4 and implement.md step 2, spec-author.md, a mid-change request at draft, the `ultra requested` Action, quick.md step 8 and clarify.md step 9).

Verdict: PASS
