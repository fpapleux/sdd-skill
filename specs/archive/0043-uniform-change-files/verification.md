<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results). -->

## Verification

- Date: 2026-12-08 · Verifier: subagent (strong)
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 951 passed, 0 failed, 0 errors, 0 skipped (951 tests) in 63.3s. Components: CHG 25 passed, PRP 27 passed, EVD 114 passed.
- Check: `sdd.py check --stage verify` → result: FAIL, 5 errors: REQ-CHG-001.N2, REQ-CHG-001.N3, REQ-CHG-002.S2, REQ-CHG-003.S4, REQ-CHG-003.B2: no test names this scenario (finding F1); 26 warnings (25 pre-existing tasks with no red run, the Verifier line, written now).
- Replay: `sdd.py replay --base d2fd3ff` (HEAD; the change is uncommitted) → replay: 26 confirmed, 3 mismatch, 0 skipped (T4: findings F2; T29, T30: F3)
- Mutate: `sdd.py mutate` → mutate: 15 caught, 0 survived or invalid
- Extra mutants (scratch copy, CHG tests): caught: nothing-to-move line, `require_init` in migrate, B2 template fill, mini execution-log creation, the active change touched, continuing after a failed change, the design label on a routed design.md. Survived: removing the unlink of created files and of the temp file in `migrate_change` (F4); `missing = []` and dropping the execution-log creation for an earlier standard change (F5); a fence closed by the other fence marker, an existing `clarifications.md` not refused (`open(..., "xb")` still refuses to overwrite, so no text is lost), and the label after a last line with no ending (accepted edge cases, see Notes).
- Coverage: coverage.py is not installed. Line coverage with the standard library's `trace` over UniformNewTests, UniformReadTests and MigrateTests: every new line of sdd.py runs except the put-back loop of `migrate_change` (error branch: missing scenario → F4) and `add_proposal_label`'s branch for a last line with no ending (a spec.md that ends on its title or front matter with no newline; reachable, accepted edge case).
- Red evidence: T1 (Lists differ: the earlier mini layout), T5 (status shows size None, plan gate fails), T12 (0 != 1, no both-spec error) and T17 (no migrate command) are real failures about the behavior. T2 and T14 are confirmed pre-existing at the base. T3, T6-T11, T13, T15, T16 hold: each behavior comes from T1's or T5's code with nothing added (read in the code; replay confirms each now), and M1 (main_file order) breaks the tests of T5, T7, T9, T10, T13 and T15 (T3, T6, T8, T11, T16 read an earlier layout, a folder with no spec.md, or the size refusal, which the base already gave the same way). T4's claim holds (M1 breaks its test too) but is recorded before T5 (F2). T18-T27 (workaround: all of migrate written under T17's red): checked by M6-M15 and the extra mutants above; every rule is caught except the put-back after a partial write, so T25's reason ("M8 proves it") is half sound: M8 changes only the message (F4). T29, T30: the restated PRP and EVD scenarios pass in the component runs (F3 for the missing test lines).
- Q2 check (proposal Open questions): `specs/` copied to a scratch folder with no git; the development `sdd.py --root <scratch> migrate` → exit 0, "moved 27 change(s); specs/archive/ unchanged" (19 earlier mini, 8 earlier standard, 0043 included). For each mini draft, every line of the old spec.md is in exactly one of the six files, byte for byte and in its order, with only the two labels added; for each standard draft, spec.md holds spec-delta.md's bytes and every other file is unchanged; 7 standard drafts (0010, 0013-0018) had no execution-log.md and got one with the header only; 0042's solution.md is unchanged. Every file outside specs/changes/ (archive included) is byte-for-byte unchanged. The development `check --change` of all 27 changes and `status` print the same output before and after the move (0043's 1.7.0 spec_hash and intent_hash still match). A second migrate prints "nothing to move". A run with a dangling symlink in place of a mini draft's verification.md removed the four files already written and left spec.md as it was (the put-back works; F4 is about the test).
- Archive: `git status` and `git diff HEAD -- specs/archive` are empty and nothing is untracked there: specs/archive/ is byte-for-byte unchanged.
- One layout in the docs (project rule 1): SKILL.md, method/format.md, overview.md, phases (design, specify, tasks, quick, propose), roles (planner, spec-critic), interview.md, stakeholders.md, templates/change/ and README describe the seven files for every size, with "mini:" labels where the content differs; every mention of a one-file mini or of spec-delta.md is marked as an earlier layout. Two committed docs outside that list still describe the two layouts (F7). README's numbers and roadmap are not updated (F6). RELEASE_NOTES 1.8.0 counts are right (7 requirements, 90 scenarios, 29 tasks, 951 tests).

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-CHG-001.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes |
| REQ-CHG-001.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (not named for check: F1) |
| REQ-CHG-001.N3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (not named for check: F1) |
| REQ-CHG-001.S4 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft | pass | yes |
| REQ-CHG-001.B1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.B2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes (not named for check: F1) |
| REQ-CHG-002.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-002.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-003.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes |
| REQ-CHG-003.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes (not named for check: F1) |
| REQ-CHG-003.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements | pass | yes |
| REQ-CHG-003.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N4_mini_has_a_single_gate | pass | yes |
| REQ-CHG-003.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes |
| REQ-CHG-003.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes (not named for check: F1) |
| REQ-CHG-004.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-004.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes (the test approves with the new code; spec_hash and the standard file order are unchanged, and the Q2 run confirms a real 1.7.0 lock, 0043's own) |
| REQ-CHG-004.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_N1_both_spec_files_is_an_error | pass | yes |
| REQ-CHG-004.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_B1_numbering_over_earlier_layouts | pass | yes |
| REQ-CHG-004.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-005.S1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-005.S2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S2_migrate_renames_spec_delta | pass | yes |
| REQ-CHG-005.S3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S3_archive_untouched | pass | yes |
| REQ-CHG-005.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S4_lock_holds | pass | yes |
| REQ-CHG-005.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S5_extra_files_kept | pass | yes |
| REQ-CHG-005.N1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N5_write_failure_rolls_back | pass | yes for its Given (a read-only folder fails on the first write, so nothing is put back; F4) |
| REQ-CHG-005.N6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N7 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N7_unclosed_comment | pass | yes |
| REQ-CHG-005.B1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.B2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-CHG-005.B3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-PRP-001.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001.N15 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001 (the 22 restated scenarios S1-S4, N1-N14, B1-B4) | the existing PRP tests, moved to the uniform files through the Repo helpers | pass (component PRP 27 passed) | yes (behavior unchanged; F3 for the task's missing test line) |
| REQ-EVD-002.B5 | tests/test_sdd.py::UniformReadTests.test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file | pass | yes |
| REQ-EVD-002 (the 12 restated scenarios S1, N1-N7, B1-B4) | the existing EVD tests, moved to the uniform files through the Repo helpers | pass (component EVD 114 passed) | yes (behavior unchanged; F3 for the task's missing test line) |

Findings:
- F1 (weak test) REQ-CHG-001.N2, N3, REQ-CHG-002.S2, REQ-CHG-003.S4, B2: the combined tests set up each Given and assert each Then, but the file never writes these IDs in a form the scenario pattern matches (the test names carry only the first ID; the subTest label "REQ-CHG-002.S1 S2" and the comment "# B2" don't match), so `check --stage verify` fails → task T31.
- F2 (evidence) replay mismatch on T4: its red says "pre-existing (after T5)", but T5 comes after T4 in tasks.md, so replay runs T4's test at the base, where it fails. The claim holds (the Implementer ran T5 first, logged). The Implementer moves T4 after T5 (or renumbers) so the dependency is on an earlier task; the Verifier doesn't edit evidence.
- F3 (evidence) replay mismatch on T29 and T30: "no test to run" (empty test lines). The restated REQ-PRP-001 and REQ-EVD-002 scenarios pass (components PRP 27, EVD 114). The Implementer names a test on each task so replay confirms it.
- F4 (missing scenario) REQ-CHG-005 says a change that can't be written is put back as it was, but no scenario reaches a failure after a file was written: N5's read-only folder fails on the first write. The put-back loop (unlink of created files and of the temp file) is the only new code no test runs, removing it survives every test, and T25's "M8 proves it" covers only the message. By hand, a dangling symlink in place of a mini draft's verification.md makes migrate write four files, fail, and remove them, so the code works. It matters because a change left half-written (proposal.md beside the old spec.md) is read as the uniform files and skipped by the next migrate. Options: A) amend: add REQ-CHG-005.N8, an earlier mini 0009-x whose folder holds a dangling symlink named verification.md · migrate · exit 1 · error "cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was" · every file of 0009-x as before, no new file and no temp file, plus a task; B) accept it as a Known gap. Proposed: A. Waits for the operator.
- F5 (missing scenario) REQ-CHG-005 says a file the change lacks is created as `new` writes it, but no scenario has an earlier standard change lacking a file (S2's Given has execution-log.md; N5 fails before it matters). Making migrate create no missing file for a standard change survives every test. It is the real case here: 7 of this repo's 8 earlier standard drafts have no execution-log.md, and the Q2 run created it correctly. Options: A) amend: add REQ-CHG-005.S6, an earlier standard draft with no execution-log.md · migrate · exit 0 · execution-log.md holds the header and no entry · every other file as in S2, plus a task; B) accept it as a Known gap. Proposed: A. Waits for the operator.
- F6 (release text) README still says "As of 1.7.0 the script is about 4,500 lines with 19 commands and 924 tests"; now 1.8.0, about 4,700 lines (4,674), 20 commands (`migrate` added) and 951 tests. The roadmap table has no 0043 row ("Every change has the same seven files, whatever its size; `migrate` | done (1.8.0)"), as each release since 0012 has. The Implementer fixes both.
- F7 (method text) two committed docs still describe the two layouts without calling them earlier: docs/two-dials.html (and the two-dials.pdf built from it, linked from the README as the illustrated guide) says "`mini`: one file, one approval"; sdd-skill-study.md (a constitution domain source, dated 2026-10-07) shows a mini change as one file and a standard change with `spec-delta.md`. Proposed: change the two-dials line (for example "`mini`: short design notes, one approval") and rebuild the PDF; leave the study as dated history with one line at its top saying change files are now the seven files of method/format.md. The operator may prefer to leave the study untouched.

Notes:
- Workarounds (execution log): the Class.test form of the test lines, the T12 and T13 fixture fixes, the MigrateTests fixture fixes and the restored tasks.md template example are sound and change no evidence claim. T18-T27 with no real red run: all of migrate was written under T17's red, which Article 1 doesn't intend; the mutations and the extra mutants show the tests catch every rule except the put-back (F4). Accepted as reported, with F4.
- Accepted edge cases, out of scope (no action): a fence opened with ``` and closed by ~~~ (split_sections keeps the fence open; check's own reading has the same limit); a spec.md whose last line is its title with no newline (add_proposal_label puts the label on a new line; untested); an earlier mini folder that already holds clarifications.md is refused only by `open(..., "xb")` at write time (the run stops with "cannot write …", no text lost) since N6 tests design.md only.
- Follow-up from proposal Q2 (not a gap): after the results approval, archive and the 1.8.0 release, the prime runs the installed `sdd.py migrate` on this repo in its own commit; the scratch run above shows it moves the 26 drafts with every line kept and writes execution-log.md for 0010 and 0013-0018.
- The tasks skip T28 (numbering only). The operator's own exec decks (local, not committed) also say "a mini change is one file".

Verdict: GAPS — 7 findings (T31 added for F1; F2, F3 evidence, F6 release text and F7 docs for the Implementer; F4, F5 missing scenarios wait for the operator)

### Round 2

- Date: 2026-12-08 · Verifier: subagent (strong), a fresh subagent that did not implement
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 951 passed, 0 failed, 0 errors, 0 skipped (951 tests) in 63.8s
- Check: `sdd.py check --stage verify` → result: OK; 26 warnings, all "pre-existing behavior, no red run" (T2-T4, T6-T11, T13-T16, T18-T27, T29-T31), each reviewed in round 1 or below
- Replay: `sdd.py replay --base d2fd3ff` (HEAD; the change is still uncommitted) → replay: 30 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 15 caught, 0 survived or invalid
- Coverage: unchanged since round 1 (no sdd.py edit in the round-1 fixes, per the execution log; the fixes touched tests/test_sdd.py names, tasks.md and docs only). The put-back loop of `migrate_change` is still the one new code path no test runs (F4, open).
- Red evidence: T31 is `pre-existing (after T5)`; the reason holds: it adds only scenario names (docstrings on the N1-N3 and S3-S4 tests, the subTest label "REQ-CHG-002.S1 REQ-CHG-002.S2", comments `# REQ-CHG-003.S4` and `# REQ-CHG-003.B2` on the asserting lines), each beside the assertion that proves its Then; no assertion changed. The other reds are as judged in round 1.
- Round-1 fixes:
  - F1 fixed: T31 names REQ-CHG-001.N2, N3, REQ-CHG-002.S2, REQ-CHG-003.S4 and B2 in full; `check --stage verify` has no "no test names this scenario" error.
  - F2 fixed: the T4 block now follows T5 in tasks.md (IDs unchanged), so "(after T5)" names an earlier task; replay: "T4 confirmed now (depends on T5)".
  - F3 fixed: T29 names `tests/test_sdd.py::TopicsCheckTests` (18 passed), T30 `tests/test_sdd.py::MutationsCheckTests` (12 passed); replay confirms both now (depends on T1).
  - F6 fixed: README says "As of 1.8.0 the script is about 4,700 lines with 20 commands and 951 tests" (4,674 lines; `--help` lists 20 commands, `migrate` included; suite 951), and the roadmap has the row "0043 … done (1.8.0)".
  - F7 fixed in the text: docs/two-dials.html (the Controls and Default lines, the mini and standard rows of the size table) and sdd-skill-study.md (a 1.8.0 note at the top naming the seven files and marking the one-file mini and `spec-delta.md` as earlier layouts; the default-size, Spec Author, size-table, tree, size-cap, Specify and pitfall lines). The study's v0 template list (line 561) and increment 2 (line 770) stay as dated history under the note, which is sound. docs/two-dials.pdf is not rebuilt (F9).
- Archive: `git status --untracked-files=all` and `git diff HEAD` on specs/archive/ are empty: specs/archive/ is byte-for-byte unchanged.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-CHG-001.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes |
| REQ-CHG-001.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.N3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.S4 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft | pass | yes |
| REQ-CHG-001.B1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.B2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes (named in full by T31) |
| REQ-CHG-002.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-002.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-003.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes |
| REQ-CHG-003.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes (named in full by T31) |
| REQ-CHG-003.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements | pass | yes |
| REQ-CHG-003.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N4_mini_has_a_single_gate | pass | yes |
| REQ-CHG-003.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes |
| REQ-CHG-003.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes (named in full by T31) |
| REQ-CHG-004.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-004.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes (the test approves with the new code; spec_hash and the standard file order are unchanged, and the Q2 run confirms a real 1.7.0 lock, 0043's own) |
| REQ-CHG-004.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_N1_both_spec_files_is_an_error | pass | yes |
| REQ-CHG-004.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_B1_numbering_over_earlier_layouts | pass | yes |
| REQ-CHG-004.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-005.S1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-005.S2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S2_migrate_renames_spec_delta | pass | yes |
| REQ-CHG-005.S3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S3_archive_untouched | pass | yes |
| REQ-CHG-005.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S4_lock_holds | pass | yes |
| REQ-CHG-005.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S5_extra_files_kept | pass | yes |
| REQ-CHG-005.N1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N5_write_failure_rolls_back | pass | yes for its Given (a read-only folder fails on the first write, so nothing is put back; the put-back after a partial write is F4, open) |
| REQ-CHG-005.N6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N7 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N7_unclosed_comment | pass | yes |
| REQ-CHG-005.B1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.B2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-CHG-005.B3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-PRP-001.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001.N15 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001 (the 22 restated scenarios S1-S4, N1-N14, B1-B4) | the existing PRP tests, moved to the uniform files through the Repo helpers | pass (TopicsCheckTests 18 passed; component PRP 27 passed) | yes (T29 now names TopicsCheckTests; replay confirms) |
| REQ-EVD-002.B5 | tests/test_sdd.py::UniformReadTests.test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file | pass | yes |
| REQ-EVD-002 (the 12 restated scenarios S1, N1-N7, B1-B4) | the existing EVD tests, moved to the uniform files through the Repo helpers | pass (MutationsCheckTests 12 passed; component EVD 114 passed) | yes (T30 now names MutationsCheckTests; replay confirms) |

Findings:
- F4 (missing scenario, open, waits for the operator) carried from round 1: no scenario reaches a write failure after a file was written, so the put-back of created files and of the temp file in `migrate_change` is untested (removing it survives every test; by hand it works). Options: A) amend: add REQ-CHG-005.N8, an earlier mini 0009-x whose folder holds a dangling symlink named verification.md · migrate · exit 1 · error "cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was" · every file of 0009-x as before, no new file and no temp file, plus a task; B) accept it as a Known gap. Proposed: A.
- F5 (missing scenario, open, waits for the operator) carried from round 1: no scenario has an earlier standard change lacking a file, so creating the missing execution-log.md is untested (7 of this repo's 8 earlier standard drafts lack it; the round-1 scratch run created it correctly). Options: A) amend: add REQ-CHG-005.S6, an earlier standard draft with no execution-log.md · migrate · exit 0 · execution-log.md holds the header and no entry · every other file as in S2, plus a task; B) accept it as a Known gap. Proposed: A.
- F8 (release text, new) RELEASE_NOTES 1.8.0 says "90 scenarios, 29 tasks"; tasks.md now holds 30 tasks (T1-T27, T29-T31, with T31 added in round 1). Earlier releases count gap tasks (1.6.0: "16 tasks" with T15, T16). The Implementer changes 29 to 30.
- F9 (docs build, waits for the operator) docs/two-dials.pdf, linked from the README and the study as the illustrated guide, still shows "`mini`: one file, one approval" (built 2026-10-14). README documents `weasyprint docs/two-dials.html docs/two-dials.pdf`; weasyprint is not installed here and installing it needs the operator. Options: A) the operator installs weasyprint (or runs the command) and the PDF is rebuilt before the release commit; B) ship 1.8.0 with the stale PDF and rebuild later. Proposed: A. Not a gap a task can fix in this run.

