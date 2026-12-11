## Verification

- Date: 2026-12-10 · Verifier: subagent (strong) · Round 1
- Tests: `SDD test full` with the Chromium checks enabled → `result: 1015 passed, 0 failed, 0 errors, 0 skipped (1015 tests) in 61.9s`.
- Check: `SDD check --stage verify` → `result: OK`. The preflight warned about pre-existing T7 and the verification record, which was empty when it ran.
- Replay against `f2d5b23` → `replay: 31 confirmed, 0 mismatch, 0 skipped`.
- Mutation audit → `mutate: 60 caught, 0 survived or invalid`.
- Red evidence: Reviewed all 31 entries. Replay confirmed red-to-green on the applicable tasks. The base already returned early when the UI manifest matched (T7). Its no-staging assertion and byte snapshot are sensitive to removing that behavior, and M3 was caught.
- Coverage: Coverage.py with subprocess tracing and Chromium enabled independently passed all 1,015 tests. Branch coverage was 1,762/1,877 (93.9%) in `sdd.py`, 174/221 (78.7%) in `ui_theme.py`, 79/90 (87.8%) in `ui_theme_editor.py`, and 5/42 (11.9%) in `tools/ui_release.py`. The release test traces the helper in a temporary clone. The report mapped it back to the workspace source. On modified lines, `sdd.py` took 40 of 46 reported branch arcs. No JavaScript branch coverage tool was available.
- Installed app: Independently reran the Chromium checks against the production-built transfer target. Both Ecommerce routes rendered the transferred light and dark primaries, Georgia, weight 640, the 16 px radius, the custom 22 px length and dark hover alpha 0.8. The foundation checkpoint separately records fresh and upgraded build, lint and browser exercises and the pre-existing `/gallery` landing error reproduced on 1.8.1.

The test column identifies scenario-named tests in `tests/test_sdd.py` by task and supplemental Chromium cases in `tests/theme_editor_browser.cjs`. All listed tests passed. The final column assesses the assertions against the approved contract.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-011.S1 | T1, T8 | pass | yes |
| REQ-UIK-011.N1 | T2 | pass | yes |
| REQ-UIK-011.B1 | T1, T8 | pass | yes |
| REQ-UIK-012.S1 | T3, T8 | pass | yes |
| REQ-UIK-012.S2 | T3, T8 | pass | weak (F2, F3) |
| REQ-UIK-012.S3 | T4 | pass | weak (F3) |
| REQ-UIK-012.N1 | T5 | pass | yes |
| REQ-UIK-012.N2 | T6 | pass | weak (F1, F6). The specified `@import` case is fully asserted. |
| REQ-UIK-012.B1 | T7 | pass | yes |
| REQ-UIK-013.S1 | T9, T31 / dogfood | pass | yes |
| REQ-UIK-013.N1 | T10 | pass | yes |
| REQ-UIK-013.N2 | T11 | pass | yes |
| REQ-UIK-013.N3 | T12 | pass | yes |
| REQ-UIK-013.N4 | T13 | pass | weak (F1). The specified invalid hex case is fully asserted. |
| REQ-UIK-013.B1 | T9 | pass | weak (F4) |
| REQ-UIK-014.S1 | T14, T31 / dogfood | pass | yes |
| REQ-UIK-014.N1 | T15, T31 / dogfood | pass | weak (F1). The specified invalid hex case is fully asserted. |
| REQ-UIK-014.N2 | T16, T22 / draft | pass | weak (F4) |
| REQ-UIK-014.N3 | T17, T22 / draft | pass | yes |
| REQ-UIK-014.N4 | T18 | pass | yes |
| REQ-UIK-014.B1 | T14, T30 / import-order | pass | weak (F4) |
| REQ-UIK-014.S2 | T19, T31 / dogfood | pass | yes |
| REQ-UIK-015.S1 | T20 / export | pass | yes |
| REQ-UIK-015.N1 | T21 / empty | pass | yes |
| REQ-UIK-015.S2 | T22 / draft | pass | weak (F4) |
| REQ-UIK-015.B1 | T20 / export | pass | yes |
| REQ-UIK-016.S1 | T23, T31 / dogfood, installed transfer target | pass | weak (F2, F5) |
| REQ-UIK-016.N1 | T24, T30 / import-order | pass | weak (F1, F5, F6) |
| REQ-UIK-016.N2 | T25, T30 / import-order | pass | weak (F5) |
| REQ-UIK-016.N3 | T26, T30 / import-order | pass | weak (F5). Subsequent writes are refused in the API test. |
| REQ-UIK-016.N4 | T27 | pass | yes |
| REQ-UIK-016.B1 | T28 | pass | weak (F5) |
| REQ-UIK-016.S2 | T29, T30 / import-order | pass | yes |
| REQ-UIK-016.S3 | T30 / import-order | pass | yes |

Findings

