<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-04 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 823 passed, 0 failed, 0 errors, 0 skipped (823 tests) in 64.5s
- Check: `sdd.py check --stage verify` → result: FAIL, 6 errors: REQ-UIK-007.S3, B1, B2 and REQ-UIK-008.S4, S5, B4: no test names this scenario (finding F1); 12 warnings (11 pre-existing tasks with no red run, the Verifier line)
- Replay: `sdd.py replay --base HEAD` → replay: 5 confirmed, 9 mismatch, 0 skipped (finding F3)
- Mutate: `sdd.py mutate` → mutate: 4 caught, 0 survived or invalid
- Coverage: not available (coverage.py is not installed). Read by hand: the new branches are the UI check's missing, empty, declined and other-text cases in `constitution_section_error`, `ui_declined` and the status condition; each is reached by a scenario test and broken by M1-M4. No uncovered error branch.
- Red evidence: T1 ('## UI' not found), T3 (0 != 1, approved) and T7 (0 != 1, no line) are real assertion failures about the behavior. The pre-existing reasons hold: sdd.py at the base reads no UI section, so the approval, the gates, `ui setup`, `check` and `status --json` cannot react to it, and the fingerprint covers the whole body (T6). Their tests fail at the base only because the fixture needs T1's template (F3).
- Method text (project rule 1, reviewed against design.md "Method changes" and the operator's words in proposal.md): ui.md "Set up", propose step 5, init steps 1, 6 and 8, SKILL.md, interview's `ui` topic, format.md "Vision, Domain and UI" and ultra.md "Pauses" all say that the standard is the default for every screen, set up first; that the only opt-out is a "declined" the operator records under `## UI`; that the agent never declines or skips set-up on its own; and that a project with no screens is never asked. Setup never changing the approved theme or components rests on REQ-UIK-001 N3, N4 and REQ-UIK-004, unchanged (ui.md says so). No tool check the operator kept out is reintroduced: the code adds only the shape check at `approve constitution` and one status line; no gate block, no UI lint at verify, no report of files outside the UI folder. Finding F5: the roles and phases that build screens don't carry the default.
- Release (rule 9): SKILL.md 1.6.0 (main and tag at 1.5.0); README 1.6.0, 823 tests (809 + 14, matches the run), "about 4,100 lines" (4,127), 18 commands (no new command), roadmap row 0041 done (1.6.0). RELEASE_NOTES: 2 requirements, 20 scenarios (REQ-UIK-007: 9, REQ-UIK-008: 11) and 14 tasks are right; one sentence is wrong (finding F4).

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-007.S1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S1_init_writes_an_empty_ui_section_after_the_domain | pass | yes |
| REQ-UIK-007.S2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes |
| REQ-UIK-007.S3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes (not named for check: F1) |
| REQ-UIK-007.N1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N1_other_text_in_the_ui_section_is_refused_and_nothing_changes | pass | yes |
| REQ-UIK-007.N2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N2_a_reason_after_declined_is_refused | pass | yes |
| REQ-UIK-007.S4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S4_a_constitution_without_the_ui_heading_is_reapproved | pass | yes |
| REQ-UIK-007.N3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N3_an_edited_ui_section_is_a_constitution_change | pass | yes |
| REQ-UIK-007.B1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes (not named for check: F1) |
| REQ-UIK-007.B2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes (not named for check: F1) |
| REQ-UIK-008.S1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S1_status_prints_the_declined_line | pass | yes |
| REQ-UIK-008.S2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S2_S5_check_never_reports_the_ui_choice | pass | weak: "no line mentions the UI choice" checks fixed strings and lowercase "ui:" only; "no warning added" is compared only with the declined case (F2) |
| REQ-UIK-008.S3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S3_S4_status_says_nothing_about_a_missing_or_empty_ui_section | pass | yes |
| REQ-UIK-008.S4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S3_S4_status_says_nothing_about_a_missing_or_empty_ui_section | pass | weak: "no note about the UI" is not asserted for the just-initialized project; not named for check (F1, F2) |
| REQ-UIK-008.S5 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S2_S5_check_never_reports_the_ui_choice | pass | weak: as S2 for "no line mentions the UI choice"; not named for check (F1, F2) |
| REQ-UIK-008.N1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_N1_status_json_is_unchanged_by_the_ui_section | pass | yes |
| REQ-UIK-008.B1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B1_the_declined_line_sits_beside_the_design_line | pass | yes |
| REQ-UIK-008.B2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B2_ui_setup_ignores_the_declined_section | pass | yes |
| REQ-UIK-008.B3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B3_B4_approve_plan_ignores_the_ui_section | pass | yes |
| REQ-UIK-008.B4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B3_B4_approve_plan_ignores_the_ui_section | pass | yes (not named for check: F1) |
| REQ-UIK-008.B5 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B5_check_without_a_change_says_nothing_about_the_ui_choice | pass | weak: "no line mentions the UI choice" as S2 (no-warning and result: OK are asserted) (F2) |

Findings:
- F1 (weak test) REQ-UIK-007.S3, B1, B2 and REQ-UIK-008.S4, S5, B4: the combined tests cover the behavior but the file never names these scenarios in a form the scenario pattern matches, so `check --stage verify` fails → task T15.
- F2 (weak test) REQ-UIK-008.S2, S5, B5: `assert_no_ui_mention` checks fixed strings and a lowercase "ui:", so a `check` that prints "UI: the standard is the default for every screen" passes both tests (tried in a scratch copy: both OK). S2's "no warning added" is compared only with the declined case, so a warning added in both cases passes. REQ-UIK-008.S4: the S4 half doesn't assert "no note about the UI" (a status note printed only for an unapproved constitution passes it; the REQ-UIK-006 test catches that one) → task T16.
- F3 (evidence) the replay reports 9 mismatches: T2, T5, T6, T8, T9, T10, T12, T13 and T14 are marked `pre-existing` without `(after T1)`, but their tests need T1's template: `ui_comment()` finds no `## UI` (AttributeError) and `constitution_sections` asserts "section UI missing" at the base. The behavior claims hold. Their red lines need `pre-existing (after T1)`. The Implementer fixes this; the Verifier doesn't edit evidence.
- F4 (release text) RELEASE_NOTES 1.6.0 says "`status --json`, `check`, the gates and `ui setup` do not read the section". The gates do read it, through the constitution fingerprint: an edited section in an approved constitution refuses every gate (REQ-UIK-007.N3). Proposed: "do not refuse or warn because of it, apart from the existing 'the constitution changed since approval' refusal", as format.md already says. The release notes' "20 scenarios" is right; the prime's log note "the spec has 22" and the Spec Author's log lines "REQ-UIK-007 11 scenarios" / "22 in all" are wrong counts (9 + 11 = 20).
- F5 (method text) the default is written where a change is proposed (propose step 5, the interview's `ui` topic, init, SKILL.md, ui.md), but not where screens are built or a defect is fixed: `method/phases/implement.md`, `method/roles/implementer.md`, `method/phases/design.md` and `method/roles/architect.md` never point to `method/ui.md`, and `method/phases/bug.md` replaces the interview, so neither the `ui` topic nor propose step 5 runs for a defect that changes a screen. The operator's incident was an agent building a page, and in ultra each role runs as a subagent that reads its role file. Proposed: one line in roles/implementer.md (and phases/implement.md): a task that builds or changes a screen reads `method/ui.md` and builds only from the catalog; with no `design:` line and no "declined", stop, since set-up comes first (propose step 5). The same pointer in bug.md's intake. This is method text only; no tool check is added.

Notes:
- FM15-FM18 (UI error order, two `## UI` headings, a near-miss heading, "declined" in fenced code) are the design's accepted edge cases, as is the Known gaps line on a "declined" in a never-approved constitution; no action.
- The hand-made UI case (ui.md, propose step 5) offers "set up the standard, or record declined" as equal options; the design chose it, but saying the standard is recommended would match "the default go-to system always" more closely.

Verdict: GAPS — 5 findings (T15, T16 added for F1, F2; F3 evidence for the Implementer; F4 release text and F5 method text to fix)

### Round 2

- Date: 2026-12-04 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 823 passed, 0 failed, 0 errors, 0 skipped (823 tests) in 63.3s
- Check: `sdd.py check --stage verify` → result: OK; 13 warnings, all "pre-existing behavior, no red run" (T2, T4-T6, T8-T16)
- Replay: `sdd.py replay --base HEAD` → replay: 16 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 4 caught, 0 survived or invalid
- Extra mutants (scratch copy, not the working tree): `check` printing "UI: the standard is the default for every screen" fails the S2/S5 and B5 tests; `status` printing a UI note for a just-initialized project fails the S4 half of the S3/S4 test. Both round-1 survivors are now caught.
- Coverage: not available (coverage.py is not installed). The new branches (UI heading missing, empty, declined, other text; the status condition) are each reached by a scenario test and broken by M1-M4.
- Red evidence: T1, T3 and T7 are real assertion failures about the behavior. Every `pre-existing` line now carries `(after T1)`, `(after T3)` or `(after T7)`, and the replay confirms each one now. The reasons hold: sdd.py at the base reads no UI section, and the fingerprint already covers the whole body (T6).
- Round-1 fixes: F1 fixed (check names every scenario: docstrings and subTest labels in the four combined tests); F2 fixed (`assert_no_ui_mention` rejects "ui" and "user interface" in any case on every line; S2/S5 compare output and warnings with the same repository without the UI heading; the S4 half asserts no UI text); F3 fixed (replay 16/16); F4 fixed (RELEASE_NOTES: "do not refuse or warn because of it, apart from the existing 'the constitution changed since approval' refusal"; 16 tasks); F5 fixed (a screen pointer to `method/ui.md` in roles/implementer.md, phases/implement.md step 3, phases/design.md step 2, roles/architect.md Rules and the bug.md intake; ui.md and propose step 5 name the standard as the recommended choice for a hand-made UI).
- Method text (project rule 1), whole pass against design.md "Method changes" and proposal.md: the standard is the default for every screen and is set up first; the only opt-out is a `declined` the operator records under `## UI`; the agent never declines or skips set-up on its own; a project with no screens is never asked (init step 8 no longer asks). Must-never "setup changes the approved theme or components without a design approval" rests on REQ-UIK-001 N3/N4 and REQ-UIK-004, unchanged. No kept-out tool check comes back: the code adds only the shape check at `approve constitution` and one text status line.
- Release (rule 9): SKILL.md 1.6.0 (HEAD and tag at 1.5.0); README 1.6.0, 823 tests (809 at HEAD + 14), "about 4,100 lines" (4,127), 18 commands, roadmap row 0041 done (1.6.0); RELEASE_NOTES 1.6.0: 2 requirements, 20 scenarios (9 + 11), 16 tasks, 823 tests. All correct.
- Rule 6: no local paths or personal names in the diff or the change folder.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-007.S1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S1_init_writes_an_empty_ui_section_after_the_domain | pass | yes |
| REQ-UIK-007.S2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes |
| REQ-UIK-007.S3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes |
| REQ-UIK-007.N1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N1_other_text_in_the_ui_section_is_refused_and_nothing_changes | pass | yes |
| REQ-UIK-007.N2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N2_a_reason_after_declined_is_refused | pass | yes |
| REQ-UIK-007.S4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S4_a_constitution_without_the_ui_heading_is_reapproved | pass | yes |
| REQ-UIK-007.N3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_N3_an_edited_ui_section_is_a_constitution_change | pass | yes |
| REQ-UIK-007.B1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes |
| REQ-UIK-007.B2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved | pass | yes |
| REQ-UIK-008.S1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S1_status_prints_the_declined_line | pass | yes |
| REQ-UIK-008.S2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S2_S5_check_never_reports_the_ui_choice | pass | yes |
| REQ-UIK-008.S3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S3_S4_status_says_nothing_about_a_missing_or_empty_ui_section | pass | yes |
| REQ-UIK-008.S4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S3_S4_status_says_nothing_about_a_missing_or_empty_ui_section | pass | yes |
| REQ-UIK-008.S5 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_S2_S5_check_never_reports_the_ui_choice | pass | yes |
| REQ-UIK-008.N1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_N1_status_json_is_unchanged_by_the_ui_section | pass | yes |
| REQ-UIK-008.B1 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B1_the_declined_line_sits_beside_the_design_line | pass | yes |
| REQ-UIK-008.B2 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B2_ui_setup_ignores_the_declined_section | pass | yes |
| REQ-UIK-008.B3 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B3_B4_approve_plan_ignores_the_ui_section | pass | yes |
| REQ-UIK-008.B4 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B3_B4_approve_plan_ignores_the_ui_section | pass | yes |
| REQ-UIK-008.B5 | tests/test_sdd.py::ConstitutionUiTests.test_REQ_UIK_008_B5_check_without_a_change_says_nothing_about_the_ui_choice | pass | yes |

Findings: none open. Round-1 F1-F5 are fixed (above).

Notes (no action required to pass):
- N1 design.md "Method changes" and T14's `also:` still list only the first method files; the F5 pointers (roles/implementer.md, roles/architect.md, phases/implement.md, phases/design.md, phases/bug.md) are in RELEASE_NOTES and the execution log but not in the design. A one-line addition to "Method changes" would keep the design the full record.
- N2 The mini path's Planner (`method/roles/planner.md`) carries no screen pointer; a `mini` change reaches the UI step through the interview's `ui` topic (`quick` step 4) and the Implementer pointer, so the default still holds.
- N3 The pointers say "no `design:` line in `SDD status`": a UI set up but not yet approved shows the drift line instead, so an agent could run `ui setup` again; it refuses ("this project already has a UI"), so nothing is changed. Wording could say "no UI set up (`specs/ui.json`)".
- N4 The Implementer pointer makes `SDD ui setup` the task's first step instead of stopping (round 1 proposed a stop); this is a logged decision (execution log, 13:50:53Z) and belongs in the ultra findings report.
- N5 REQ-UIK-008 names approve spec and approve results among the commands that don't refuse; only approve plan has scenarios (B3, B4). No code path reads the section, and the Critic accepted the scenario set.
- FM15-FM18 and the Known gaps line on a never-approved "declined" remain the design's accepted edge cases.

Verdict: PASS
