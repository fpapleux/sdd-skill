<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results); a mini change moves to
verified with sdd.py advance verified, or with approve results in ultra. -->

## Verification

- Date: 2026-12-09 · Verifier: subagent (strong)
- Tests: `python3 -m tests.junit_run tests.test_sdd` (`sdd.py test full`, repo copy) → result: 971 passed, 0 failed, 0 errors, 0 skipped (971 tests) in 63.2s
- Check: `sdd.py check --stage verify` → result: OK (warnings: the 9 `pre-existing` red lines, reviewed under Red evidence, and the Verifier note that this record now answers)
- Replay: `sdd.py replay --base HEAD` (the work is uncommitted on top of HEAD 153cb77) → replay: 20 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 14 caught, 0 survived or invalid. Every new or changed rule of sdd.py has an entry (ID drop, Vision span and comment removal, declined and empty Vision, both `cannot read` callers and the handler, the read before the content checks (M8, an approximation the Implementer logged), the no-title skip, the name order, the Vision and Current behavior scan blocks); the decode-error half of `read_context` has none (design FM34, accepted).
- Red evidence: every red line that is not `pre-existing` is an assertion failure about the missing behavior (no Vision part, a declined Vision carried, an empty part, a malformed line accepted, a PermissionError traceback, phrases not found). The 9 `pre-existing (after T<n>)` claims (T4, T8, T9, T11-T14, T20) hold: replay confirms each now, and each rests on code an earlier task added or on code this change leaves alone (`read_return` for T20); M6-M8, M12 and M13 show the tests behind T8, T11 and T12 fail when that code goes. Note, not a finding: T15's title says it "relaxes the earlier S1 test", but tests/test_sdd.py has only additions; T15's test adds the S1 check that "Change: <id>" follows the instructions heading once.
- Coverage: not available (no coverage.py or pytest-cov installed). Read by hand: `read_context`'s `OSError` branch is exercised by REQ-STK-001.N13 and N14; its `UnicodeDecodeError` half has no scenario (accepted in design FM34); `if not path.is_file(): continue` by B9; `if titles:` by B10; the declined and empty Vision by B5 and B6.
- Code read against design.md: `interview_context` runs after the round checks and before `interview_parts`' content checks (N15); the Vision span is located with fences blanked and taken from the comment-stripped text (N11, the "## " line inside a fence); names are taken once, in front-matter order, from the items, and validated by `parse_capabilities` first, so no name can leave `specs/capabilities/`; the context is appended after `render()`, so no `{{…}}` in it is filled. The return-file layout block of the template is byte-for-byte as at HEAD.
- Method text (project rule 1), read as a stakeholder's chat would, against the approved Scope: examples and made-up situations come from the file's context, never a random use case; follow-ups after each answer, at the stakeholder's chosen depth, one or two unless they want more, the rest kept and raised later; the Check against current behavior block gives "already covered by <behavior>: do you want it changed to …?", calls the list partial and records an unmatched point as given; the interview opens with the three behavior questions, then situations to react to, then the eight areas as a private checklist asked near the end around a concrete case; proposal depth loosened to welcome "when X happens, the app should Y" while fields, screens, designs and exact values stay out; an answer read two ways is cleared with the stakeholder; the model and effort recommendation opens the file, with no model version; every area covered, skipped or left open before the read-back. The Privacy section and the return layout are unchanged, and a `Left open: <topic>` point is a valid point line (REQ-STK-010.B1). method/stakeholders.md §3 carries the restatement rule as scoped (beside the stakeholder's words, to affirm only, never to choose a reading; an ambiguous point goes to the product owner as written; nothing stores or checks it) and the reconciliation of a `Left open:` point; §1 lists the new parts and refusals. Findings F1 to F3 below.
- Release figures: README status 1.8.0 and its sentence, roadmap row 0044 "done (1.8.0)", 971 tests (matches the run), sdd.py 4,731 lines ("about 4,700"), 20 commands (no command added); RELEASE_NOTES 1.8.0: 5 requirements (2 modified, 3 new) and the Behavior entries match the spec and the code; SKILL.md metadata.version 1.8.0; method/format.md describes the new parts as the code writes them. Finding F4 below.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-STK-001.S1 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change | pass | yes |
| REQ-STK-001.S5 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S5_B7_vision_and_current_behavior_after_the_terms | pass | yes |
| REQ-STK-001.S6 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S6_B9_B10_B11_current_behavior_per_capability | pass | yes |
| REQ-STK-001.N9 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_001_N9_an_uncovered_interview_with_a_private_detail_prints_both_and_the_first_error | pass | yes |
| REQ-STK-001.N10 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N10_a_defect_change_at_spec_approved_gets_the_status_error | pass | yes |
| REQ-STK-001.S2 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change | pass | yes |
| REQ-STK-001.N1 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N1_an_intent_holding_only_the_template_comment_is_refused | pass | yes |
| REQ-STK-001.N2 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N2_a_scope_holding_only_the_template_comment_is_refused | pass | yes |
| REQ-STK-001.N7 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N7_an_uncovered_interview_is_refused_with_its_topic_line | pass | yes |
| REQ-STK-001.N8 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N8_a_change_with_no_topics_section_is_refused | pass | yes |
| REQ-STK-001.N12 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_N12_a_malformed_capabilities_line_is_refused | pass | yes |
| REQ-STK-001.N3 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N3_a_round_after_approve_intent_is_refused | pass | yes |
| REQ-STK-001.N4 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N4_a_feature_change_at_spec_approved_gets_the_status_error | pass | yes |
| REQ-STK-001.N5 | tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N5_a_defect_draft_is_refused | pass | yes |
| REQ-STK-001.N11 | tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_001_N11_the_interview_after_the_close_is_refused | pass | yes |
| REQ-STK-001.N6 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_N6_a_read_only_change_folder_gives_the_write_error | pass | yes |
| REQ-STK-001.N13 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_N13_an_unreadable_living_spec_is_refused | pass | yes |
| REQ-STK-001.N14 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_N14_an_unreadable_constitution_is_refused | pass | yes |
| REQ-STK-001.N15 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_N15_a_read_error_comes_before_the_intent_check | pass | yes |
| REQ-STK-001.S3 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S7_S3_a_second_run_rewrites_the_context_from_the_current_text (also StakeholderInterviewWriteTests.test_REQ_STK_001_S3_…) | pass | yes |
| REQ-STK-001.S7 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S7_S3_a_second_run_rewrites_the_context_from_the_current_text | pass | yes |
| REQ-STK-001.S4 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_S4_an_interview_at_clarifying_keeps_the_status | pass | yes |
| REQ-STK-001.B1 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B1_sources_and_the_stakeholders_answer_never_reach_the_file | pass | yes |
| REQ-STK-001.B2 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B2_no_terms_section_and_nothing_else_of_the_change_is_carried | pass | yes |
| REQ-STK-001.B3 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B3_an_html_comment_in_the_intent_is_not_carried | pass | yes |
| REQ-STK-001.B4 | tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B4_an_open_marker_in_the_scope_is_carried_and_does_not_refuse | pass | yes |
| REQ-STK-001.B5 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_B5_B6_B8_a_declined_empty_or_missing_vision_gives_no_part | pass | yes |
| REQ-STK-001.B6 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_B5_B6_B8_a_declined_empty_or_missing_vision_gives_no_part | pass | yes |
| REQ-STK-001.B7 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S5_B7_vision_and_current_behavior_after_the_terms | pass | yes |
| REQ-STK-001.B8 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_B5_B6_B8_a_declined_empty_or_missing_vision_gives_no_part | pass | yes |
| REQ-STK-001.B9 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S6_B9_B10_B11_current_behavior_per_capability | pass | yes |
| REQ-STK-001.B11 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S6_B9_B10_B11_current_behavior_per_capability | pass | yes |
| REQ-STK-001.B10 | tests/test_sdd.py::StakeholderContextTests.test_REQ_STK_001_S6_B9_B10_B11_current_behavior_per_capability | pass | yes |
| REQ-STK-002.N1 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N1_a_path_in_the_scope_is_refused | pass | yes |
| REQ-STK-002.N2 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N2_a_home_folder_path_in_the_intent_is_refused | pass | yes |
| REQ-STK-002.N3 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N3_a_drive_path_in_a_topic_answer_is_refused | pass | yes |
| REQ-STK-002.N4 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N4_an_email_address_in_a_topic_answer_is_refused | pass | yes |
| REQ-STK-002.N5 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N5_a_fenced_code_block_in_the_intent_is_refused | pass | yes |
| REQ-STK-002.N7 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N7_etc_hosts_in_the_scope_is_refused | pass | yes |
| REQ-STK-002.N8 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N8_a_path_in_backticks_is_refused_without_the_backticks | pass | yes |
| REQ-STK-002.N9 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N9_N11_a_private_detail_in_the_vision_is_refused | pass | yes |
| REQ-STK-002.N10 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N10_a_private_detail_in_a_requirement_title_is_refused | pass | yes |
| REQ-STK-002.N11 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N9_N11_a_private_detail_in_the_vision_is_refused | pass | yes |
| REQ-STK-002.N6 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N6_a_refused_second_run_leaves_the_first_file_unchanged | pass | yes |
| REQ-STK-002.N12 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N12_a_detail_added_to_the_vision_after_a_first_run_refuses_the_second | pass | yes |
| REQ-STK-002.B1 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass | pass | yes |
| REQ-STK-002.B2 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B2_two_findings_in_one_scope_print_two_lines_and_one_error | pass | yes |
| REQ-STK-002.B4 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B4_a_two_segment_product_route_is_refused_like_a_path | pass | yes |
| REQ-STK-002.B3 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass | pass | yes |
| REQ-STK-002.B5 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B5_B6_harmless_slashes_pass_and_findings_of_two_parts_both_print | pass | yes |
| REQ-STK-002.B6 | tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B5_B6_harmless_slashes_pass_and_findings_of_two_parts_both_print | pass | yes |
| REQ-STK-008.S1 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_008_S1_REQ_STK_001_S1_the_model_recommendation_comes_before_the_first_step | pass | yes |
| REQ-STK-009.S1 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S1_S2_S3_behavior_questions_in_the_apps_context_and_the_checklist | pass | yes |
| REQ-STK-009.S2 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S1_S2_S3_behavior_questions_in_the_apps_context_and_the_checklist | pass | yes |
| REQ-STK-009.S3 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S1_S2_S3_behavior_questions_in_the_apps_context_and_the_checklist | pass | yes |
| REQ-STK-009.S4 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth | pass | yes |
| REQ-STK-009.S5 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth | pass | yes |
| REQ-STK-009.S6 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth | pass | yes |
| REQ-STK-009.S8 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth | pass | yes |
| REQ-STK-009.S7 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth | pass | yes |
| REQ-STK-009.B1 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_009_B1_no_context_part_and_the_examples_come_from_the_intent_and_the_scope | pass | yes |
| REQ-STK-010.S1 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage | pass | yes |
| REQ-STK-010.S2 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage | pass | yes |
| REQ-STK-010.S3 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage | pass | yes |
| REQ-STK-010.S4 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage | pass | yes |
| REQ-STK-010.S5 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage | pass | yes |
| REQ-STK-010.B1 | tests/test_sdd.py::StakeholderInstructionTests.test_REQ_STK_010_B1_a_return_with_a_left_open_point_is_stored_unchanged | pass | yes |

