<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-02 · Verifier: subagent (strong)
- Tests: `sdd.py test full` → result: 728 passed, 0 failed, 0 errors, 0 skipped (728 tests) in 51.2s
- Check: `sdd.py check --stage verify` → FAIL: 4 errors, REQ-APR-004.S4, B2, B3, B4 "no test names this scenario" (F1). Warnings worth reading: size cap 481 > 400; Round 4 audits REQ-PRP-003, which is not a requirement (a stale round line).
- Replay: `sdd.py replay --base HEAD` → replay: 66 confirmed, 40 mismatch, 0 skipped (F3, F4)
- Mutate: `sdd.py mutate` → mutate: 68 caught, 0 survived or invalid
- Coverage: not available (no coverage.py for either local interpreter)
- Design work (rule 1), read against design.md: interview.md (9 core and 8 conditional topics, depth, order, interviewer rules, N/A with a reason, terms only from the domain sources); propose, quick, specify, init, bug; format.md; overview.md; the change and constitution templates; specs/lexicon.md (every glossary term with a source, the change list moved to the README roadmap, docs/glossary.md deleted); README; RELEASE_NOTES 1.3.0; SKILL.md 1.3.0; the UI manifest left at 1.2.0. The method text uses the code's exact strings (the propose step, the two constitution notes, the init error, the Topics and Terms headers). Rule 6: no local path, host or personal name in the changed files. Rule 2: one breach (F2).
- Pre-existing tasks: 65 claim pre-existing. I reran the 39 replay mismatches against the base sdd.py with the new templates and the current tests: 37 pass, so the behavior already existed and the tests guard it. T32 and T73 can't run at the base because the test calls the new spec_hash signature or needs init to write the lexicon; reading them, the claim holds. The restated REQ-ORC-004 and REQ-ORC-005 tests are the earlier tests with every core topic covered by the fixture (Repo.run writes COVERED_TOPICS after "new"). They still assert the exact step lines and that no file changed. The new scenarios (S5, S6, N9 to N16, B3, B4) have new tests, confirmed red at the base.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-PRP-001.S1 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-001.S2 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-001.N1 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N1_a_missing_core_topic_is_refused | pass | yes |
| REQ-PRP-001.N2 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N2_a_standard_draft_needs_a_topics_section | pass | yes |
| REQ-PRP-001.N3 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N3_a_placeholder_answer_is_refused | pass | yes |
| REQ-PRP-001.N4 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N4_an_na_reason_needs_three_words | pass | yes |
| REQ-PRP-001.N5 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N5_a_topic_needs_a_source | pass | yes |
| REQ-PRP-001.N6 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N6_a_topic_recorded_twice_is_refused | pass | yes |
| REQ-PRP-001.N7 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N7_an_unknown_topic_is_a_warning | pass | yes |
| REQ-PRP-001.N11 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N11_the_table_needs_the_source_column | pass | yes |
| REQ-PRP-001.N12 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N12_a_placeholder_conditional_answer_is_refused | pass | yes |
| REQ-PRP-001.N13 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N13_a_second_topics_section_is_refused | pass | yes |
| REQ-PRP-001.N8 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N8_approve_spec_refuses_an_uncovered_topic | pass | yes |
| REQ-PRP-001.N9 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N9_approve_plan_refuses_a_mini_with_an_uncovered_topic | pass | yes |
| REQ-PRP-001.N10 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N10_a_hardening_draft_needs_a_topics_section | pass | yes |
| REQ-PRP-001.N14 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_N14_a_change_blocked_from_draft_needs_a_topics_section | pass | yes |
| REQ-PRP-001.S3 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S3_a_defect_draft_needs_no_topics_section | pass | yes |
| REQ-PRP-001.S4 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S4_a_spec_approved_change_needs_no_topics_section | pass | yes |
| REQ-PRP-001.B1 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-001.B2 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-001.B3 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-001.B4 | tests/test_sdd.py::TopicsCheckTests.test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes | pass | yes |
| REQ-PRP-002.S1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S1_S2_topics_and_terms_edits_are_spec_changes | pass | yes |
| REQ-PRP-002.S2 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S1_S2_topics_and_terms_edits_are_spec_changes | pass | yes |
| REQ-PRP-002.N1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_N1_a_planned_mini_topics_row_added_is_a_spec_change | pass | yes |
| REQ-PRP-002.S3 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_S3_a_121_lock_without_topics_or_terms_holds | pass | yes |
| REQ-PRP-002.B1 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B1_spacing_inside_a_topics_row_keeps_the_lock | pass | yes |
| REQ-PRP-002.B2 | tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B2_a_comment_only_terms_heading_keeps_a_121_lock | pass | yes |
| REQ-LEX-001.S1 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_S1_init_writes_the_lexicon_and_names_it | pass | yes |
| REQ-LEX-001.S2 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_S2_init_force_creates_a_missing_lexicon | pass | yes |
| REQ-LEX-001.N1 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_N1_init_force_leaves_an_existing_lexicon | pass | yes |
| REQ-LEX-001.N2 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_N2_plain_init_is_refused_with_the_lexicon_named | pass | yes |
| REQ-LEX-001.N3 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_N3_init_force_refuses_a_lexicon_folder_and_writes_nothing | pass | yes |
| REQ-LEX-001.B1 | tests/test_sdd.py::LexiconInitTests.test_REQ_LEX_001_B1_init_force_leaves_an_empty_lexicon_empty | pass | yes |
| REQ-LEX-002.S1 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S1_S2_B1_B2_valid_terms_no_terms_and_an_unused_lexicon_give_no_term_error | pass | yes |
| REQ-LEX-002.S2 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S1_S2_B1_B2_valid_terms_no_terms_and_an_unused_lexicon_give_no_term_error | pass | yes |
| REQ-LEX-002.N1 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N1_a_term_with_no_meaning_is_refused | pass | yes |
| REQ-LEX-002.N2 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N2_a_term_with_a_placeholder_source_is_refused | pass | yes |
| REQ-LEX-002.N3 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N3_a_term_listed_twice_is_refused_as_first_written | pass | yes |
| REQ-LEX-002.N4 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N4_a_terms_row_with_no_term_is_refused | pass | yes |
| REQ-LEX-002.N8 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N8_a_terms_table_with_the_wrong_header_is_refused | pass | yes |
| REQ-LEX-002.N9 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N9_a_second_terms_section_is_refused | pass | yes |
| REQ-LEX-002.N5 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N5_a_lexicon_with_no_terms_table_is_refused | pass | yes |
| REQ-LEX-002.N6 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N6_a_lexicon_row_with_a_placeholder_source_is_named | pass | yes |
| REQ-LEX-002.N10 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N10_a_lexicon_listing_a_term_twice_is_named | pass | yes |
| REQ-LEX-002.N7 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N7_an_unreadable_lexicon_is_named_with_no_traceback | pass | yes |
| REQ-LEX-002.N11 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N11_a_term_whose_meaning_differs_is_warned | pass | yes |
| REQ-LEX-002.N12 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_N12_a_term_whose_source_alone_differs_is_warned | pass | yes |
| REQ-LEX-002.S4 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S4_a_verified_change_is_not_warned_about_a_changed_term | pass | yes |
| REQ-LEX-002.S3 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S3_a_verifying_change_still_refuses_a_placeholder_source | pass | yes |
| REQ-LEX-002.B1 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S1_S2_B1_B2_valid_terms_no_terms_and_an_unused_lexicon_give_no_term_error | pass | yes |
| REQ-LEX-002.B2 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_S1_S2_B1_B2_valid_terms_no_terms_and_an_unused_lexicon_give_no_term_error | pass | yes |
| REQ-LEX-002.B3 | tests/test_sdd.py::TermsCheckTests.test_REQ_LEX_002_B3_a_spacing_only_difference_is_not_warned | pass | yes |
| REQ-LEX-003.S1 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S1_B2_new_terms_are_appended_in_the_change_order | pass | yes |
| REQ-LEX-003.S2 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S2_S5_a_changed_term_is_replaced_in_place | pass | yes |
| REQ-LEX-003.S5 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S2_S5_a_changed_term_is_replaced_in_place | pass | yes |
| REQ-LEX-003.S3 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S3_B3_a_same_meaning_term_leaves_the_lexicon_byte_for_byte | pass | yes |
| REQ-LEX-003.S4 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S4_archive_creates_a_missing_lexicon | pass | yes |
| REQ-LEX-003.N1 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_N1_an_invalid_lexicon_refuses_archive_and_moves_nothing | pass | yes |
| REQ-LEX-003.B1 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_B1_B5_a_change_with_no_terms_writes_and_creates_no_lexicon | pass | yes |
| REQ-LEX-003.B2 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S1_B2_new_terms_are_appended_in_the_change_order | pass | yes |
| REQ-LEX-003.B3 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_S3_B3_a_same_meaning_term_leaves_the_lexicon_byte_for_byte | pass | yes |
| REQ-LEX-003.B4 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_B4_archive_keeps_every_other_line_and_crlf_endings | pass | yes |
| REQ-LEX-003.B5 | tests/test_sdd.py::LexiconArchiveTests.test_REQ_LEX_003_B1_B5_a_change_with_no_terms_writes_and_creates_no_lexicon | pass | yes |
| REQ-APR-004.S1 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S1_init_writes_vision_and_domain_headings | pass | yes |
| REQ-APR-004.S2 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved | pass | yes |
| REQ-APR-004.S4 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved (subTest key S4) | pass | weak: Then asserted, but no test names the ID (check error) → T107 |
| REQ-APR-004.N1 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_N1_refuse_an_empty_vision | pass | yes |
| REQ-APR-004.N2 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_N2_refuse_a_domain_without_a_source_line | pass | yes |
| REQ-APR-004.S3 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S3_a_121_constitution_with_neither_heading_is_reapproved | pass | yes |
| REQ-APR-004.S5 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S5_a_vision_with_no_domain_heading_is_approved | pass | yes |
| REQ-APR-004.S6 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S6_status_prints_both_notes_for_an_older_constitution | pass | yes |
| REQ-APR-004.S7 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S7_check_warns_with_the_domain_note_only | pass | yes |
| REQ-APR-004.S9 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S9_status_prints_both_notes_after_init | pass | yes |
| REQ-APR-004.S8 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S8_status_prints_no_note_when_both_read_declined | pass | yes |
| REQ-APR-004.B1 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_B1_refuse_a_source_line_with_nothing_after_it | pass | yes |
| REQ-APR-004.B2 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved (subTest key B2) | pass | weak: Then asserted, but no test names the ID (check error) → T107 |
| REQ-APR-004.B3 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved (subTest key B3) | pass | weak: Then asserted, but no test names the ID (check error) → T107 |
| REQ-APR-004.B4 | tests/test_sdd.py::ConstitutionVisionTests.test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved (subTest key B4) | pass | weak: Then asserted, but no test names the ID (check error) → T107 |
| REQ-ORC-004.S1 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S1_draft_needing_a_critic_round_lists_clarify | pass | yes |
| REQ-ORC-004.S2 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S2_spec_approved_lists_design_tasks_analyze_and_plan_gate | pass | yes |
| REQ-ORC-004.S3 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S3_designed_with_tasks_lists_analyze_then_the_plan_gate | pass | yes |
| REQ-ORC-004.S4 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S4_planned_lists_implement_verify_and_the_results_gate | pass | yes |
| REQ-ORC-004.S5 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S5_verified_standard_change_lists_archive | pass | yes |
| REQ-ORC-004.S6 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S6_mini_change_at_planned_ends_at_the_review_gate | pass | yes |
| REQ-ORC-004.S7 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S7_verifying_with_no_verdict_lists_verify | pass | yes |
| REQ-ORC-004.S8 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S8_verifying_with_pass_verdict_lists_no_step | pass | yes |
| REQ-ORC-004.S9 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S9_clean_mini_draft_prints_the_plan_gate_alone | pass | yes |
| REQ-ORC-004.S10 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_S10_round_with_question_verdicts_keeps_clarify | pass | yes |
| REQ-ORC-004.S11 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S11_mini_change_at_verified_prints_review_gate_alone | pass | yes |
| REQ-ORC-004.S12 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S12_mini_change_at_verifying_with_pass_prints_review_gate_alone | pass | yes |
| REQ-ORC-004.S13 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_S13_gaps_verdict_names_the_gaps_gate | pass | yes |
| REQ-ORC-004.N1 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N1_blocked_change_prints_its_blocker_line | pass | yes |
| REQ-ORC-004.N2 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N2_abandoned_change_prints_nothing_to_run | pass | yes |
| REQ-ORC-004.N3 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N3_edited_spec_lists_amend_then_its_gate | pass | yes |
| REQ-ORC-004.N11 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N11_logged_edit_prints_amendment_gate_alone | pass | yes |
| REQ-ORC-004.N12 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N12_blocked_change_with_changed_constitution_prints_its_line | pass | yes |
| REQ-ORC-004.N13 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N13_blocked_change_with_unlogged_edit_lists_amend | pass | yes |
| REQ-ORC-004.N14 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N14_abandoned_change_beats_changed_constitution | pass | yes |
| REQ-ORC-004.N15 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N15_unknown_status_is_refused | pass | yes |
| REQ-ORC-004.N4 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N4_no_active_change_refused | pass | yes |
| REQ-ORC-004.N5 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N5_uninitialized_repository_refused | pass | yes |
| REQ-ORC-004.N6 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_N6_unknown_change_id_refused | pass | yes |
| REQ-ORC-004.N7 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N7_open_question_with_no_finding_keeps_clarify | pass | yes |
| REQ-ORC-004.N8 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N8_changed_constitution_prints_its_line_alone | pass | yes |
| REQ-ORC-004.N9 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N9_round_predating_an_amendment_adds_no_clarify_step | pass | yes |
| REQ-ORC-004.N10 | tests/test_sdd.py::NextTests.test_REQ_ORC_004_N10_open_marker_keeps_clarify_at_prototype | pass | yes |
| REQ-ORC-004.B1 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_B1_all_tasks_ticked_lists_verify_only | pass | yes |
| REQ-ORC-004.B2 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_B2_no_round_required_no_clarify_step | pass | yes |
| REQ-ORC-004.B3 | tests/test_sdd.py::NextTests.case_REQ_ORC_004_B3_complete_round_no_clarify_step | pass | yes |
| REQ-ORC-005.S1 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_S1_draft_with_no_requirements_lists_specify_first | pass | yes |
| REQ-ORC-005.S2 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_S2_designed_with_no_tasks_lists_tasks_first | pass | yes |
| REQ-ORC-005.S3 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_S3_design_error_puts_design_first | pass | yes |
| REQ-ORC-005.S4 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_S4_mini_draft_lists_specify_tasks_clarify | pass | yes |
| REQ-ORC-005.N1 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N1_spec_error_puts_specify_before_clarify | pass | yes |
| REQ-ORC-005.N2 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N2_mini_draft_with_no_tasks_lists_tasks | pass | yes |
| REQ-ORC-005.N3 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N3_design_error_and_no_tasks_lists_design_then_tasks | pass | yes |
| REQ-ORC-005.N4 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N4_check_error_at_planned_adds_no_fixing_step | pass | yes |
| REQ-ORC-005.N5 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N5_question_verdicts_alone_do_not_add_specify | pass | yes |
| REQ-ORC-005.N6 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N6_contract_error_puts_design_first | pass | yes |
| REQ-ORC-005.N7 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N7_mini_draft_missing_coverage_lists_tasks | pass | yes |
| REQ-ORC-005.N8 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N8_plan_error_at_designed_lists_tasks | pass | yes |
| REQ-ORC-005.B1 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_B1_warnings_alone_add_no_fixing_step | pass | yes |
| REQ-ORC-005.B2 | tests/test_sdd.py::NextTests.case_REQ_ORC_005_B2_failure_mode_error_puts_design_first | pass | yes |
| REQ-ORC-005.S5 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_S5_an_uncovered_topic_lists_propose_first | pass | yes |
| REQ-ORC-005.S6 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_S6_a_mini_draft_with_no_topics_lists_propose_then_specify_tasks_clarify | pass | yes |
| REQ-ORC-005.N9 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N9_placeholder_answers_and_short_reasons_are_missing | pass | yes |
| REQ-ORC-005.N10 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N10_propose_and_specify_with_another_spec_error | pass | yes |
| REQ-ORC-005.N11 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N11_a_table_without_the_source_column_lists_all_topics_and_no_specify | pass | yes |
| REQ-ORC-005.N12 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N12_a_duplicate_topic_row_lists_specify_and_no_propose | pass | yes |
| REQ-ORC-005.N13 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N13_a_defect_draft_gets_no_propose_line | pass | yes |
| REQ-ORC-005.N14 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N14_a_spec_approved_change_gets_no_propose_line | pass | yes |
| REQ-ORC-005.N15 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N15_a_changed_constitution_shows_only_its_line | pass | yes |
| REQ-ORC-005.N16 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_N16_a_blocked_feature_change_shows_only_the_blocked_line | pass | yes |
| REQ-ORC-005.B3 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_B3_one_uncovered_topic_is_listed_alone | pass | yes |
| REQ-ORC-005.B4 | tests/test_sdd.py::NextTests.test_REQ_ORC_005_B4_an_empty_source_lists_the_topic_and_no_specify | pass | yes |

