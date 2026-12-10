# Admin UI standard design

## Approach

- Ship the admin catalog, components, and gallery in the existing Next.js
  app bundle. The UI manifest gives setup and update their file list and
  fingerprints (REQ-UIK-009, REQ-UIK-010).
- Model the choice as screen purpose → composition → named slots and
  blocks. Keep types, field adapters, and controls close to their blocks.
  Compose with the existing SDD templates and layout, patterns, and shadcn
  primitives. Use the SDD theme tokens. Define card nesting per composition.
- Keep each composition's metadata next to its implementation. Build the
  agent-facing Markdown and gallery navigation from those records. Compare
  the independently reviewed inventory with the shipped entries, since a
  manifest consistency check alone cannot detect an omitted composition.
- Keep project queries, mutations, permissions, and persistence with their
  calling feature. Compositions control the placement and presentation of
  fields, states, and actions. Gallery fixtures exercise real UI interactions
  against demo data.
- Update page-building guidance, UI rules, and the migration guide together.
  An agent presents the allowed choices, records a choice and the project
  slots, and reviews the rendered page against the gallery. The existing
  update and design approval workflow carries the kit into an older SDD app.

## Components and interfaces

Paths under `app/` below are relative to the shipped UI app at
`skill/sdd/ui/app/`.

| File or directory | Responsibility | Trace |
| --- | --- | --- |
| `components/blocks/admin/<area>/<block>/` | Reusable implementation and metadata. Use `settings/` and `shared/` for the agreed cross-section families. | REQ-UIK-009, REQ-UIK-010 |
| `components/compositions/admin/<area>/<purpose>/<option>/` | Typed slot contract, declared composition metadata, implementation and fixture. A preview uses the same component as the calling page. | REQ-UIK-009, REQ-UIK-010 |
| `app/gallery/admin/`, `app/gallery/page.tsx` | Approved option navigation and previews. Each preview route imports and owns its listed template and ships with the app. | REQ-UIK-009, REQ-UIK-010 |
| `ADMIN-CATALOG.md`, `ADMIN-BLOCKS.md`, `CATALOG.md`, `UI-RULES.md`, `eslint.config.mjs`, `skill/sdd/method/ui.md` | Discoverability, constrained composition, gallery and migration guidance, and semantic styling rules for blocks. | REQ-UIK-009, REQ-UIK-010 |
| `tools/admin_catalog.py`, `tools/admin_catalog_baseline.json`, `tools/ui_release.py`, `skill/sdd/ui/manifest.json`, `tests/test_sdd.py` | Generate and check the indexes, collect release evidence against the approved catalog, and verify setup and update. Reuse the existing UI CLI. | REQ-UIK-009, REQ-UIK-010 |

- interface: Admin block record
- interface: Admin composition record
- interface: Admin composition component
- interface: Admin gallery route
- interface: Admin catalog release check

## Test strategy

- Use the current isolated repository fixtures in `tests/test_sdd.py`.
  Feed the real shipped manifest to setup and an approved pre-catalog app
  to update. For missing files, edit only a temporary installed copy,
  delete the same listed block in each case, and compare the project
  before and after each refusal. Use a project-owned file at the chosen
  new block's path to exercise the clash case.
- Exercise the release checker against the approved catalog snapshot and
  fixtures for omitted entries, duplicate IDs, broken paths, and stale
  generated indexes. Include a fixture that omits an entire option from
  files, manifest, and index together. The production build checks imports
  and slot bindings. Visit every preview and reconcile rendered composition
  and block IDs with the release report.
- In the gallery verify thumbnail cells with two schemas, named switch
  labels, nested stock cards, loading/empty/error states, keyboard and
  responsive behavior, and representative selection and form actions.
  Dogfood operator choice, including the no-fit case. In the older project,
  reconcile files flagged by update and compare the migrated page's data,
  search, filters, sort, links, and actions before and after the migration.