Findings:
- F1 (method text, self-consistency) templates/stakeholder-interview.md, Check against current behavior: "never say the app lacks a behavior, and never tell them something is missing". The second half goes beyond REQ-STK-009 ("never telling the stakeholder the app lacks a behavior") and, read on its own, forbids the chat to point out what the Intent or Scope does not mention, which is exactly checklist area 2 ("What is missing from the intent or the scope") and a natural follow-up ("the Scope says nothing about refunds: does that matter to you?"). → fix the wording, e.g. "never tell them the app is missing something" (the tested phrase "never say the app lacks" stays).
- F2 (method text, Scope "examples drawn from the app and the change, never random use cases") templates/stakeholder-interview.md, Interview: the reaction pattern "A guest wants X; the app would do Y. Is that right?" carries "guest", a word of the old checkout examples, into every project's interview; a chat for another app may echo it, the very pilot complaint this change answers. → fix: a neutral pattern, e.g. "Someone wants X; the app would do Y. Is that right?", or "<a user from the context> wants X".
- F3 (method text, self-consistency) templates/stakeholder-interview.md: Follow-ups says a topic "that you did not get to before the end, is left open, never dropped (see Points)", and the "Never invent an answer" bullet points to "the left-open point described under Points"; but Points makes a `Left open: <topic>` point only of "a topic they set aside after an offered follow-up, and a checklist area they choose to leave open". A topic the chat kept for later and never reached is not in that list, so the two sections disagree on the case REQ-STK-010 names ("not taken up before the read-back"). The "Never invent an answer" bullet is also one unwrapped line (line 112), unlike the rest of the file. → fix: add "or one you did not get to" to the Points sentence, and rewrap the line.
- F4 (wrong fact, release notes) RELEASE_NOTES.md 1.8.0 says the pilot interview "lost topics set aside". The pilot feedback (proposal Intent and the `why` topic) says the questions were too wide, the examples random, topics the interviewee raised left unexplored, and the chat knew too little about the app; nothing says topics set aside were lost. → fix the sentence to the pilot's findings, e.g. "asked wide questions with invented use cases, left topics the stakeholder raised unexplored, and knew too little about the app".

