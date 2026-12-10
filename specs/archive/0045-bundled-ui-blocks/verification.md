<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results); a mini change moves to
verified with sdd.py advance verified, or with approve results in ultra. -->

## Verification

- Date: 2026-12-10 · Verifier: subagent (strong)
- Tests: pinned `SDD test full` → `result: exit 0, no test report: each test's outcome is unknown`. The unittest transcript reports 984 tests, OK.
- Check: `SDD check --stage verify` → OK. Five pre-existing behavior warnings concern T2–T6. The initial check also requested this independent Verifier record.
- Replay: `SDD replay --base 34bb605` → `replay: 6 confirmed, 0 mismatch, 0 skipped`. T1's missing ADMIN-CATALOG.md assertion failed against the base. T2–T6 passed now and explicitly depend on T1. The underlying source validation, file replacement, clash, drift and early-return rules already exist at the base.
- Mutate: `SDD mutate` → `no mutations are planned: nothing to run`. The candidate leaves sdd.py unchanged. Six release-checker regression tests passed, including an option removed together with its route, generated indexes and manifest entry.
- Coverage: coverage.py branch measurement under the six checked-in release tests covered 84/105 branches in admin_catalog.py. Supplemental disposable probes brought this to 105/105, including malformed records, broken previews, bad baseline maps, missing/archived snapshots, unexpected entries and unknown scopes. ui_release.py covered 10/42 branches across the existing helper. Its sole added line ran the real catalog check. The unmeasured error paths belong to unchanged upstream import, scratch, argument, command-failure and fresh-clone handling outside these scenarios. The full upstream regeneration and clone-after-commit phases were not exercised. Browser checks do not measure TypeScript branch coverage.

| Scenario | Test in tests/test_sdd.py | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-UIK-009.S1 | test_REQ_UIK_009_S1_setup_installs_admin_catalog | pass | yes · success, indexes, complete inventory, routes, file and record hashes |
| REQ-UIK-009.N1 | test_REQ_UIK_009_N1_setup_refuses_missing_admin_block | pass | yes · exit 1, missing path, absent app and record, unchanged project |
| REQ-UIK-009.B1 | test_REQ_UIK_009_B1_setup_in_empty_web_installs_admin_catalog | pass | yes · pre-existing empty directory, successful installed bytes and record |
| REQ-UIK-010.S1 | test_REQ_UIK_010_S1_update_adds_admin_catalog | pass | yes · prior approval, add/replace, manifest hashes/version and status drift |
| REQ-UIK-010.S2 | test_REQ_UIK_010_S2_update_preserves_admin_block_clash | pass | yes · successful update, retained bytes, clash in review and kept maps |
| REQ-UIK-010.N1 | test_REQ_UIK_010_N1_update_refuses_missing_admin_block | pass | yes · exit 1, missing path and identical project snapshot |
| REQ-UIK-010.B1 | test_REQ_UIK_010_B1_update_current_admin_catalog_is_noop | pass | yes · successful current-version output plus identical app/record bytes, inodes and mtimes |

- Catalog and browser: reconciled all three approved snapshots, 891 manifest hashes, all 142 linked options and 86 block IDs. Chromium loaded every production route, checked its composition, loading/empty/error and retry, and 390px overflow. Conditional tabs, wizard steps and collection views revealed every declared block on its own route. No JavaScript page errors. The fresh sample passed lint, format, typecheck and production build. These checks cover named routes and representative actions, not every possible action sequence.
- Field review: both Thumbnail table schemas keep a linked image/name in the first cell, filters before the table and row actions last. Receipt, linked row, nested stock summary, keyboard stock switch with its following accessible label, and editor form submission worked. Cross-control sorting and selected-record editing exposed F2 and F3.
- Choice and migration: recorded four Product list options with purposes and gallery links. Synthetic input selected Thumbnail table and bound project image/name, code, depot, units, search, filters, sorts, links and receipt. A tactile hardware test with no matching interaction produced a design-gap record. A disposable approved 1.2.0 app updated to 1.9.0 with the pinned CLI. Its existing table-path file survived and was flagged. Moved its project-owned unit into a project component, restored the shipped implementation and bound the original data/handlers to the real composition. Before/after browser observations matched for three rows and fields, search by code, depot filter, both sort directions, empty results, original detail route and a three-unit receipt. Both app versions typechecked. The old approval was a synthetic fixture precondition. The migrated app awaits design review.

Findings:

