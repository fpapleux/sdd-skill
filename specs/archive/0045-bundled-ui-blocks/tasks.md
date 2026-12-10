<!-- Planner: one task per scenario (group triangulating happy/boundary
examples of one rule), each negative right after its happy path.

- [ ] T1 REQ-CHK-001.S1 Guest pays for a cart
  - tier: mid
  - test:
  - red:
  - green:

When the constitution asks for a mutation check, add a "## Mutations"
section after the tasks (format: method/format.md):
- M1 REQ-CHK-001.N1 src/cart.py
  - find: `if not items:`
  - replace: `if False:`
-->

## Tasks

The [approved spec](spec.md), [design contracts](design.md), and
[screen catalog](admin-screen-catalog.md) define the implementation.
Work in scope order, starting with Ecommerce. Each batch exercises the
same shipped components an installed project will use.

- [x] T1 REQ-UIK-009.S1 REQ-UIK-009.B1 Deliver the complete admin UI bundle through setup
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiSetupDeliveryTests
  - red: AssertionError: False is not true : setup omitted ADMIN-CATALOG.md (2 tests, failures=2: both real setup destinations omitted the index)
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 2 tests, OK)

  In `tests/test_sdd.py`, use the real installed UI bundle for
  `AdminUiSetupDeliveryTests`. Name the methods
  `test_REQ_UIK_009_S1_setup_installs_admin_catalog` and
  `test_REQ_UIK_009_B1_setup_in_empty_web_installs_admin_catalog`.
  Assert that setup exits successfully, ships the required indexes,
  catalogued implementations and gallery, and records the shipped hashes.
  Run both tests together against the current bundle and capture missing
  admin assets before writing the new files. Build the batches below and
  regenerate the manifest through the existing release helper. Rerun both
  setup tests against the finished bundle.

- [x] T2 REQ-UIK-009.N1 Refuse setup with a missing shipped admin block
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiLifecycleTests.test_REQ_UIK_009_N1_setup_refuses_missing_admin_block
  - red: pre-existing (after T1) — the installed manifest guard checks every source before setup writes
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 1 test, OK)

  Add `test_REQ_UIK_009_N1_setup_refuses_missing_admin_block` to
  `tests/test_sdd.py`. Delete the listed Product List Table block from a
  temporary installed bundle and compare the project before and after the
  refused setup. Assert that the output names the file and setup leaves
  the target folder and UI record absent. The generic manifest guard is
  expected to satisfy this scenario once T1 provides the bundle. Record
  that evidence with SDD's pre-existing behavior notation if it passes.

- [x] T3 REQ-UIK-010.S1 Update an approved pre-catalog app to the admin kit
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiLifecycleTests.test_REQ_UIK_010_S1_update_adds_admin_catalog
  - red: pre-existing (after T1) — the existing update algorithm adds and replaces manifest files and reports design drift
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 1 test, OK)

  Add `test_REQ_UIK_010_S1_update_adds_admin_catalog`. In an isolated
  fixture, set up and approve the pre-catalog app, switch the installed
  standard to the candidate bundle, run update, and assert the indexes,
  gallery, and block files against the new manifest. Verify the record and
  design-drift status. Reuse the current file update logic.

- [x] T4 REQ-UIK-010.S2 Preserve an approved project file at a new admin path
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiLifecycleTests.test_REQ_UIK_010_S2_update_preserves_admin_block_clash
  - red: pre-existing (after T1) — the existing update algorithm keeps approved project files at newly shipped paths
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 1 test, OK)

  Add `test_REQ_UIK_010_S2_update_preserves_admin_block_clash`. Put
  different project-owned bytes at the chosen new block's path and approve
  the fixture. Update and verify preserved bytes, the clash record, and
  availability of the other admin files.

- [x] T5 REQ-UIK-010.N1 Refuse update with a missing shipped admin block
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiLifecycleTests.test_REQ_UIK_010_N1_update_refuses_missing_admin_block
  - red: pre-existing (after T1) — the shared manifest guard rejects incomplete updates before any project write
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 1 test, OK)

  Add `test_REQ_UIK_010_N1_update_refuses_missing_admin_block`. Use a
  pre-catalog approved app and the missing-file fixture from T2. Verify
  the error names the block and the app and UI record match the pre-run
  snapshot.