- Test command: `python3 -m unittest tests.test_sdd`
- Test one: `python3 -m unittest {name}`
- Test component: `python3 -m unittest tests.test_sdd -k REQ_{prefix}_`

In the sample app also run `npm run lint`, `npm run format:check`,
`npm run typecheck`, and `npm run build`.

## Failure modes

- FM1 An indexed shipped block file is missing at setup → REQ-UIK-009.N1
- FM2 An indexed shipped block file is missing at update → REQ-UIK-010.N1
- FM3 A project file already occupies a new block path → REQ-UIK-010.S2
- FM4 A repeat update would rewrite an already current kit → REQ-UIK-010.B1
- FM5 Setup cannot write a manifest-listed file and must roll back → REQ-UIK-001.N10
- FM6 Update stops after some file writes and must roll back → REQ-UIK-005.N7
- FM7 Unapproved local UI drift conflicts with adopting the kit → REQ-UIK-005.N5
- FM8 The consumer expects fetched catalog assets to be available at setup → N/A: the catalog metadata and assets are shipped as local files
- FM9 An installed catalog file differs from its manifest at setup → REQ-UIK-001.N9
- FM10 A same-version manifest change would be skipped on update → REQ-UIK-005.B5
- FM11 An approved local edit or deletion needs reconciliation after update → REQ-UIK-005.S1, REQ-UIK-005.S3, REQ-UIK-005.S5, REQ-UIK-002.S1

## Contracts

### Admin block record

- Input: `block.json` with `id`, `name`, `contains`, `bestFor`,
  `placement`, the local entry file, and usage areas where shared. Use a
  stable admin-relative ID.
- Output: one block index entry and a resolved local component import.
  Other compositions refer to the ID.
- Errors: the release check reports a duplicate ID, missing field, or
  unresolved implementation path.

### Admin composition record

- Input: `composition.json` with `id`, `area`, `purpose`, `name`,
  `bestFor`, `template`, `blockIds`, local entry file, and gallery entry.
  Its contract holds ordered regions, card nesting, field presentation,
  action placement, permitted variants and slots, states and interactions,
  keyboard and focus behavior, and responsive arrangement.
- Output: one choice in the catalog under its screen purpose, with ordered
  regions, fixed placement, available slots, and a preview link.
- Errors: the release check reports an unrecognized block ID, missing
  preview or entry, duplicate composition ID, or missing baseline option.

### Admin composition component

- Input: typed, named slots for the approved composition. Pass display
  data and action handlers from the feature, through client adapters
  where required. Bound regions and element order stay in the component.
  Supply search, filter and sort state and callbacks to list controls.
  Any sorting support added to the existing DataTable is opt-in.
- Output: the arranged content regions for the declared template. The host
  page, including each gallery route, imports and renders that template
  once and passes the composition into its slots. Keep this boundary for
  both regular admin pages and workspace shells.
- Errors: the TypeScript build reports unsupported required slot bindings.
  Configured data errors use the composition's SDD error state.

### Admin gallery route

- Input: stable ID of a shipped composition in the approved catalog.
- Output: a gallery page linked from the catalog and using that
  composition's own implementation, SDD theme, and demo fixtures. Capture
  exercised block IDs and rendered states for release evidence.
- Errors: an unknown ID follows the app's normal missing route behavior.
  The release check reports any indexed preview that fails to resolve.

### Admin catalog release check

- Input: the three approved Markdown snapshots identified in Scope,
  resolving from the active or archived change and checked against their
  hashes, plus the reviewed baseline option/block map, shipped metadata,
  generated indexes, and app manifest. Include detailed Product
  compositions and shared aliases in the map.
- Output: a report mapping each reviewed composition and required block to
  shipped implementation and gallery evidence, and confirming that files
  and hashes match. `tools/admin_catalog.py --check` is the release command.
- Errors: missing baseline coverage, conflicting IDs, unresolved paths,
  missing previews, or manifest/index drift produce a finding naming the
  affected entry and a nonzero exit.