Notes:
- Round-1 notes stand: accepted edge cases (fence closed by the other marker, a spec.md ending on its title with no newline, an existing clarifications.md refused only at write time), the T18-T27 workaround (accepted with F4), the Q2 follow-up (run the installed `migrate` on this repo in its own commit after release), T28 skipped (numbering only).
- The round-1 fixes were logged by the Implementer with no workaround; the decision to leave the PDF is logged (16:10:55Z) and is F9.

Verdict: GAPS — 4 open findings: F8 release text for the Implementer (no task needed); F4, F5 missing scenarios and F9 the PDF rebuild wait for the operator. Round-1 F1, F2, F3, F6, F7 (text) are fixed.

### Round 3

- Date: 2026-12-08 · Verifier: subagent (strong), a fresh subagent that did not implement
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 951 passed, 0 failed, 0 errors, 0 skipped (951 tests) in 64.4s
- Check: `sdd.py check --stage verify` → result: OK; 26 warnings, all "pre-existing behavior, no red run" (T2-T4, T6-T11, T13-T16, T18-T27, T29-T31), each reviewed in rounds 1 and 2
- Replay: `sdd.py replay --base d2fd3ff` (HEAD; the change is still uncommitted) → replay: 30 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 15 caught, 0 survived or invalid
- Coverage: coverage.py is not installed. Unchanged since round 1: sdd.py was last written at 15:47Z and tests/test_sdd.py at 16:07Z, both before round 2; the F8 fix touched RELEASE_NOTES.md only. The put-back loop of `migrate_change` is still the one new code path no test runs (F4, open).
- Red evidence: no task added or changed since round 2; the reds stand as judged in rounds 1 and 2.
- Round-2 fix: F8 fixed. RELEASE_NOTES 1.8.0 says "7 requirements (5 new, 2 modified), 90 scenarios, 30 tasks" and "951 tests": tasks.md has 30 ticked tasks (T1-T27, T29-T31), `status` counts 24 happy, 46 negative and 20 boundary scenarios (90), and the suite ran 951. No other "29 tasks" is left in the file.
- Archive: `git status --short --untracked-files=all` and `git diff HEAD` on specs/archive/ are empty: specs/archive/ is byte-for-byte unchanged.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-CHG-001.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes |
| REQ-CHG-001.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.N3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.S4 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft | pass | yes |
| REQ-CHG-001.B1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.B2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes (named in full by T31) |
| REQ-CHG-002.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-002.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-003.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes |
| REQ-CHG-003.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes (named in full by T31) |
| REQ-CHG-003.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements | pass | yes |
| REQ-CHG-003.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N4_mini_has_a_single_gate | pass | yes |
| REQ-CHG-003.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes |
| REQ-CHG-003.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes (named in full by T31) |
| REQ-CHG-004.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-004.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes (the test approves with the new code; spec_hash and the standard file order are unchanged, and the Q2 run confirms a real 1.7.0 lock, 0043's own) |
| REQ-CHG-004.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_N1_both_spec_files_is_an_error | pass | yes |
| REQ-CHG-004.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_B1_numbering_over_earlier_layouts | pass | yes |
| REQ-CHG-004.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-005.S1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-005.S2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S2_migrate_renames_spec_delta | pass | yes |
| REQ-CHG-005.S3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S3_archive_untouched | pass | yes |
| REQ-CHG-005.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S4_lock_holds | pass | yes |
| REQ-CHG-005.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S5_extra_files_kept | pass | yes |
| REQ-CHG-005.N1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N5_write_failure_rolls_back | pass | yes for its Given (a read-only folder fails on the first write, so nothing is put back; the put-back after a partial write is F4, open) |
| REQ-CHG-005.N6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N7 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N7_unclosed_comment | pass | yes |
| REQ-CHG-005.B1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.B2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-CHG-005.B3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-PRP-001.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001.N15 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001 (the 22 restated scenarios S1-S4, N1-N14, B1-B4) | the existing PRP tests, moved to the uniform files through the Repo helpers | pass (TopicsCheckTests 18 passed; component PRP 27 passed) | yes (T29 now names TopicsCheckTests; replay confirms) |
| REQ-EVD-002.B5 | tests/test_sdd.py::UniformReadTests.test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file | pass | yes |
| REQ-EVD-002 (the 12 restated scenarios S1, N1-N7, B1-B4) | the existing EVD tests, moved to the uniform files through the Repo helpers | pass (MutationsCheckTests 12 passed; component EVD 114 passed) | yes (T30 now names MutationsCheckTests; replay confirms) |

Findings:
- F4 (missing scenario, open, waits for the operator) carried from rounds 1 and 2: no scenario reaches a write failure after a file was written, so the put-back of created files and of the temp file in `migrate_change` is untested (removing it survives every test; by hand it works). Options: A) amend: add REQ-CHG-005.N8 (an earlier mini 0009-x whose folder holds a dangling symlink named verification.md · migrate · exit 1 · "cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was" · every file as before, no new file and no temp file), plus a task; B) accept it as a Known gap. Proposed: A.
- F5 (missing scenario, open, waits for the operator) carried from rounds 1 and 2: no scenario has an earlier standard change lacking a file, so creating the missing execution-log.md is untested (7 of this repo's 8 earlier standard drafts lack it; the round-1 scratch run created it correctly). Options: A) amend: add REQ-CHG-005.S6 (an earlier standard draft with no execution-log.md · migrate · exit 0 · execution-log.md holds the header and no entry · every other file as in S2), plus a task; B) accept it as a Known gap. Proposed: A.
- F9 (docs build, open, waits for the operator) carried from round 2: docs/two-dials.pdf still shows "`mini`: one file, one approval"; weasyprint is still not installed here (`which weasyprint` finds nothing). Options: A) the operator installs weasyprint (or runs `weasyprint docs/two-dials.html docs/two-dials.pdf`) and the PDF is rebuilt before the release commit; B) ship 1.8.0 with the stale PDF and rebuild later. Proposed: A.