- F1 (design behavior, T1) The approved shared data-state rule preserves card or panel boundaries. Product information and stock renders three cards and two tabs in ready. Loading, empty and error each remove all cards, both tabs and the stock heading. AdminComposition replaces all children with one generic DataState. Proposed disposition: retain prescribed regions and show state content and recovery within them. Verify stock detail and representative multi-region layouts across all four states.
- F2 (design behavior, T1) In Thumbnail table, toolbar Price correctly returns Field folio, Studio tray, Reading lamp on its own. After selecting the Stock column, choosing Name or Price in that toolbar leaves Reading lamp, Studio tray, Field folio with Stock still marked ascending. Proposed disposition: give both controls one effective sort, update the active indicators and test alternating controls against actual row order.
- F3 (design behavior, T1) Thumbnail table → Reading lamp opens the correct detail. Edit product drops the selected ID and populates Field folio / FF-104 instead of Reading lamp / RL-207. Proposed disposition: carry the selected record into the editor and bind its initial fields. Cover a non-default row through detail, edit and save.

Verdict: GAPS — seven CLI scenarios passed. Three approved-scope gallery behaviors require repair and independent re-verification.

### Round 2 — repaired 1.9.0 candidate

- Date: 2026-12-10 · Verifier: subagent (strong)
- Tests: pinned `SDD test full` → `result: exit 0, no test report: each test's outcome is unknown`. The unittest transcript reports 984 tests, OK. All seven scenario rows above remain pass/yes.
- Check: `SDD check --stage verify` → OK, five reviewed pre-existing T2–T6 warnings. Replay: `SDD replay --base 34bb605` → `replay: 6 confirmed, 0 mismatch, 0 skipped`. Mutate: `SDD mutate` → `no mutations are planned: nothing to run`. The core CLI remains unchanged.
- Release and coverage: the catalog check reconciled the three approved snapshots, 142 compositions and 86 blocks. All 894 final file hashes matched the manifest in the source kit, production sample and disposable installation. A fresh pinned-CLI setup using the repaired kit passed lint, format, typecheck and production build. Six release-checker regression tests and supplemental isolated probes reran under coverage.py: 105/105 catalog branches and 10/42 existing release-wrapper branches, including its added invocation. The first-round limits on upstream regeneration, post-commit clone verification and TypeScript branch coverage still apply.
- F1 closed. Across all 142 routes at 390px and 1366px, Chromium checked ready, loading, empty and error (1,136 views), preserved card nesting, scoped action availability, retry and overflow. No browser errors or duplicate DOM IDs. All declared blocks appeared on their assigned routes. Stock detail retained three cards, its nested summary, two tabs and its heading in each state. Independent checks included first-render loading, keyboard recovery, disabled header actions, and a previously open row menu closing when data expired and reopening after retry.
- F2 closed. Switching from Stock to Name or Price changed the actual row order and cleared the old ascending indicator. Switching back to Stock and reversing it updated the rows, toolbar and header together. Saved prices 29.05, 29.12 and 29.90 sorted numerically. Changing schema reset an unavailable sort field. Both thumbnail schemas retained linked identity, filter and action placement.
- F3 closed. The selected ID reached detail, editor and save. With JavaScript disabled, Reading lamp / RL-207 and Studio tray / ST-203 each rendered the correct editor fields. A keyboard save of a revised tray SKU updated its detail while the lamp retained its original SKU. Publishing a lamp change left the folio intact. Saving a draft separately from the published product reopened that draft in the same browser tab.
- Migration and choice: a new 1.2.0 fixture ran its working product page before the real CLI update to the repaired 1.9.0 kit. Update preserved and flagged the project-owned table path. After retaining the project unit and adopting the shipped table, before/after browser data matched exactly for three rows, search, depot filtering, both sort directions, detail navigation, empty results and receiving three units. Both fixture versions typechecked. The four documented options, Thumbnail table bindings and no-fit design gap were recorded using synthetic inputs. Only the disposable older design received a synthetic prerequisite approval.
- Remaining limits: Chromium exercised representative interaction sequences. Fixture persistence is local to the browser tab. Operator design/results approval and release remain separate decisions.

Verdict: PASS

### Round 3 — local build 1.8.1

- Date: 2026-12-10 · Verifier: subagent (strong)
- The skill metadata, manifest and candidate release note identify 1.8.1. The README documents local BUILD increments. An independent comparison with the pre-correction snapshot found exactly one changed manifest field, the version. All 894 paths and SHA-256 hashes, upstream provenance, the approved proposal, spec and three catalog snapshots matched. Round 2's rendered UI, migration behavior, build and coverage evidence therefore applies to the identical app payload. The earlier 1.9.0 label records the build those checks originally exercised.
- Fresh setup with the pinned CLI recorded 1.8.1 and installed all 894 expected file hashes. Pinned T1, T3 and T6 passed (2 setup, 1 update, 1 already-current no-op). The full suite passed 984 tests. The full catalog check passed for 142 compositions and 86 blocks. The verify-stage check returned OK with the same five reviewed warnings for existing CLI behavior. The version correction introduced no open findings.

Verdict: PASS
