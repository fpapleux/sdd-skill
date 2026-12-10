## Tasks

For each task, write scenario-named tests and record the failing and passing runs from `SDD test T<n>`. For grouped examples, add every example before the red run. Keep each refusal in its own task and assert the unchanged state described in the scenario. Put app verification and browser evidence in the change record alongside the Python test evidence.

### Wave 1 · Theme foundation (T1–T7)

Setup and migration use a test-only manifest and HTML fixture for the editor delivery assertions in this wave. T8 repeats those assertions against the actual shipped asset. Build the installer, typed profile, application wiring, compliance checks and update transaction in this wave.

- [x] T1 REQ-UIK-011.S1 REQ-UIK-011.B1 Install the single default theme in a new or empty UI folder
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_011_S1_REQ_UIK_011_B1_setup_installs_single_typed_profile
  - red: AssertionError: 0 != 1: ui setup reported success when staged theme write was refused (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Exercise actual CLI setup with the shipped profile and fixture manifest. Check exact theme bytes, required keys in all scopes, the fixture's manifest hash and exclusion of the theme from stock bases. Test setup rollback and retry after staging and record-write failures, including restoration of an existing empty destination (REQ-UIK-001.N10). Put the first testable token mappings and application styling under this task.
- [x] T2 REQ-UIK-011.N1 Refuse setup before writing when the bundled profile is missing
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_011_N1_setup_preflights_missing_or_unreadable_profile
  - red: AssertionError: 0 != 1: ui setup succeeded when the starter read was refused (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check the filename and exit code with a missing starter and a narrowly injected unreadable starter. Compare project and empty destination snapshots and check that no UI staging or record remains.
- [x] T3 REQ-UIK-012.S1 REQ-UIK-012.S2 Merge scoped defaults into approved legacy themes
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_012_S1_REQ_UIK_012_S2_migrate_only_missing_scoped_values
  - red: AssertionError: False is not true: update has no shared theme write lock (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Exercise both approved legacy profiles through the CLI. Cover both customized primaries, Georgia, native CSS colors, the font alias, typed custom shadows, shared defaults, mode-specific references and retention of the font provider. Check preservation of present values and insertion of missing values only, manifest fixture delivery, and theme-specific drift with approval bytes unchanged. Exercise rollback and retry after staged swaps and failure committing the record (REQ-UIK-005.N7), as well as a competing process using the shared lock and the existing post-approval drift refusal (REQ-UIK-005.N5). Keep earlier per-file update fixtures representative of their historical versions.
- [x] T4 REQ-UIK-012.S3 Preserve approved local overrides and identify them in lint
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_012_S3_keep_approved_stock_and_block_overrides
  - red: AssertionError: 'the theme (web/design/theme.css) changed' not found in status (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Keep the approved stock button and project block byte-identical through update and retain the approval bytes. Assert drift and the exact affected files and overrides in the lint report. Also probe feature JSX, static class/variant forms, style and SVG properties, CSS and `@apply`, and theme-owned redeclarations. Cover CSS syntax variants and accepted token derivation, structural sizing and data-driven geometry. Verify lint passes after migration to shared values and exercise the design review path in the disposable fixture.
- [x] T5 REQ-UIK-012.N1 Refuse update when the active theme cannot be read
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_012_N1_unreadable_theme_refuses_before_mutation
  - red: AssertionError: UI update did not report a CLI error: injected theme read refusal (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Inject a read failure at the theme file boundary and check the reported path. Snapshot the theme, app, UI record and approvals to prove the update did not mutate them.
- [x] T6 REQ-UIK-012.N2 Refuse update for incompatible legacy theme CSS
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_012_N2_incompatible_theme_refuses_before_mutation
  - red: AssertionError: 0 != 1: ui update accepted and applied incompatible legacy CSS (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Exercise `@import` and table cases for escaped directives or resource URLs, duplicate declarations, incompatible values, attempted retyping and missing or cyclic references in each applicable scope. Check diagnostic attribution and all project bytes on refusal.
- [x] T7 REQ-UIK-012.B1 Keep an up-to-date complete project byte-identical
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeFoundationTests.test_REQ_UIK_012_B1_complete_same_manifest_is_exact_noop
  - red: pre-existing — complete matching manifest returned without staging
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check the up-to-date message and verify no theme, app, record or approval rewrite when the candidate manifest and complete approved project match. Exercise the installed regression suite for setup and per-file updates.

**Blocking foundation verification.** Finish T1–T7 and record the results below before creating or modifying any editor production code, including the HTML asset, preview bundle, CLI route and local server. Run in freshly set up and upgraded approved disposable projects. Resolve foundation failures before starting T8.

- Run `npm run lint`, `npm run typecheck` and `npm run build`. Verify installed manifest hashes and the setup and update regressions.
- Change light primary to `#FF6600` once per fixture. Inspect the Ecommerce product list and detail default buttons, a reused styled block and stock component samples. Record computed styles for both palettes, Georgia, font weight, spacing, borders, corners, shadows and default, hover, focus and disabled roles. Confirm native legacy colors and retained font references render, including a dark override feeding a derived role in the dark scope.
- Inject the local `#0066FF` action background separately in a feature and reused block, and a local stock button hover color. Record the lint diagnostics and the passing run after replacing each with shared theme values. Show that update preserved the approved files and approval record, and exercise the fixture's explicit design review path.

**Foundation checkpoint evidence.** The 1.8.2 candidate installed and updated the 1.8.1 fixture. All 899 stock hashes matched after fresh setup and update. The active profile remained outside the stock bases. Both installed apps passed `npm run lint`, `npm run typecheck` and `npm run build`. The pinned SDD UI component run passed 100 tests, the full run passed 991 tests, and all 24 registered foundation mutants were caught.

- Chromium checked the installed Thumbnail table and Product information and stock gallery routes in both fixtures, with a disposable stock-sample page for the disabled button and active tab. After the light primary edit, Add product and Edit product computed `rgb(255, 102, 0)` in both apps. The fresh dark display used `rgb(227, 231, 232)`. The upgrade retained `rgba(163, 230, 53, 0.9)` and the derived dark hover retained its hue and computed alpha about 0.72. Light and fresh-dark hover computed alpha 0.8.
- Georgia reached body, headings and controls, including the upgraded font alias and loaded legacy font resource. Body, headings and actions computed weight 450, 720 and 650. Body and heading alignment computed center and right. Default buttons computed 40 px height, 7.5 px gap, 12.5 px inline padding, 2 px border and 16 px corner. Keyboard focus produced a 5 px blue ring. The stock disabled sample computed opacity 0.27. The reused Stock by location card computed 28 px gap and vertical padding, a 22.4 px corner and a 2 px ring. The upgraded active tab started with its preserved 0 2 px 6 px shadow and both tabs took the configured 0 3 px 8 px 1 px shadow.
- Independently injected `bg-[#0066FF]` in feature JSX and a reused block and `hover:bg-[#0066FF]` in the stock button. Each `npm run lint` exited 1 and named the file and local value. The syntax probes also caught variant and template classes, escaped CSS and `@apply`, inline CSS and SVG presentation values, an attempted alias redeclaration and direct repainting of the default button with another valid theme token. Shared roles, token-derived geometry, structural sizing and the existing dynamic geometry passed the final lint run.
- Update retained the customized stock button, reused block, font layout and design approval bytes. Status named theme drift. The explicitly reviewed disposable migration passed lint after returning the button and block to their shared roles. `approve design` on that fixture cleared its review list and status showed the 1.8.2 design as approved.
- The all-components `/gallery` landing page reproduced an existing client hydration error on both the 1.8.1 baseline and candidate. The two selected Ecommerce routes loaded and verified directly, and the stock samples rendered on the disposable route using the unchanged stock components.

### Wave 2 · Theme editor (T8–T31)

- [x] T8 REQ-UIK-011.S1 REQ-UIK-011.B1 REQ-UIK-012.S1 REQ-UIK-012.S2 Deliver the real standalone editor through setup and update
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_011_S1_REQ_UIK_011_B1_REQ_UIK_012_S1_REQ_UIK_012_S2_deliver_actual_editor
  - red: AssertionError: standalone editor is missing from the manifest (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Add the single editor page and its packaged preview assets to the shipped manifest. Red and green the real asset assertions in new, empty-folder and both legacy migration fixtures, and verify manifest hashes. Complete the interactive behaviors in the tasks below.
- [x] T9 REQ-UIK-013.S1 REQ-UIK-013.B1 Open the editor using the configured project's active theme
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_S1_REQ_UIK_013_B1_open_configured_theme
  - red: AssertionError: the CLI did not print an editor URL (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Use a real local listener and browser against `client` with the saved 16 px radius and a separate default-only fixture. Check the URL, one page, schema controls, samples, exact startup bytes and no runtime Next server dependency. Assert loopback binding, authenticated reads and response headers. Include the CLI and editor-path preflight.
- [x] T10 REQ-UIK-013.N1 Refuse to open when the project has no configured UI
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N1_require_ui_setup
  - red: AssertionError: 2 != 1: the CLI refused ui theme as an unknown command (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Require exit 1, missing setup diagnostic, no URL or session, and no new or changed theme.
- [x] T11 REQ-UIK-013.N2 Refuse to open when the configured theme is missing or unreadable
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N2_missing_or_unreadable_theme
  - red: AssertionError: 2 != 1: the CLI did not report a missing or unreadable active theme (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Cover missing and injected unreadable file and the launch error contract. Check the exact file diagnostic, no URL and no changes to the project.
- [x] T12 REQ-UIK-013.N3 Keep a session bound to the exact project's theme
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N3_keep_exact_theme_binding
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Refuse a sibling path, launch escapes, and substitution of the resolved file or directory between launch and a request. Verify the original and sibling themes and records retain their bytes. Check unexpected route and request fields.
- [x] T13 REQ-UIK-013.N4 Refuse to open an invalid active theme
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N4_reject_invalid_active_theme
  - red: AssertionError: 2 != 1: the CLI did not report invalid active CSS (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check invalid light `#FG6600`, decoded forbidden CSS syntax, bundled-key type changes and incomplete active profiles at launch. Name the file and offending key or rule, emit no URL and preserve bytes.
- [x] T14 REQ-UIK-014.S1 REQ-UIK-014.B1 Save valid edits in submission order and keep the latest draft visible
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_S1_REQ_UIK_014_B1_save_edits_in_order
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Cover dark-only change and reopening, and deferred validation/saves for the three rapid edits. Assert one save in flight, sample updates, latest status, acknowledged disk version and untouched light values. Compare computed alias and state styling between light and dark samples.
- [x] T15 REQ-UIK-014.N1 Reject an invalid edit without a write
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_N1_reject_invalid_edit
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Enter `#FG6600` with valid stored font and color, observe the diagnostic and last valid sample, and assert no write invocation and unchanged active bytes.
- [x] T16 REQ-UIK-014.N2 Keep the valid edit draft visible on a write failure
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_N2_atomic_failure_preserves_draft_and_mode
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Inject permission and atomic replacement failures for the 20 px draft. Check save error, unsaved status, original bytes and temporary-file cleanup. Cover preservation of file mode on a successful replacement.
- [x] T17 REQ-UIK-014.N3 Preserve intervening file changes and require reload after a conflict
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_N3_conflict_and_recovery_under_shared_lock
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Change exact disk bytes after opening. Test the final comparison before replace, rejected reuse of the conflicted view with a fresh hash, reload to a new view, and preservation of the downloadable valid draft before reload. Run a real editor save against an update in separate processes to verify lock and snapshot ordering and recovery of a pending update journal.
- [x] T18 REQ-UIK-014.N4 Refuse edit calls outside the authorized editor session
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_N4_require_authorization_and_origin
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Test missing or wrong secret, Host and Origin checks on validation and write calls, and foreign Origin on reads. Check unchanged theme bytes and absence of secrets in log or response data.
- [x] T19 REQ-UIK-014.S2 Report design drift after an edit and preserve approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_S2_edit_preserves_approval_and_reports_drift
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Start with approved design bytes. Save another primary, check the exact approval and UI record bytes, theme-specific status and existing check and approval gate decisions. In the disposable fixture, explicitly approve the revised design and confirm drift clears.
- [x] T20 REQ-UIK-015.S1 REQ-UIK-015.B1 Download the complete shown theme from customized and default projects
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_015_S1_REQ_UIK_015_B1_download_complete_custom_and_default_themes
  - red: AssertionError: the standalone editor did not ship Download (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check one complete import-compatible CSS file across all scopes, types, custom keys and component states. Validate both downloads against the same schema and confirm the project files retain their bytes.
- [x] T21 REQ-UIK-015.N1 Refuse download before a theme loads
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_015_N1_download_requires_loaded_theme
  - red: AssertionError: the standalone editor did not ship Download (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check the missing theme feedback and capture download and disk operations to establish that no file is offered or written.
- [x] T22 REQ-UIK-015.S2 Download the valid draft while its write is pending, failed or conflicting
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_015_S2_download_pending_failed_and_conflicted_drafts
  - red: AssertionError: the standalone editor did not ship Download (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Defer, fail and conflict the 20 px save independently. Check the complete shown revision, unchanged indicator and unchanged active bytes during Download.
- [x] T23 REQ-UIK-016.S1 Import a complete theme across two projects
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_S1_transfer_complete_theme
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Download and import actual CSS. Verify custom typed length controls, both palettes, shared defaults, font alias, both samples and app computed styles after reopening, and unchanged source bytes.
- [x] T24 REQ-UIK-016.N1 Reject an incompatible uploaded theme
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_N1_refuse_incompatible_upload
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Test each missing, mistyped or malformed value, duplicate declaration, alias break or cycle and forbidden rule including escapes and bundled-key retyping. Verify specific feedback, original bytes and unchanged previous draft and sample.
- [x] T25 REQ-UIK-016.N2 Preserve the previous draft and sample when import cannot complete
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_N2_upload_save_failure_does_not_replace_active
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Inject independent upload-read and target-write failures. Verify feedback, unchanged bytes and unchanged previous draft and sample.
- [x] T26 REQ-UIK-016.N3 Refuse an import from a stale view until reload
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_N3_conflicted_import_requires_reload
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Compare the intervening bytes and prior preview, reject repeated writes even with the current hash, and check reload uses the current theme and a fresh view.
- [x] T27 REQ-UIK-016.N4 Refuse import calls outside the authorized editor session
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_N4_upload_requires_authorization_and_binding
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Exercise compatible upload validation and save against session, Origin and exact path binding. Verify neither active nor sibling files change.
- [x] T28 REQ-UIK-016.B1 Preserve file bytes for an equivalent import
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_B1_equivalent_import_is_exact_noop
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Import a semantically equivalent scoped model with changed formatting. Assert already-matched status, no atomic replace and exact original bytes.
- [x] T29 REQ-UIK-016.S2 Report design drift after import and preserve approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_S2_import_preserves_approval_and_reports_drift
  - red: AssertionError: False is not true: the CLI has no project-bound theme editor server (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Check saved outcome, exact record and approval bytes, theme-specific status and existing check and gate decisions.
- [x] T30 REQ-UIK-016.S3 Queue an import behind earlier edits
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_S3_import_follows_earlier_edits
  - red: AssertionError: the standalone editor did not ship Upload (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Delay earlier edit validation/save and vary the later upload completion order. Assert final `#0066FF` and its status, input suspension during the accepted import, available Download, and preview replacement on successful import only.
- [x] T31 REQ-UIK-013.S1 REQ-UIK-014.S1 Dogfood the editor controls and sample against the installed standard
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_S1_REQ_UIK_014_S1_editor_controls_and_components
  - red: AssertionError: the standalone editor did not ship the font dialog (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Add a browser interaction check before completing the collapsible tree, mouse-resizable split and responsive panes, inline color and font dialog. Exercise dialog changes to font family, weight and alignment, visible save status, both light and dark component samples and reopening. Record browser evidence including top-bar actions, transfer between two projects and drift clearing after explicit approval in a fixture.

**Editor checkpoint evidence.** The 1.8.2 candidate installed the standalone editor in a new and an empty UI folder and through both 1.8.1 fixture updates. All 900 installed stock hashes matched. Two package regenerations and the editor formatter check preserved the HTML bytes. The pinned full run passed 1,015 tests and the UIK component run passed 124 tests with the Chromium checks enabled. The successful mutation run caught all 60 registered mutants.

- Chromium checked the installed editor's nested palette groups, inline color and error feedback, mouse and keyboard pane resizing, the 390 px narrow layout, and the font dialog. Done saved Georgia, weight 550 and center alignment. The editor reopened with those values and separate light and dark primaries. The underlying Button recipe displayed a 16 px corner, a 1 px outline border, a 3 px keyboard focus ring, disabled opacity 0.5 and derived dark hover alpha 0.8.
- Browser runs delayed validation, the first save and upload-file reading independently. Three rapid edits settled on `#444444`, with at most one save in flight. A queued import reached `#0066FF` after the earlier `#FF6600` edit. Download exported the complete valid 20 px draft during a pending, failed and conflicting save. Missing and malformed uploads, file-read and replacement failures and stale views kept the prior sample and active bytes as specified.
- Chromium downloaded the source CSS and imported it into a second installed project. The source bytes stayed exact. The target passed `npm run lint`, `npm run typecheck` and `npm run build`. The Thumbnail table and Product information and stock gallery routes computed `rgb(255, 102, 0)` and `rgb(0, 102, 255)` for Add product and Edit product, with Georgia, weight 640, 16 px corners, a 22 px custom length value and dark hover alpha 0.8. Explicit fixture design approval cleared editor-induced drift.
- Separate editor and update processes checked the writer lock from the approved snapshot through UI record commit. The editor waited, recovered an interrupted update journal, refused stale writes after an intervening replacement, and opened the current theme on reload.

### Verification repair round

- [x] T32 REQ-UIK-012.N2 REQ-UIK-013.N4 REQ-UIK-014.N1 REQ-UIK-016.N1 Refuse malformed relative colors through all theme entry points (F1)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_012_N2_REQ_UIK_013_N4_REQ_UIK_014_N1_REQ_UIK_016_N1_reject_empty_relative_colors
  - red: AssertionError: accepted malformed relative color color(from red invalid-space 1 0 0) (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Require a typed color error, an active filename and key for CLI refusals, and unchanged editor model and bytes on rejected edits and uploads.
- [x] T33 REQ-UIK-012.S2 REQ-UIK-013.S1 REQ-UIK-014.S1 REQ-UIK-016.S1 Keep valid native color channels and whitespace through update and editor round trips (F2)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_012_S2_REQ_UIK_013_S1_REQ_UIK_014_S1_REQ_UIK_016_S1_round_trip_native_color_syntax
  - red: AssertionError: valid CSS color was refused: incompatible theme test theme: :root --primary: expected color, found rgb(10%, calc(50% - 10%), 30%) (1 test, 1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - Exercise modern HSL channels, RGB and alpha percentage calculations, and CSS color interpolation whitespace. Refuse mixed legacy channel types, invalid spaces, and dimensioned color calculations.

- [x] T34 REQ-UIK-011.S1 REQ-UIK-012.N2 REQ-UIK-016.N1 Prove refusal of malformed profile structure, types and aliases (F6)
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_011_S1_REQ_UIK_012_N2_REQ_UIK_016_N1_refuse_malformed_theme_structure
  - red: pre-existing (after T24) — typed CSS structural refusals already preserved the installed theme
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
- [x] T35 REQ-UIK-013.N3 REQ-UIK-014.N2 Prove refusal of invalid editor records and write-lock failure (F6)
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N3_REQ_UIK_014_N2_reject_bad_record_and_lock_failure
  - red: pre-existing (after T16) — invalid records and lock faults already refused writes
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
- [x] T36 REQ-UIK-013.N3 Prove refusal of substituted file descriptors and paths during a read (F6)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_N3_reject_identity_substitution_during_read
  - red: pre-existing (after T12) — the bound file checks already rejected substitutions during read
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
- [x] T37 REQ-UIK-014.N4 REQ-UIK-016.N4 Prove refusal of malformed request framing and fields (F6)
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_014_N4_REQ_UIK_016_N4_refuse_malformed_request_framing_and_fields
  - red: pre-existing (after T27) — the bound server already rejected malformed authorized submissions
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T38 REQ-UIK-013.B1 REQ-UIK-014.N2 REQ-UIK-014.B1 REQ-UIK-015.S2 Prove default preview, real write refusal, intermediate save order and status-preserving download (F4)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_B1_REQ_UIK_014_N2_REQ_UIK_014_B1_REQ_UIK_015_S2_preserve_visible_draft_and_status
  - red: pre-existing (after T31) — the default preview and preserved draft statuses already behaved as specified
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
- [x] T39 REQ-UIK-016.N1 REQ-UIK-016.N2 REQ-UIK-016.N3 Prove invalid, failed and stale browser uploads retain the prior theme (F5)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_N1_REQ_UIK_016_N2_REQ_UIK_016_N3_keep_previous_theme_through_import_failures
  - red: pre-existing (after T30) — browser import failures already retained the previous valid revision
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
- [x] T40 REQ-UIK-016.B1 Prove browser download and reimport preserves exact file bytes (F5)
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_016_B1_download_and_import_reports_same_values
  - red: pre-existing (after T28) — downloading and reimporting matching values already preserved exact bytes
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T41 REQ-UIK-012.S2 REQ-UIK-012.S3 REQ-UIK-016.S1 Prove actual upgraded styling, approved overrides and uploaded styling in the installed app (F3, F5)
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_012_S2_REQ_UIK_012_S3_REQ_UIK_016_S1_installed_upgrade_and_theme_transfer
  - red: pre-existing (after T31) — installed update and editor transfer already preserved and rendered the active theme
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)
  - With `SDD_EDITOR_PLAYWRIGHT` and `SDD_EDITOR_APP_NODE_MODULES`, verify preserved approved files, named lint failures, the upgraded editor and actual gallery styles, and an unmodified download transferred across projects into the same installed runtime.

- [x] T42 REQ-UIK-013.S1 REQ-UIK-014.S1 Expand the preview into a representative workspace, component states and a live reference for every effective token
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ThemeEditorTests.test_REQ_UIK_013_S1_REQ_UIK_014_S1_render_workspace_states_and_effective_tokens
  - red: AssertionError (after T31): Accent text is persistently visible on its background at open (1 test, 1 failed because the workspace has no persistent Accent pairing)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

**Repair checkpoint evidence.** T32 and T33 reproduced and fixed parser defects. T34–T41 passed as additional proofs of existing behavior. The full pinned run with Chromium and installed-app checks enabled passed 1,025 tests with zero skips, failures or errors. All 15 added mutants were caught using the pinned runner's isolated mutation implementation. All 900 manifest entries verified without regeneration.

- Relative color refusals identify the theme and key across update, open, edit and upload. Modern space-separated HSL accepts numeric or percentage channels, legacy comma-separated HSL retains percentage channels, and percentage calculations in RGB and alpha remain distinct from pixel lengths. Native whitespace in color interpolation and relative functions preserves the stored CSS.
- Browser checks assert the default control and sample values, an actual file write refusal after open, the latest draft and status after each earlier save acknowledgment, all five incompatible upload examples, read and write diagnostics, stale-upload suspension, and byte-identical download/reimport. A transferred browser download reopens in the target without editing the exported CSS.
- The portable installed fixture uses an existing dependency directory. It preserves an approved local font provider and both approved style overrides through a 1.8.1 fixture update. The installed linter reports `#0066FF` at both kept files and passes after their local overrides are migrated. A single gallery runtime compares actual upgraded and imported values in the light and dark editor and both Ecommerce routes, including Georgia, font alias, font weight, corner radius and the custom length.
- Negative tests exercise invalid CSS structure and types, a mistyped alias, a starter type missing a default, invalid records, write-lock refusal, malformed request framing and fields, and file or directory substitutions during a read.

## Mutations

Exact entries for existing setup rollback, journal rollback and update no-op rules are below. Keep their match strings exact as these branches change. The remaining entries identify new rules to register when their task is green. Give each independently testable rule its own unique find/replace pair and run `SDD mutate` before merge.

- M1 REQ-UIK-011.B1 skill/sdd/scripts/sdd.py
  - find: `lambda: was_empty and not target.exists() and target.mkdir(),`
  - replace: `lambda: None,`
- M2 REQ-UIK-012.S1 skill/sdd/scripts/sdd.py
  - find: `for entry in [] if done else reversed(journal["entries"]):`
  - replace: `for entry in []:`
- M3 REQ-UIK-012.B1 skill/sdd/scripts/sdd.py
  - find: `if version == record["version"] and files == record["bases"] and not theme_changed:`
  - replace: `if False:`

- M4 REQ-UIK-011.S1 skill/sdd/scripts/sdd.py
  - find: `return data, parse_theme_file(data, label)`
  - replace: `return data, None`

- M5 REQ-UIK-011.S1 skill/sdd/scripts/sdd.py
  - find: `"bases": files, "kept": {}, "review": {}})`
  - replace: `"bases": dict(files, **{THEME_PATH: "profile"}), "kept": {}, "review": {}})`

- M6 REQ-UIK-011.B1 skill/sdd/scripts/sdd.py
  - find: `undo = [lambda: moved and shutil.rmtree(target),`
  - replace: `undo = [lambda: None,`

- M7 REQ-UIK-011.N1 skill/sdd/scripts/sdd.py
  - find: `raise SddError(f"cannot read {label}: {exc.strerror or exc}") from exc`
  - replace: `return b":root { --radius: 1rem; }"`

- M8 REQ-UIK-012.S1 skill/sdd/scripts/ui_theme.py
  - find: `if k not in theme.scopes[scope]}`
  - replace: `if True}`

- M9 REQ-UIK-012.S1 skill/sdd/scripts/ui_theme.py
  - find: `theme.source = insert_defaults(theme, missing, custom)`
  - replace: `theme.source = insert_defaults(theme, {}, custom)`

- M10 REQ-UIK-012.S2 skill/sdd/scripts/ui_theme.py
  - find: `custom = {k: v for k, v in theme.types.items() if k not in defaults.types and k not in documented}`
  - replace: `custom = {}`

- M11 REQ-UIK-012.S2 skill/sdd/scripts/ui_theme.py
  - find: `values.update(self.scopes[".dark"])`
  - replace: `pass`

- M12 REQ-UIK-012.S1 skill/sdd/scripts/sdd.py
  - find: `writes = [*writes, THEME_PATH]`
  - replace: `writes = [*writes]`

- M13 REQ-UIK-012.S1 skill/sdd/scripts/sdd.py
  - find: `lock = ui_write_lock(project)`
  - replace: `lock = contextlib.nullcontext()`

- M14 REQ-UIK-012.S3 skill/sdd/scripts/sdd.py
  - find: `elif file_sha256(path) != bases[rel]:`
  - replace: `elif False:`

- M15 REQ-UIK-012.N1 skill/sdd/scripts/sdd.py
  - find: `state["theme_bytes"] = read_theme_file(self.root / theme, theme)`
  - replace: `state["theme_bytes"] = b""`

- M16 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `raise ThemeError(f"incompatible theme rule {scope or css[pos:pos + 28]}")`
  - replace: `return theme`

- M17 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `return ESCAPE.sub(decode, text)`
  - replace: `return text`

- M18 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `if re.search(r"(?<![\w-])(?:url|src)\s*\(", functions, re.I):`
  - replace: `if False:`

- M19 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `if key in theme.scopes[scope]:`
  - replace: `if False:`

- M20 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `if not valid_value(types[key], rendered):`
  - replace: `if False:`

- M21 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `if key in definitions and definitions[key] != kind:`
  - replace: `if False:`

- M22 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `raise ThemeError(f"{scope} {owner}: missing reference {key}")`
  - replace: `return "black"`

- M23 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `raise ThemeError(f"{scope} {owner}: reference cycle at {key}")`
  - replace: `return "black"`

- M51 REQ-UIK-012.S1 skill/sdd/scripts/sdd.py
  - find: `if done and "previous_record_inode" in journal:`
  - replace: `if False:`

- M24 REQ-UIK-013.S1 skill/sdd/scripts/sdd.py
  - find: `return record["folder"]`
  - replace: `return "web"`

- M25 REQ-UIK-013.S1 skill/sdd/scripts/ui_theme_editor.py
  - find: `super().__init__(("127.0.0.1", 0), ThemeHandler)`
  - replace: `super().__init__(("0.0.0.0", 0), ThemeHandler)`

- M26 REQ-UIK-013.N1 skill/sdd/scripts/sdd.py
  - find: `if not record_path.exists():`
  - replace: `if False:`

- M27 REQ-UIK-013.N2 skill/sdd/scripts/ui_theme_editor.py
  - find: `raise EditorError(500, "read", f"cannot read {label}: {exc.strerror or exc}") from exc`
  - replace: `raise EditorError(500, "read", "could not read theme") from exc`

- M28 REQ-UIK-013.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `        self.parse(data, self.label)`
  - replace: `        pass`

- M29 REQ-UIK-013.N4 skill/sdd/scripts/sdd.py
  - find: `return parse_theme_file(data, label, defaults)`
  - replace: `return parse_theme_file(data, label, defaults, migrate=isinstance(css, bytes))`

- M30 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `request_fields(body, ("kind", "css", "view", "revision"))`
  - replace: `pass`

- M31 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `or relative.parts[0].lower() == "specs"):`
  - replace: `):`

- M32 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not stat.S_ISDIR(info.st_mode) or identity(info) != expected:`
  - replace: `if not stat.S_ISDIR(info.st_mode):`

- M33 REQ-UIK-014.N2 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not info.st_mode & 0o222 or not os.access(self.path, os.W_OK):`
  - replace: `if False:`

- M34 REQ-UIK-014.N2 skill/sdd/scripts/ui_theme_editor.py
  - find: `raise EditorError(500, "write", f"could not save {self.label}: {exc.strerror or exc}") from exc`
  - replace: `return {"revision": view.revision, "outcome": "saved"}`

- M35 REQ-UIK-014.N2 skill/sdd/scripts/sdd.py
  - find: `os.chmod(tmp, mode)`
  - replace: `pass`

- M36 REQ-UIK-014.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `view.verify(*self.files.read(self.path))`
  - replace: `pass`

- M37 REQ-UIK-014.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if view.conflicted or body["revision"] != view.revision:`
  - replace: `if not view.conflicted and body["revision"] != view.revision:`

- M38 REQ-UIK-014.N3 skill/sdd/scripts/sdd.py
  - find: `transaction_guard = ui_write_lock(project)`
  - replace: `transaction_guard = contextlib.nullcontext()`

- M39 REQ-UIK-014.N3 skill/sdd/scripts/sdd.py
  - find: `                undo_staging(project)`
  - replace: `                pass`

- M40 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if len(token) != 1 or not hmac.compare_digest(token[0].encode("latin-1"), expected.encode("ascii")):`
  - replace: `if False:`

- M41 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if self.headers.get_all("Host") != [self.server.host]:`
  - replace: `if False:`

- M42 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if write and origin != [self.server.origin]:`
  - replace: `if False:`

- M43 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not write and origin and origin != [self.server.origin]:`
  - replace: `if False:`

- M44 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `return  # Authorization and submitted CSS stay out of request logs.`
  - replace: `return super().log_message(format, *args)`

- M45 REQ-UIK-014.S2 skill/sdd/scripts/ui_theme_editor.py
  - find: `view.accept(next_data, replacement)`
  - replace: `view.accept(next_data, replacement); (self.files.root / "specs/ui.json").write_text("{}")`

- M46 REQ-UIK-016.S2 skill/sdd/scripts/sdd.py
  - find: `if path == theme else path`
  - replace: `if False else path`

- M47 REQ-UIK-016.N1 skill/sdd/scripts/ui_theme.py
  - find: `if values and not migrate:`
  - replace: `if False:`

- M48 REQ-UIK-016.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if view.conflicted or body["revision"] != view.revision:`
  - replace: `if kind == "edit" and (view.conflicted or body["revision"] != view.revision):`

- M49 REQ-UIK-016.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `        request_fields(body, expected)`
  - replace: `        request_fields(body, expected) if kind == "edit" else None`

- M50 REQ-UIK-016.B1 skill/sdd/scripts/ui_theme_editor.py
  - find: `if theme.scopes == current.scopes and theme.types == current.types:`
  - replace: `if False:`

- M52 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `message = str(exc).replace(self.server.secret, "[redacted]")`
  - replace: `message = str(exc)`

- M53 REQ-UIK-016.S2 skill/sdd/scripts/ui_theme_editor.py
  - find: `view.accept(next_data, replacement)`
  - replace: `view.accept(next_data, replacement); (self.files.root / "specs/design-approvals.md").unlink()`

- M54 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if exc.status == 409:`
  - replace: `if False:`

- M55 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not self.views and identity(info) != self.launch_id and not recovered:`
  - replace: `if False:`

- M56 REQ-UIK-013.N3 skill/sdd/scripts/sdd.py
  - find: `if folder_from_record() != folder:`
  - replace: `if False:`

- M57 REQ-UIK-014.N3 skill/sdd/scripts/sdd.py
  - find: `if before_replace is not None:`
  - replace: `if False:`

- M58 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if key not in values or values[key] != value.strip():`
  - replace: `if False:`

- M59 REQ-UIK-013.S1 skill/sdd/scripts/ui_theme_editor.py
  - find: `self.page, _ = files.read(files.editor)`
  - replace: `self.page = b""`

- M60 REQ-UIK-014.N2 skill/sdd/scripts/sdd.py
  - find: `os.unlink(tmp)`
  - replace: `pass`

- M61 REQ-UIK-013.N4 skill/sdd/scripts/ui_theme.py
  - find: `if not channels or len(relative) > 2:`
  - replace: `if len(relative) > 2:`
- M62 REQ-UIK-013.N4 skill/sdd/scripts/ui_theme.py
  - find: `if channels[0] not in COLOR_SPACES:`
  - replace: `if False:`
- M63 REQ-UIK-014.S1 skill/sdd/scripts/ui_theme.py
  - find: `return percentage_type`
  - replace: `return "length"`
- M64 REQ-UIK-014.S1 skill/sdd/scripts/ui_theme.py
  - find: `if kind == "p" and (name not in ("hsl", "hsla") or len(comma) > 1):`
  - replace: `if kind == "p":`
- M65 REQ-UIK-014.S1 skill/sdd/scripts/ui_theme.py
  - find: `" ".join(options[0].split())):`
  - replace: `options[0]):`
- M66 REQ-UIK-014.S1 skill/sdd/scripts/ui_theme.py
  - find: `relative_start = re.match(r"\s*from\s+", body)`
  - replace: `relative_start = re.match(r"from +", body)`
- M67 REQ-UIK-014.S1 skill/sdd/scripts/ui_theme.py
  - find: `if name in ("rgb", "rgba") and len({is_color_percentage(channel) for channel in channels}) != 1:`
  - replace: `if False:`
- M68 REQ-UIK-012.N2 skill/sdd/scripts/ui_theme.py
  - find: `if ref and ref[1] in values and types[key] != types[ref[1]]:`
  - replace: `if False:`
- M69 REQ-UIK-011.S1 skill/sdd/scripts/ui_theme.py
  - find: `if not any(key in scope for scope in theme.scopes.values()):`
  - replace: `if False:`
- M70 REQ-UIK-013.N3 skill/sdd/scripts/sdd.py
  - find: `raise error(500, "read", "cannot read specs/ui.json: invalid UI record") from exc`
  - replace: `raise error(500, "read", "cannot read record") from exc`
- M71 REQ-UIK-014.N2 skill/sdd/scripts/sdd.py
  - find: `raise error(500, "write", f"could not access the UI files: {exc.strerror or exc}") from exc`
  - replace: `raise error(500, "write", "could not open theme") from exc`
- M72 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not stat.S_ISREG(info.st_mode) or identity(info) != identity(expected):`
  - replace: `if not stat.S_ISREG(info.st_mode):`
- M73 REQ-UIK-013.N3 skill/sdd/scripts/ui_theme_editor.py
  - find: `if identity(path.lstat()) != identity(info):`
  - replace: `if False:`
- M74 REQ-UIK-014.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if len(lengths) != 1 or self.headers.get("Transfer-Encoding") is not None:`
  - replace: `if not lengths:`
- M75 REQ-UIK-016.N4 skill/sdd/scripts/ui_theme_editor.py
  - find: `if not isinstance(body["view"], str) or not isinstance(body["revision"], str):`
  - replace: `if False:`

Register these new rule mutations at green with the exact implementation file and match text.

| IDs | Task and scenario | Rules to break one at a time |
| --- | --- | --- |
| M4–M6 | T1, REQ-UIK-011.S1 and B1 | Bypass starter schema preflight; put the active profile in manifest bases; skip rollback of the swapped setup folder when the UI record write fails. |
| M7 | T2, REQ-UIK-011.N1 | Delay preflight until setup has already started writing and bypass the filename diagnostic or its early exit. |
| M8–M13 | T3, REQ-UIK-012.S1 and S2 | Overwrite present scoped values; skip missing defaults; drop custom types; resolve dark references against light values; skip journaling the migrated theme; ignore the competing-process lock or drift snapshot. |
| M14 | T4, REQ-UIK-012.S3 | Remove stock update preservation for an approved customized file if the outcome path changes. |
| M15 | T5, REQ-UIK-012.N1 | Bypass early theme-read refusal before the update stages files. |
| M16–M23 | T6, REQ-UIK-012.N2 | Allow an unknown block or directive; skip CSS escape decoding; allow resource URLs; allow duplicate scoped declarations; accept incompatible typed values; allow bundled-key type changes; ignore missing references; allow reference cycles. |
| M24–M29 | T9–T11 and T13, REQ-UIK-013.S1, B1, N1, N2 and N4 | Pick a default UI folder instead of the recorded folder; bind outside loopback; allow startup with missing UI; ignore an unreadable active theme; allow invalid active values; accept incomplete profiles at open. |
| M30–M32 | T12, REQ-UIK-013.N3 | Accept caller-supplied path data; skip exact resolved-project containment at launch; allow file or folder identity replacement at request time. |
| M33–M35 | T16, REQ-UIK-014.N2 and S1 | Ignore unwritable file state; report success before replacement; drop permission-mode or temporary-file handling on atomic writes. |
| M36–M39 | T17, REQ-UIK-014.N3 | Skip final exact-byte comparison; let a conflicted view write using a fresh hash; skip acquiring the common write lock; skip recovery of the update journal under that lock. |
| M40–M44 | T18, REQ-UIK-014.N4 | Accept an invalid session secret; allow wrong Host; bypass same-Origin writes; accept foreign Origin reads; expose the authorization secret through server logs or responses. |
| M45–M46 | T19 and T29, REQ-UIK-014.S2 and REQ-UIK-016.S2 | Clear approval or edit the UI record during save; skip identifying theme bytes as drift if the fingerprint path changes. |
| M47 | T24, REQ-UIK-016.N1 | Accept an import missing a required declaration. |
| M48–M49 | T26–T27, REQ-UIK-016.N3 and N4 | Let an import bypass stale-view handling or session binding where import has distinct dispatch logic. |
| M50 | T28, REQ-UIK-016.B1 | Rewrite the active file for an equivalent scoped model. |

Register separate entries for any additional changed or new observable Python rules introduced during implementation, including rules factored out of `sdd.py` into focused helpers. Where edit and import call the same Python rule, use one mutant and exercise both entry points in tests.