Findings:
- F1 (weak test, naming) REQ-APR-004.S4, B2, B3, B4 are asserted in test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved, but only under bare subTest keys, so the verify check finds no test naming them → T107.
- F2 (rule 2) is_declined uses str.removesuffix (Python 3.9+), the first 3.9-only API in sdd.py, so approve constitution crashes on Python 3.8 whenever a Domain section exists → T108.
- F3 (accepted, replay artifact) 39 of the 40 mismatches come from replay running the base with the base templates: the test fixtures now need the template's Vision, Domain and Topics sections (constitution_sections, set_topics). With the new templates, 37 pass at the base and T32 and T73 hold on reading (see Pre-existing tasks). The claims are sound. Marking T32 and T73 "(after T<n>)" would quiet two of them.
- F4 (accepted, bookkeeping) T69 records a red run, but its test passes at the base: base init never wrote a lexicon. The red came from the intermediate step after T67. It should read "(after T67)".
- F5 (accepted, design deviation) In the templates, the Terms table sits inside a comment with instructions to add a `## Terms` section, not as a heading with an empty table as design.md says. sdd.py doesn't depend on the template, interview.md and format.md describe the commented form, and an empty-table `## Terms` would put the header lines into every new change's lock and invite a second Terms section. Acceptable. Reword the design.md line at archive.
- F6 (open, bookkeeping) design.md says 0019 is closed as folded into this change. specs/changes/0019-release-versioning still has status draft (its Intent says "folded into change 0032"), and next lists "sdd propose" for it. Abandon or close it before archive.
- F7 (accepted, expected) On this repository the development copy prints both constitution notes, since the constitution has no Vision or Domain yet. All 27 open drafts (0009 to 0038) report "missing '## Topics' section", and next lists "sdd propose: finish the interview (missing: all 9)" first. This is the intended upgrade path in RELEASE_NOTES, and the operator can settle it per init.md step 1.
- Accepted per the operator's rulings: answer quality ("N/A - x" with a hyphen, "..." counted as text; FM32), and technical failures outside SDD's control (for example an OSError between writing the capability specs and the lexicon at archive).