Notes:
- Round-1 and round-2 notes stand (accepted edge cases, the T18-T27 workaround accepted with F4, the Q2 follow-up, T28 skipped).
- No gap is left that a task can fix: F4 and F5 are spec gaps and F9 needs the operator, so verification ends here in ultra (`method/ultra.md`, "The end of verification") and the status stays `verifying`; `advance verified` is not run. The verdict stays GAPS because the role allows PASS only with no open finding; after the operator's dispositions (an amendment for F4 or F5 means implement and verify again), a later round can write PASS, which `approve results` needs.

Verdict: GAPS — 3 open findings, all waiting for the operator: F4, F5 missing scenarios (proposed A: amend), F9 the PDF rebuild (proposed A). No task-fixable gap is left; F8 is fixed.

### Round 4

- Date: 2026-12-09 · Verifier: subagent (strong), a fresh subagent that did not implement
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 953 passed, 0 failed, 0 errors, 0 skipped (953 tests) in 63.3s
- Check: `sdd.py check --stage verify` → result: OK; 26 warnings, all "pre-existing behavior, no red run" (T2-T4, T6-T11, T13-T16, T18-T27, T29-T31), each reviewed in rounds 1 and 2; coverage line REQ-CHG-005 "happy S1,S2,S3,S6 · dependency N5,N8"
- Replay: `sdd.py replay --base d2fd3ff` (HEAD; the change is still uncommitted) → replay: 32 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 17 caught, 0 survived or invalid (M16 on S6 and M17 on N8 are new)
- Coverage: coverage.py is not installed. Line trace with the standard library's `trace` over MigrateTests: every line of `migrate_change` now runs, the put-back loop included (N8), except `except OSError: pass` when removing a written file itself fails (best effort after a failure; accepted edge case, see Notes). Extra mutant on a scratch copy: dropping the temp file from the put-back list (`for path in created:`) survives MigrateTests (see Notes).
- Red evidence: T32 and T33 are new. Each red is a real assertion failure shown by a mutant, because the code already existed: T32 "Lists differ ... execution-log.md" with no missing file created, T33 "Lists differ ... != ['spec.md', 'verification.md']" with the unlink removed. Both mutants are kept as M16 and M17, and both are caught. The other reds stand as judged in rounds 1 and 2.
- Amendment A2: the operator approved it in chat, 2026-12-09 ("Approve A2"), and proposal.md has the amend row. spec-delta.md adds REQ-CHG-005.S6 and N8 with the requirement text unchanged, and the scenarios match the F4 and F5 options the operator accepted.
- F9: docs/two-dials.pdf is deleted and staged (`D` in git status), so it can be recovered from git. No link to `docs/two-dials.pdf` is left in README.md, sdd-skill-study.md, docs/ or skill/; the only mentions left are 0043's own execution-log.md and verification.md, which are history. README links docs/two-dials.html as the guide (line 390), and its file table says "`docs/two-dials.html` | The two-dials guide." with no weasyprint line. The study links docs/two-dials.html (line 30).
- Archive: `git status --short --untracked-files=all` and `git diff HEAD` on specs/archive/ are empty: specs/archive/ is byte-for-byte unchanged.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-CHG-001.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes |
| REQ-CHG-001.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.N3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.S4 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft | pass | yes |
| REQ-CHG-001.B1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.B2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes (named in full by T31) |
| REQ-CHG-002.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-002.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-003.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes |
| REQ-CHG-003.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes (named in full by T31) |
| REQ-CHG-003.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements | pass | yes |
| REQ-CHG-003.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N4_mini_has_a_single_gate | pass | yes |
| REQ-CHG-003.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes |
| REQ-CHG-003.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes (named in full by T31) |
| REQ-CHG-004.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-004.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes (the test approves with the new code; spec_hash and the standard file order are unchanged, and the Q2 run confirms a real 1.7.0 lock, 0043's own) |
| REQ-CHG-004.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_N1_both_spec_files_is_an_error | pass | yes |
| REQ-CHG-004.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_B1_numbering_over_earlier_layouts | pass | yes |
| REQ-CHG-004.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-005.S1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-005.S2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S2_migrate_renames_spec_delta | pass | yes |
| REQ-CHG-005.S3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S3_archive_untouched | pass | yes |
| REQ-CHG-005.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S4_lock_holds | pass | yes |
| REQ-CHG-005.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S5_extra_files_kept | pass | yes |
| REQ-CHG-005.S6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S6_missing_files_created | pass | yes (exit 0; the folder holds exactly the seven files, so no spec-delta.md; spec.md = the old spec-delta.md bytes; verification.md = templates/change/verification.md; execution-log.md = the header only; proposal.md, clarifications.md, design.md, tasks.md byte-for-byte) |
| REQ-CHG-005.N1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N5_write_failure_rolls_back | pass | yes (a read-only folder fails on the first write; the put-back after a partial write is now N8) |
| REQ-CHG-005.N6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N7 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N7_unclosed_comment | pass | yes |
| REQ-CHG-005.N8 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N8_partial_write_put_back | pass | yes (exit 1; first line "moved 0008-t to the uniform files", last line the exact error; no "change(s)" line; 0008-t holds the seven files; 0009-x holds only spec.md, same bytes, and the symlink, so the four written files and any temp file are gone) |
| REQ-CHG-005.B1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.B2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-CHG-005.B3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-PRP-001.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001.N15 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001 (the 22 restated scenarios S1-S4, N1-N14, B1-B4) | the existing PRP tests, moved to the uniform files through the Repo helpers | pass (TopicsCheckTests 18 passed; component PRP 27 passed) | yes (T29 now names TopicsCheckTests; replay confirms) |
| REQ-EVD-002.B5 | tests/test_sdd.py::UniformReadTests.test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file | pass | yes |
| REQ-EVD-002 (the 12 restated scenarios S1, N1-N7, B1-B4) | the existing EVD tests, moved to the uniform files through the Repo helpers | pass (MutationsCheckTests 12 passed; component EVD 114 passed) | yes (T30 now names MutationsCheckTests; replay confirms) |

Findings:
- F4 (missing scenario) closed: REQ-CHG-005.N8 and T33 test the put-back after a partial write, M17 catches the removed unlink, and replay confirms T33.
- F5 (missing scenario) closed: REQ-CHG-005.S6 and T32 test the files created for an earlier standard draft, M16 catches `missing = []`, and replay confirms T32.
- F9 (docs build) closed by the operator's new disposition, "delete the pdf": the PDF is gone and no link to it is left.
- F10 (release text, new) A2 added two scenarios and two tasks, and the suite grew by 2, but the counts were not updated. RELEASE_NOTES 1.8.0 still says "90 scenarios, 30 tasks" and "The suite is now 951 tests"; it should say 92 scenarios (status: 25 happy, 47 negative, 20 boundary), 32 tasks (32 ticked) and 953 tests. README line 468 still says "951 tests" (the line count, 4,674, and the 20 commands are still right). The 1.8.0 entry also doesn't say that docs/two-dials.pdf is gone and the guide is now docs/two-dials.html. A reader who used the PDF link should be told, and earlier entries list documentation changes. The Implementer fixes the counts and adds one documentation line. No task is needed (same kind as F6 and F8).

Notes:
- The round-1 to round-3 notes still apply.
- Accepted edge cases (not findings; out of A2's scope): (1) Removing the temp file in the put-back only matters when writing the temp spec.md or `os.replace` fails after `mkstemp` succeeded. That takes an I/O fault such as a full disk, which no scenario sets up; N8 fails before the temp file exists. (2) `except OSError: pass` runs when removing a written file fails during the put-back. It is best effort after an earlier failure, and the error line is still printed.
- Status: `SDD advance implementing` is run for F10, as for F8 in round 2. Verify runs again after the fix.

Verdict: GAPS — 1 open finding: F10 release text for the Implementer (no task needed). F4, F5 and F9 are closed.

### Round 5

- Date: 2026-12-09 · Verifier: subagent (strong), a fresh subagent that did not implement
- Tests: `sdd.py test full` (`python3 -m tests.junit_run tests.test_sdd`) → result: 953 passed, 0 failed, 0 errors, 0 skipped (953 tests) in 62.6s
- Check: `sdd.py check --stage verify` → result: OK; 26 warnings, all "pre-existing behavior, no red run" (T2-T4, T6-T11, T13-T16, T18-T27, T29-T31), each reviewed in rounds 1, 2 and 4; coverage line REQ-CHG-005 "happy S1,S2,S3,S6 · dependency N5,N8"
- Replay: `sdd.py replay --base d2fd3ff` (HEAD; the change is still uncommitted) → replay: 32 confirmed, 0 mismatch, 0 skipped
- Mutate: `sdd.py mutate` → mutate: 17 caught, 0 survived or invalid
- Coverage: coverage.py is not installed. Line trace with the standard library's `trace` over UniformNewTests, UniformReadTests and MigrateTests (29 tests, OK): the only new lines not run are `add_proposal_label`'s branch for a last line with no ending (accepted in round 1) and `except OSError: pass` in the put-back of `migrate_change` (accepted in round 4); the other unrun lines in that range are `cmd_new`'s older refusals, tested elsewhere. sdd.py (12:49:22Z) and tests/test_sdd.py (12:49:08Z) are unchanged since before round 4, and the suite, check and mutate runs left both byte-for-byte the same.
- Red evidence: no new task since round 4; the reds stand as judged in rounds 1, 2 and 4.
- F10: RELEASE_NOTES 1.8.0 says "7 requirements (5 new, 2 modified), 92 scenarios, 32 tasks" and "The suite is now 953 tests". `SDD status` gives 7 requirements and 25 happy + 47 negative + 20 boundary = 92 scenarios, tasks 32/32; tasks.md ticks 32 tasks (T1-T27, T29-T33; the unticked T1 on line 4 is the template example inside a comment); the suite ran 953 tests. The entry has "Docs: `docs/two-dials.pdf` is removed; the guide is `docs/two-dials.html`." README line 468 says "about 4,700 lines with 20 commands and 953 tests" (sdd.py is 4,674 lines; `--help` lists 20 commands, `migrate` included). No "951", "90 scenarios" or "30 tasks" is left in either file, and no link to docs/two-dials.pdf is left in README.md, sdd-skill-study.md, docs/ or skill/. SKILL.md says version "1.8.0".
- Archive: `git status --short --untracked-files=all` and `git diff HEAD` on specs/archive/ are empty: specs/archive/ is byte-for-byte unchanged.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-CHG-001.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes |
| REQ-CHG-001.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.N3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing | pass | yes (named in full by T31) |
| REQ-CHG-001.S4 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft | pass | yes |
| REQ-CHG-001.B1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-001.B2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes (named in full by T31) |
| REQ-CHG-002.S3 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files | pass | yes |
| REQ-CHG-002.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-002.N1 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-002.N2 | tests/test_sdd.py::UniformNewTests.test_REQ_CHG_002_N1_N2_labels_are_never_checked | pass | yes |
| REQ-CHG-003.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes |
| REQ-CHG-003.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S3_S4_round_and_plan_approval | pass | yes (named in full by T31) |
| REQ-CHG-003.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files | pass | yes |
| REQ-CHG-003.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements | pass | yes |
| REQ-CHG-003.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N2_N3_spec_lock | pass | yes |
| REQ-CHG-003.N4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_N4_mini_has_a_single_gate | pass | yes |
| REQ-CHG-003.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes |
| REQ-CHG-003.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_003_B1_B2_size_cap | pass | yes (named in full by T31) |
| REQ-CHG-004.S1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S3 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.S4 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-004.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes (the test approves with the new code; spec_hash and the standard file order are unchanged, and the Q2 run confirms a real 1.7.0 lock, 0043's own) |
| REQ-CHG-004.N1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_N1_both_spec_files_is_an_error | pass | yes |
| REQ-CHG-004.N2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read | pass | yes |
| REQ-CHG-004.B1 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_B1_numbering_over_earlier_layouts | pass | yes |
| REQ-CHG-004.B2 | tests/test_sdd.py::UniformReadTests.test_REQ_CHG_004_S4_B2_archive_keeps_the_files | pass | yes |
| REQ-CHG-005.S1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft | pass | yes |
| REQ-CHG-005.S2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S2_migrate_renames_spec_delta | pass | yes |
| REQ-CHG-005.S3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S3_archive_untouched | pass | yes |
| REQ-CHG-005.S4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S4_lock_holds | pass | yes |
| REQ-CHG-005.S5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S5_extra_files_kept | pass | yes |
| REQ-CHG-005.S6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_S6_missing_files_created | pass | yes (exit 0; the folder holds exactly the seven files, so no spec-delta.md; spec.md = the old spec-delta.md bytes; verification.md = templates/change/verification.md; execution-log.md = the header only; proposal.md, clarifications.md, design.md, tasks.md byte-for-byte) |
| REQ-CHG-005.N1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.N5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N5_write_failure_rolls_back | pass | yes (a read-only folder fails on the first write; the put-back after a partial write is now N8) |
| REQ-CHG-005.N6 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing | pass | yes |
| REQ-CHG-005.N7 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N7_unclosed_comment | pass | yes |
| REQ-CHG-005.N8 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N8_partial_write_put_back | pass | yes (exit 1; first line "moved 0008-t to the uniform files", last line the exact error; no "change(s)" line; 0008-t holds the seven files; 0009-x holds only spec.md, same bytes, and the symlink, so the four written files and any temp file are gone) |
| REQ-CHG-005.B1 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_N3_N4_B1_nothing_to_move | pass | yes |
| REQ-CHG-005.B2 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-CHG-005.B3 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B4 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B3_B4_comments_fences_and_crlf | pass | yes |
| REQ-CHG-005.B5 | tests/test_sdd.py::MigrateTests.test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned | pass | yes |
| REQ-PRP-001.S5 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001.N15 | tests/test_sdd.py::UniformReadTests.test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files | pass | yes |
| REQ-PRP-001 (the 22 restated scenarios S1-S4, N1-N14, B1-B4) | the existing PRP tests, moved to the uniform files through the Repo helpers | pass (TopicsCheckTests 18 passed; component PRP 27 passed) | yes (T29 now names TopicsCheckTests; replay confirms) |
| REQ-EVD-002.B5 | tests/test_sdd.py::UniformReadTests.test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file | pass | yes |
| REQ-EVD-002 (the 12 restated scenarios S1, N1-N7, B1-B4) | the existing EVD tests, moved to the uniform files through the Repo helpers | pass (MutationsCheckTests 12 passed; component EVD 114 passed) | yes (T30 now names MutationsCheckTests; replay confirms) |

Findings:
- F10 (release text) closed: the 1.8.0 counts match `SDD status`, tasks.md and the suite (92 scenarios, 32 tasks, 953 tests), README says 953 tests, and the entry says the PDF is gone and the guide is docs/two-dials.html.
- No new finding. The edge cases that need an I/O fault stay accepted as in round 4.

Notes:
- The round-1 to round-4 notes still apply, including the follow-up from proposal Q2 (run `migrate` on this repo after the release).
- Round 4's matrix repeats its header row; it is a layout slip in that round's record, not a finding, and `check` reads it as OK.
- Status: left at `verifying`. In ultra `advance verified` is not run; the run goes to the findings report and the operator's results approval (`method/phases/verify.md`, step 7).

Verdict: PASS