Verdict: GAPS — 4 findings, all text fixes with no behavior change (F1 to F3 in the interview template, F4 in RELEASE_NOTES.md); no gap for a task: every scenario yes, tests 971 passed, check OK, replay 20 confirmed, mutate 14 caught

### Round 2

- Date: 2026-12-09 · Verifier: subagent (strong)
- Scope of the round: the operator chose to fix F1 to F4; the Implementer changed only templates/stakeholder-interview.md and RELEASE_NOTES.md (sdd.py and tests/test_sdd.py are as in round 1: same diff against HEAD, 61 and 378 lines).
- Tests: `python3 -m tests.junit_run tests.test_sdd` (`sdd.py test full`) → result: 971 passed, 0 failed, 0 errors, 0 skipped (971 tests) in 65.3s
- Check: `sdd.py check --stage verify` → result: OK
- Replay: not rerun; no code or test changed since round 1 (replay: 20 confirmed, 0 mismatch, 0 skipped)
- Mutate: `sdd.py mutate` → mutate: 14 caught, 0 survived or invalid
- F1 fixed: Check against current behavior now reads "never say the app lacks a behavior, and never tell them the app is missing something"; it no longer touches checklist area 2.
- F2 fixed: the reaction pattern reads "Someone wants X; the app would do Y. Is that right?"; no "guest" is left in the template.
- F3 fixed: Points now makes a `Left open: <topic>` point of "a topic they set aside after an offered follow-up, a topic you never got to before the end, and a checklist area they choose to leave open", matching Follow-ups and the "Never invent an answer" exception; that bullet is rewrapped and no template line is over 78 characters.
- F4 fixed: the 1.8.0 entry now says the pilot reported questions too wide, examples not from the app, topics left unexplored and too little context about the app, as the proposal's Intent and `why` topic say. Cosmetic, not a finding: one source line of that paragraph is longer than the rest (it renders the same).
- No regression: every phrase REQ-STK-008 to REQ-STK-010 quote is still found (the suite above); the Privacy section and the return-file layout are byte-for-byte as at HEAD; the other sections of the template and the rest of the release notes are as in round 1. All 67 scenarios stay `yes` (round 1 matrix).

Verdict: PASS — F1 to F4 fixed, every scenario yes, tests 971 passed, check OK, replay 20 confirmed (round 1, no code change since), mutate 14 caught
