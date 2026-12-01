<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-01 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 665 passed, 0 failed, 0 errors, 0 skipped (665 tests) in 59.0s
- Check: `sdd.py check --stage verify` → FAIL, 11 errors, all "no test names this scenario" for scenarios proved inside a grouped test (F1); 27 warnings (26 pre-existing tasks, Verifier line not yet written)
- Replay: `sdd.py replay --base HEAD` (the change is uncommitted on top of HEAD) → replay: 62 confirmed, 1 mismatch, 0 skipped (T62, F3)
- Mutate: `sdd.py mutate` → mutate: 73 caught, 0 survived or invalid
- Coverage: not available (coverage.py is not installed)
- UI standard (rule 1): a fresh `ui setup web` from the development copy, packages reused from the builder's scratch install: `tsc --noEmit` OK, `eslint .` OK, `prettier --check .` OK, `next build` OK (gallery and the six template pages prerendered); after approving, removing `.next/`, `node_modules/`, `next-env.d.ts` and `*.tsbuildinfo` left no drift.
- Rule 2: the new sdd.py code imports nothing new and starts no process; S2 patches Popen, run and os.system. Rule 6: no local paths, hosts or personal names in the changed or new files. Rule 9: 1.2.0 in SKILL.md `metadata.version` and in `ui/manifest.json`.
- Pre-existing tasks (26): each reason holds by reading; each claimed behavior is broken by a caught mutation (M4, M12, M31–M45, M52, M57, M61, M68, M69) or, for T39–T46 and T63, by the same analyze() or ui_state() line that M52, M42–M44 and M73 break, and the test asserts the whole Then. Sound.
- Contracts: set-up, update and approve design errors come in the contract's order; the fingerprint encoding (`path NUL f<len> NUL bytes`, `path NUL r NUL`, sorted, kept paths once) is recomputed independently in the tests; set-up and update are all or nothing (N10, N7, including a killed run). FM1–FM26 match their scenarios; FM20, FM23, FM24 N/A hold (FM23 is also exercised by N2's 1.10.0 vs 1.9.0).

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-001.S1 | UiSetupTests::test_REQ_UIK_001_S1_B1_sets_up_every_shipped_file | pass | yes |
| REQ-UIK-001.B1 | same test (B1 half) | pass | yes; ID not named (F1) |
| REQ-UIK-001.S2 | UiSetupRefusalTests::test_REQ_UIK_001_S2_installs_nothing_and_runs_nothing | pass | yes |
| REQ-UIK-001.N1 | UiSetupRefusalTests::test_REQ_UIK_001_N1_a_folder_is_required | pass | yes |
| REQ-UIK-001.N2 | UiSetupRefusalTests::test_REQ_UIK_001_N2_folder_must_be_inside_the_project | pass | yes |
| REQ-UIK-001.N3 | UiSetupRefusalTests::test_REQ_UIK_001_N3_a_folder_that_is_not_empty | pass | yes |
| REQ-UIK-001.N4 | UiSetupRefusalTests::test_REQ_UIK_001_N4_a_second_ui_is_refused | pass | yes |
| REQ-UIK-001.N5 | UiSetupRefusalTests::test_REQ_UIK_001_N5_not_initialized | pass | yes |
| REQ-UIK-001.N6 | UiSetupRefusalTests::test_REQ_UIK_001_N6_a_manifest_file_the_standard_does_not_ship | pass | yes |
| REQ-UIK-001.N7 | UiSetupRefusalTests::test_REQ_UIK_001_N7_a_file_is_not_a_folder | pass | yes |
| REQ-UIK-001.N8 | UiSetupRefusalTests::test_REQ_UIK_001_N8_folder_must_be_outside_specs | pass | yes |
| REQ-UIK-001.N9 | UiSetupRefusalTests::test_REQ_UIK_001_N9_a_shipped_file_that_does_not_match_the_manifest | pass | yes |
| REQ-UIK-001.N10 | UiSetupRefusalTests::test_REQ_UIK_001_N10_set_up_is_all_or_nothing | pass | yes |
| REQ-UIK-002.S1 | DesignApproveTests::test_REQ_UIK_002_S1_B1_B2_approve_records_row_fingerprint_and_changed_files | pass | yes |
| REQ-UIK-002.B1 | same test (B1 part) | pass | yes; ID not named (F1) |
| REQ-UIK-002.B2 | same test (B2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-002.S2 | DesignApproveTests::test_REQ_UIK_002_S2_re_approval_after_a_change | pass | yes |
| REQ-UIK-002.N1 | DesignApproveTests::test_REQ_UIK_002_N1_no_evidence_is_refused_with_exit_1_at_every_gate | pass | yes |
| REQ-UIK-002.N2 | DesignApproveTests::test_REQ_UIK_002_N2_nothing_changed_since_approval | pass | yes |
| REQ-UIK-002.N3 | DesignApproveTests::test_REQ_UIK_002_N3_no_ui_is_set_up | pass | yes |
| REQ-UIK-002.N4 | DesignApproveTests::test_REQ_UIK_002_N4_the_design_profile_is_missing | pass | yes |
| REQ-UIK-002.N5 | DesignApproveTests::test_REQ_UIK_002_N5_the_ui_record_is_missing | pass | yes |
| REQ-UIK-003.S1 | DesignDriftTests::test_REQ_UIK_003_S1_status_names_the_theme_and_json_has_design_drift | pass | yes |
| REQ-UIK-003.S2 | DesignDriftTests::test_REQ_UIK_003_S2_check_reports_drift_as_an_error_naming_the_theme | pass | yes |
| REQ-UIK-003.S3 | DesignDriftTests::test_REQ_UIK_003_S3_restoring_the_theme_clears_the_drift | pass | yes |
| REQ-UIK-003.S4 | DesignDriftTests::test_REQ_UIK_003_S4_next_prints_only_the_design_line | pass | yes |
| REQ-UIK-003.N1 | DesignDriftTests::test_REQ_UIK_003_N1_status_names_an_added_project_component | pass | yes |
| REQ-UIK-003.N2 | DesignDriftTests::test_REQ_UIK_003_N2_check_names_a_changed_shipped_file | pass | yes |
| REQ-UIK-003.N3 | DesignDriftTests::test_REQ_UIK_003_N3_check_names_a_removed_shipped_file | pass | yes |
| REQ-UIK-003.N4 | DesignDriftTests::test_REQ_UIK_003_N4_check_says_the_design_profile_is_missing | pass | yes |
| REQ-UIK-003.N5 | DesignDriftTests::test_REQ_UIK_003_N5_status_names_a_changed_project_component | pass | yes |
| REQ-UIK-003.N6 | DesignDriftTests::test_REQ_UIK_003_N6_status_names_a_removed_project_component | pass | yes |
| REQ-UIK-003.N7 | DesignDriftTests::test_REQ_UIK_003_N7_a_rewritten_base_names_the_ui_record_and_the_file | pass | yes |
| REQ-UIK-003.N8 | DesignDriftTests::test_REQ_UIK_003_N8_check_says_the_ui_record_is_missing | pass | yes |
| REQ-UIK-003.N9 | DesignDriftTests::test_REQ_UIK_003_N9_check_names_a_component_added_anywhere_in_the_folder | pass | yes |
| REQ-UIK-003.N10 | DesignDriftTests::test_REQ_UIK_003_N10_an_unreadable_ui_record_is_drift | pass | yes |
| REQ-UIK-003.N11 | DesignDriftTests::test_REQ_UIK_003_N11_an_unreadable_approvals_file_is_an_error | pass | yes |
| REQ-UIK-003.B1 | DesignDriftTests::test_REQ_UIK_003_B1_a_one_character_edit_to_a_shipped_file_is_drift | pass | yes |
| REQ-UIK-003.B3 | DesignDriftTests::test_REQ_UIK_003_B3_B2_junk_lock_packages_build_output_and_pages_never_count | pass | yes |
| REQ-UIK-003.B2 | same test (B2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-004.S1 | DesignGateTests::test_REQ_UIK_004_S1_S2_S3_gates_pass_with_an_approved_design | pass | yes |
| REQ-UIK-004.S2 | same test (S2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-004.S3 | same test (S3 part) | pass | yes; ID not named (F1) |
| REQ-UIK-004.N1 | DesignGateTests::test_REQ_UIK_004_N1_approve_plan_refuses_with_drift | pass | yes |
| REQ-UIK-004.N2 | DesignGateTests::test_REQ_UIK_004_N2_approve_results_refuses_with_drift | pass | yes |
| REQ-UIK-004.N3 | DesignGateTests::test_REQ_UIK_004_N3_archive_refuses_with_drift | pass | yes |
| REQ-UIK-004.N4 | DesignGateTests::test_REQ_UIK_004_N4_a_missing_design_profile_refuses_the_gates | pass | yes |
| REQ-UIK-004.N5 | DesignGateTests::test_REQ_UIK_004_N5_a_never_approved_ui_refuses_the_gates | pass | yes |
| REQ-UIK-004.N6 | DesignGateTests::test_REQ_UIK_004_N6_a_missing_ui_record_with_approval_rows_refuses_the_gates | pass | yes |
| REQ-UIK-004.N7 | DesignGateTests::test_REQ_UIK_004_N7_both_reasons_when_the_constitution_also_changed | pass | yes |
| REQ-UIK-004.N8 | DesignGateTests::test_REQ_UIK_004_N8_an_unreadable_ui_record_refuses_the_gates_with_no_traceback | pass | yes |
| REQ-UIK-004.B1 | DesignGateTests::test_REQ_UIK_004_B1_B2_new_and_approve_constitution_are_not_blocked | pass | yes |
| REQ-UIK-004.B2 | same test (B2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-005.S1 | UiUpdateTests::test_REQ_UIK_005_S1_B1_B2_update_replaces_unchanged_files_keeps_and_flags_changed_ones | pass | yes |
| REQ-UIK-005.B1 | same test (B1 part) | pass | yes; ID not named (F1) |
| REQ-UIK-005.B2 | same test (B2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-005.S2 | UiUpdateTests::test_REQ_UIK_005_S2_approving_the_design_clears_the_review_list | pass | yes |
| REQ-UIK-005.S3 | UiUpdateTests::test_REQ_UIK_005_S3_update_keeps_a_file_the_new_version_no_longer_ships | pass | yes |
| REQ-UIK-005.S4 | UiUpdateTests::test_REQ_UIK_005_S4_update_keeps_a_project_file_at_a_new_shipped_path_and_flags_the_clash | pass | yes |
| REQ-UIK-005.S5 | UiUpdateTests::test_REQ_UIK_005_S5_update_does_not_re_add_an_approved_deletion | pass | yes |
| REQ-UIK-005.N1 | UiUpdateTests::test_REQ_UIK_005_N1_same_version_and_manifest_is_already_up_to_date | pass | yes |
| REQ-UIK-005.N2 | UiUpdateTests::test_REQ_UIK_005_N2_refuse_an_installed_standard_older_than_the_projects | pass | yes |
| REQ-UIK-005.N3 | UiUpdateTests::test_REQ_UIK_005_N3_refuse_update_when_no_ui_is_set_up | pass | yes |
| REQ-UIK-005.N4 | UiUpdateTests::test_REQ_UIK_005_N4_refuse_update_when_a_manifest_file_is_not_shipped | pass | yes |
| REQ-UIK-005.N5 | UiUpdateTests::test_REQ_UIK_005_N5_refuse_update_while_the_design_has_unapproved_changes | pass | yes |
| REQ-UIK-005.N6 | UiUpdateTests::test_REQ_UIK_005_N6_refuse_update_when_the_design_profile_is_missing | pass | yes |
| REQ-UIK-005.N7 | UiUpdateTests::test_REQ_UIK_005_N7_update_is_all_or_nothing_when_a_write_fails | pass | weak: "the second run exits 0" is not asserted for the failed 1.3.0 update (F2) |
| REQ-UIK-005.B3 | UiUpdateTests::test_REQ_UIK_005_B3_refuse_update_with_drift_even_at_the_current_version | pass | yes |
| REQ-UIK-005.B4 | UiUpdateTests::test_REQ_UIK_005_B4_a_kept_removed_upstream_file_is_watched_as_a_project_component | pass | yes |
| REQ-UIK-005.B5 | UiUpdateTests::test_REQ_UIK_005_B5_same_version_with_a_changed_manifest_is_an_update | pass | yes |
| REQ-UIK-006.S1 | NoUiTests::test_REQ_UIK_006_S1_S2_B1_a_project_without_a_ui_sees_no_design_line_and_no_refusal | pass | yes |
| REQ-UIK-006.S2 | same test (S2 part) | pass | yes; ID not named (F1) |
| REQ-UIK-006.B1 | same test (B1 part) | pass | yes; ID not named (F1) |
| REQ-UIK-006.N1 | NoUiTests::test_REQ_UIK_006_N1_check_reports_nothing_about_a_design_without_a_ui | pass | yes |

Findings:
- F1 (check) 11 scenarios proved inside grouped tests are not named by any test, so `check --stage verify` fails and the change can't be marked verified → task T64.
- F2 (weak test) REQ-UIK-005.N7 never asserts that rerunning the failed 1.3.0 update exits 0 → task T65.
- F3 (red evidence) replay: T62 "red claimed, but the test passes at the base". T62 is a guard (projects without a UI behave as before), so it passes at the base by design; its red was the forced-drift run the approved plan prescribed, and M73 is caught. Recommend accepting it as recorded.
- F4 (spec gap) a UI record that is valid JSON with wrong field types crashes status and check with a traceback (`"review": ["x"]` → AttributeError, `"kept": 5` → TypeError), and a hand-edited `folder` outside the project (`../../x`, `/`) is walked and read. REQ-UIK-003 says an unreadable record is drift "without crashing", but its scenario covers only "{not json". A) amend now: a scenario for a wrongly typed or escaping record, and a task; B) accept as a known gap (`sdd amend`) → awaiting the operator.
- F5 (observation, not blocking) RELEASE_NOTES.md's intro still says "every push raises MINOR", which amended rule 9 no longer says; change 0019 owns the versioning text.

Verdict: GAPS — 4 findings (T64, T65 added; F3 to accept; F4 awaiting the operator)

### Round 2 — 2026-12-01

- Date: 2026-12-01 · Verifier: subagent (strong)
- Tests: `sdd.py test full` → result: 667 passed, 0 failed, 0 errors, 0 skipped (667 tests) in 52.9s
- Check: `sdd.py check --stage verify` → OK (no errors; warnings are the pre-existing tasks only)
- Replay: `sdd.py replay --base HEAD` → replay: 64 confirmed, 2 mismatch, 0 skipped (T62 as in round 1; T65, see R2-F2)
- Mutate: `sdd.py mutate` → mutate: 75 caught, 0 survived or invalid (M74, M75 caught)
- Coverage: not available
- Code changes since round 1: only `ui_record_shaped` and `ui_folder_inside` and their use in `ui_state`. A record with a wrongly typed field, or a folder that is absolute, empty or resolves outside the project, is now the "UI record can't be read" problem, and the folder is not walked. Probed again: `"review": ["x"]` and `"folder": "/"` → drift line, no traceback. Nothing else in sdd.py changed.
- T64: the 7 grouped tests name each ID in a docstring; check finds all 74 scenarios. REQ-UIK-001.B1, 002.B1, 002.B2, 003.B2, 004.S2, 004.S3, 004.B2, 005.B1, 005.B2, 006.S2, 006.B1 → yes.
- T65: `test_REQ_UIK_005_N7_rerunning_the_failed_update_exits_0_and_applies_it` fails the 3rd copy, then reruns the same 1.3.0 update: exit 0, not "already up to date", record 1.3.0, dialog and rating written. REQ-UIK-005.N7 → yes.
- T66: `test_REQ_UIK_003_N10_a_malformed_ui_record_is_unreadable_drift` covers 11 bad records (each wrong type, `/`, an absolute path inside the project, outside paths, `web/../../x`). Each one must give status exit 0 and check exit 1, name the unreadable record, have no traceback and rewrite nothing, and `design_entries` must never be called. REQ-UIK-003.N10 → yes.
- F5: the RELEASE_NOTES.md intro now states the amended rule 9. Closed.

Findings:
- R2-F1 (accept, as round-1 F3) T62's red was the forced-drift run of a guard, so it passes at the base by design.
- R2-F2 (accept) T65's red says `pre-existing` with no `(after T<n>)`, so replay checks it at the base, where `ui update` doesn't exist. The behavior came from T61 (`after T61`). This is a bookkeeping slip; the test is sound.
- R2-F3 (note for the operator) round-1 F4 was settled by the orchestrator within REQ-UIK-003.N10's statement ("either file can't be read … without crashing"), with no amendment. The behavior fits that statement.

Verdict: PASS