- F1 (observed defect, invalid native color) The shared parser throws an uncaught `ValueError` on `rgb(from )` and `color(from )`. Independently reproduced `sdd ui theme` exiting 1 with a traceback and unchanged theme bytes. The theme path and invalid key are absent from its diagnostic. Cover named CLI and editor edit/upload refusals, preserved state, and the shared parser branch with scenario-named red tests.
- F2 (observed defect, valid native color) Chromium accepts `hsl(120 100 50)`, `rgb(0 0 0 / calc(50%))`, `rgb(calc(100% - 10%) 0 0)` and `color-mix(in    srgb, red, blue)` as CSS colors. The shared parser rejects them as invalid. Exercise accepted native numeric channels and whitespace through the shared profile parser, upgrade and editor, while retaining validation of deliberately malformed inputs.
- F3 (weak upgrade tests) T3 and T8 assert model resolution, provider bytes and delivery. The scenario tests omit computed styles in the upgraded editor and app. T4 checks that the lint rules exist. It never runs lint and checks both local overrides are named. Preserve the real approved layout and CSS in integration fixtures and assert both upgrade-rendering and lint outcomes. The foundation checkpoint provides supplemental app and lint evidence.
- F4 (weak editor tests) Exercise the default editor's displayed controls and sample, along with unchanged theme bytes (013.B1). For a real post-open write refusal assert the 20 px draft, visible save error and unsaved label (014.N2). Assert latest preview and status after each released earlier write and at the final write (014.B1). Check that download leaves the failed or conflicted status intact after clicking, as already done for a pending write (015.S2).
- F5 (weak import tests) In the cross-project transfer use the exported file as produced and assert the target's reopened editor, complementing the independently confirmed target gallery (016.S1). For invalid uploads assert all five examples through the browser with the previous draft and sample retained (016.N1). Assert visible read and write diagnostics and the retained downloadable draft (016.N2). Verify the stale browser view prevents a second submission until reload (016.N3). Import a browser download back into the same editor and assert its visible matching outcome and exact original bytes (016.B1).
- F6 (coverage, uncovered live error paths) Classes requiring targeted negative coverage include malformed/unclosed CSS and type definitions, undeclared custom types, mistyped aliases and a starter type with no default in `ui_theme.py` (106–173, 430, 469, 479). The same applies to invalid UI records or a lock-access error in `sdd.py` (4339–4359) and malformed request framing or typed fields in `ui_theme_editor.py` (106, 168–183, 268–274). File and directory identity changes during a read (50, 60, 84, 88) are defensive branches of the existing path-binding scenario. Existing tests simulate replacement before a read; they omit those timing points and start-up path variants. These scenarios can cover relevant new behavioral rules with mutations alongside the registered checks. Coverage did not exercise the Windows lock implementation, package import form, interrupt exit, or the release helper's regeneration paths. The current report establishes Linux runtime behavior and the manifest program's clone checks.

Verdict: GAPS — two reproduced parser defects and four assertion or negative-coverage findings

### Round 2 · repair verification

- Date: 2026-12-10 · Verifier: subagent (strong)
- Tests: `SDD test full` with Chromium and installed-app checks enabled → `result: 1025 passed, 0 failed, 0 errors, 0 skipped (1025 tests) in 143.4s`.
- Check: `SDD check --stage verify` → `result: OK`. Nine notices identify the sound pre-existing evidence for T7 and T34–T41.
- Replay against `f2d5b23` → `replay: 41 confirmed, 0 mismatch, 0 skipped`. T32 and T33 have behavioral red and green evidence. T34–T41 confirmed against their prerequisite implementations. Review of the assertions confirmed that each exercises a specific behavior and would fail if it were removed.
- Mutation audit → `mutate: 75 caught, 0 survived or invalid`.
- Coverage: The focused theme suite with subprocess tracing and supplementary read-only probes exercised 46/46 branch arcs on modified lines in `sdd.py`, 228/229 in `ui_theme.py` and 90/90 in `ui_theme_editor.py`. The unexecuted parser arc is the fallback after the CSS splitter loop. The splitter either yields a terminal part or raises, so that fallback is unreachable. All parser and session error branches ran. The focused run passed 40 tests and skipped the installed-app test, which passed in the full run and replay. The Windows lock call was simulated on Linux. The full Round 1 coverage records the release helper's scope.

| Requirement | Scenarios | Tests | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-011 | S1, N1, B1 | T1, T2, T8, T34 | yes |
| REQ-UIK-012 | S1, S2, S3, N1, N2, B1 | T3–T8, T32–T34, T41 and exact legacy rendering probe | yes |
| REQ-UIK-013 | S1, N1, N2, N3, N4, B1 | T9–T13, T31–T33, T35–T36, T38 | yes |
| REQ-UIK-014 | S1, N1, N2, N3, N4, B1, S2 | T14–T19, T31–T33, T35, T37–T38 | yes |
| REQ-UIK-015 | S1, N1, S2, B1 | T20–T22, T38, T40 | yes |
| REQ-UIK-016 | S1, N1, N2, N3, N4, B1, S2, S3 | T23–T30, T32–T34, T37, T39–T41 | yes |

Findings disposition