- [x] T6 REQ-UIK-010.B1 Verify an already current admin kit is a no-op
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.AdminUiLifecycleTests.test_REQ_UIK_010_B1_update_current_admin_catalog_is_noop
  - red: pre-existing (after T1) — matching manifest and version trigger the existing early return
  - green: result: exit 0, no test report: each test’s outcome is unknown (Ran 1 test, OK)

  Add `test_REQ_UIK_010_B1_update_current_admin_catalog_is_noop`. Approve
  a fixture with the installed catalog and matching manifest. Run update
  and verify the already-current result and identical app and record.
  For T3–T6, capture pre-existing behavior where the earlier bundle work
  and existing CLI already make the test pass.

### T1 implementation batches

For each batch, reconcile all covered reference options with the approved
baseline. Define each option's slots and fixed regions in its composition
contract before building it. Add a preview using the shipped implementation
and data fixtures with the states defined for that option. Run lint, format
check, type check, and build in the sample app. Open that batch's gallery
previews and record the rendered layout and exercised block IDs.

| Batch | Work and ownership under the admin folders | Check before moving on |
| --- | --- | --- |
| 1. Ecommerce | Add the baseline map in `tools/admin_catalog_baseline.json`, the generator and checker in `tools/admin_catalog.py`, and their tests in the Python suite. Establish the block/composition metadata, gallery and index entry points. Build Products list/detail/edit first, then Dashboard, Orders, Customers, and Shipments. Build the shared blocks these screens use. | Compare the thumbnail table with two sets of columns (SKU, Category, Stock and Location, Reorder status). Verify search, filter, sort, detail link, and row actions. Verify the nested stock card, In stock switch and label, and representative empty/error states. Finish all Ecommerce catalog entries. |
| 2. Project Management | Add dashboard, project portfolio and detail, team and member views, issue views, and inbox. Reuse filters, identity cells, records, timeline and board blocks from Ecommerce. | Exercise board/list/calendar or timeline selection, and verify an inbox selection updates the detail pane while the inbox stays visible. |
| 3. Payment Processor | Add analytics and operations dashboards, transactions, customers, subscriptions, invoices, and payment developer tools. | Verify an invoice updates its split preview when selected, and confirm the intended amount, status, and action placement in transaction and subscription views. |
| 4. AI Chat App | Add composers and conversations, API platform, workflows, automations, document and research compositions, application views, skills, and agent views. | Exercise prompt submission against fixture behavior, selected trace and artifact panels, run/review states, and a representative tabbed settings view. |
| 5. Workspaces | Add document/notes/review, spreadsheets and data views, design workspaces, media and motion, and 3D compositions. Keep the primary surface, navigation, tools, properties, and timeline in each option's named regions. | Verify document selection, spreadsheet ribbon and tab navigation, and representative canvas selection showing the correct inspector. |
| 6. Todo | Add task collection/editor, project task collections, activity, settings, trash, and notifications. | Verify list/board/calendar selection and completion or restore behavior on the gallery data. |
| 7. Original and Settings | Add the Original dashboards, user and task views, and shared settings under `blocks/admin/settings/`. | Verify settings section navigation, billing/plan and integration regions, and keyboard-operable notification switches. |
| 8. Developers | Add usage, API keys, webhooks, and event/log explorer. | Verify period selection, filter and detail placement in logs, and masked credential fixtures. |
| 9. Pages | Add sign-in, registration, recovery, and access/missing/service-state compositions. | Verify labelled fields and the expected navigation or recovery action for each example. |

### Integration and release verification

1. Link the generated indexes from the shipped `CATALOG.md` and the gallery.
   Update `UI-RULES.md`, the lint boundary, and `skill/sdd/method/ui.md`.
   Dogfood an operator choosing an Ecommerce composition and an operator
   whose screen has no matching composition. Verify the agent records
   the choice and fields or reports the gap.
2. Verify the release check rejects a whole option removed from
   implementation, indexes, gallery, and manifest together. Verify duplicate
   IDs, unresolved references, drifted manifests, and stale indexes. Perform
   the full catalog check against all three approved snapshots.
3. Generate a fresh app from the full bundle. Verify every published route
   resolves and renders the expected composition. Check every required
   block appears in a matching preview. Run the four npm checks and the
   SDD test suite. Reconcile all catalog entries with the approved baseline.
4. In a separate pre-catalog SDD app, capture existing screen fields and
   interactions, apply the candidate kit with UI update, review flagged
   changes, and migrate a product screen. Check search, filtering, sorting,
   links, and actions with the original project data. Present the gallery
   for operator design approval through the existing SDD workflow.
5. Submit the results through the SDD results gate. Release the complete
   bundle through the repository's existing release process.

The only new Python logic planned here is release tooling. Setup and
update reuse the existing `sdd.py` rules, so the constitution's mutation
check for new or changed `sdd.py` rules is not triggered by this plan.