Verdict: GAPS — 2 findings to fix (F1 → T107, F2 → T108) and 1 open bookkeeping item (F6); no spec gap

### Round 2 — 2026-12-02 · Verifier: subagent (strong)
- Tests: `sdd.py test full` → result: 729 passed, 0 failed, 0 errors, 0 skipped (729 tests) in 56.4s
- Check: `sdd.py check --stage verify` → no errors (warnings: size cap 481 > 400; the stale Round 4 line)
- Replay: `sdd.py replay --base HEAD` → replay: 67 confirmed, 41 mismatch, 0 skipped. T69 is now confirmed "(after T67)" (F4 closed). 39 mismatches are the round-1 template artifact (F3, accepted). T107 is the same artifact: it is T97's test, sound by reading. T108 is like F4: its red source check failed against the round-1 code, not at the base, which never called removesuffix. Its evidence says so, so it's accepted.
- Mutate: `sdd.py mutate` → mutate: 68 caught, 0 survived or invalid
- T107: the subtests now carry the full IDs REQ-APR-004.S2, S4, B2, B3, B4 and the assertions are unchanged → REQ-APR-004.S4, B2, B3 and B4 are `yes` (F1 closed).
- T108: is_declined slices off one final period, with the same behavior. A new source test refuses `.removeprefix(` and `.removesuffix(` in sdd.py, so rule 2 holds (F2 closed). No regressions.
- F6 (0019 still a draft) is with the operator. It is bookkeeping outside this change's scenarios and must be settled before archive.

Verdict: PASS