- F1 closed by T32. Update, launch and editor tests return a typed invalid-value error, including the offending key, and preserve the previous model and bytes. A separate CLI run returned the active filename and key for `rgb(from )` without a traceback.
- F2 closed by T33. All four native Chromium color inputs from Round 1 parse and retain their CSS bytes. The repair test also covers legacy comma-separated RGB with percentage calculations, HSL, interpolation whitespace and native relative-color whitespace through migration, edit and import.
- F3 closed by T41. The installed linter catches both preserved local overrides and passes after their repair. An independent supplementary Chromium run used the exact 012.S2 light OKLCH and dark RGB values, rendered Georgia via the alias, retained the local font provider and checked the preserved shadow on the editor card and an installed stock tab. Both Ecommerce routes rendered the migrated palette. The existing all-components gallery landing error remains recorded as baseline behavior.
- F4 closed by T38. Chromium checks the default controls and sample, the 20 px draft with a real write refusal, the latest preview and save status after each earlier write acknowledgment, and byte- and status-preserving downloads.
- F5 closed by T39–T41. Chromium checks all five invalid uploads, read and write failure feedback, the previous downloadable draft, the blocked stale upload and re-enabled controls on reload, and the equivalent import with byte preservation. The target reopened the unmodified source download and displayed it in the editor and installed app.
- F6 closed by T34–T37 and targeted probes. Evidence covers malformed CSS and types, missing defaults, malformed records and requests, lock failure, and file or directory substitutions. The direct probes also checked malformed calculation refusals and startup path binding.

Verdict: PASS

### Round 3 · expanded preview verification

- Date: 2026-12-10 · Verifier: subagent (strong)
- Tests: `SDD test full` in an isolated snapshot with Chromium and installed-app checks enabled → `result: 1026 passed, 0 failed, 0 errors, 0 skipped (1026 tests) in 242.4s`. The exact final T42 focus assertion also passed in a separate run against that snapshot.
- Check: `SDD check --stage verify` → `result: OK`, with the same nine prior behavior notices from Round 2.
- Replay against `f2d5b23` → `replay: 42 confirmed, 0 mismatch, 0 skipped`. T42 replayed after its T31 prerequisite. Removing the persistent Accent marker in a disposable installed asset independently triggered T42's opening assertion.
- Python mutation audit → `mutate: 75 caught, 0 survived or invalid`. Optional Chromium and installed-app fixtures were disabled for this audit. Round 2 audited the same Python rules with those fixtures enabled. Round 3 full and replay exercised the browser and installed-app contracts again.
- Coverage: An independent Chromium probe entered 12 named preview functions and exercised 63 of their 64 reported V8 blocks. The remaining block skips a type group with no keys. The complete starter requires declarations in every supported type group. The Round 2 Python branch measurements still apply because T42 added no production Python rules.
- Package: All 900 manifest entries matched for version 1.8.2. The stock preview compiler reproduced the shipped HTML byte for byte in a disposable app. All 14 packaged button class lists matched the stock Button recipe and Tailwind merge output. Sample app lint, Node syntax and `git diff --check` passed.

| Requirement | Scenarios | Tests | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-011 | S1, N1, B1 | T1, T2, T8, T34 | yes |
| REQ-UIK-012 | S1, S2, S3, N1, N2, B1 | T3–T8, T32–T34, T41 and Round 2 exact legacy rendering probe | yes |
| REQ-UIK-013 | S1, N1, N2, N3, N4, B1 | T9–T13, T31–T33, T35–T36, T38, T42 | yes |
| REQ-UIK-014 | S1, N1, N2, N3, N4, B1, S2 | T14–T19, T31–T33, T35, T37–T38, T42 | yes |
| REQ-UIK-015 | S1, N1, S2, B1 | T20–T22, T38, T40 | yes |
| REQ-UIK-016 | S1, N1, N2, N3, N4, B1, S2, S3 | T23–T30, T32–T34, T37, T39–T41 | yes |

- The workspace opened with a persistent notice using the saved Accent background and foreground. In a disposable project, Chromium rendered the operator's reported foreground `#257798` on the actual notice title. In both modes, separate foreground edits changed that title while the save was held, preserved the previous file bytes while pending, then persisted on reload. T42 also verifies the light Outline border, primary hover and focus, disabled controls and local sample interaction state across autosave.
- The reference contained all effective keys, types and authored values from the API in both modes. The probe counted 193 light entries and 194 dark entries with a custom key declared only for dark. T42 verifies computed specimens for all supported types and a custom alias. The independent probe verified case-insensitive filtering across modes, keyboard tabs, checkboxes and switches, and popover focus return. All three views fit at 320, 390, 768, 1024 and 1440 px.
- The earlier stock CSS emits fractions such as `.1` directly as `color-mix()` weights in some tint, border and ring utilities. Chromium rejects that form, so those stock tints do not demonstrate live opacity in the preview. The action hover and focus roles and the disabled opacity specimen are responsive. The app-wide format check reports 28 existing mismatches outside T42.

Verdict: PASS
