<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **The standard is files in the skill; sdd.py only copies and hashes them** (rule 2). `skill/sdd/ui/` holds `manifest.json` and `app/`, the Next.js tree (Base UI, shadcn `base-nova`, `mist`, lucide, RSC, Tailwind 4: all shadcn components, layout layer, templates, `UI-RULES.md`, `CATALOG.md`, `eslint.config.mjs`, gallery page, pinned `package.json`, no lock). Its content is design work (rule 1). Rejected: the shadcn CLI at set-up (Node, network).
- **Three records, split by who may delete what.** The UI record `specs/ui.json` (folder, version, bases, kept files, files to review, and the item hashes at the last approval, used to name drift); the design profile `<folder>/design/` (the theme `theme.css`, the project's own components, the changed-files record `approved.json`); the design approvals `specs/design-approvals.md` (an `## Approvals` table). Rows sit outside the UI record so a deleted record is still detected. A project component is any file under `<folder>/` that is not shipped, not `theme.css` or `approved.json`, and not excluded: `app/**/page.*` not on the manifest, `.next/`, `out/`, `*.tsbuildinfo`, `next-env.d.ts`, `node_modules/`, `.git/`, the lock files (npm, pnpm, yarn, bun), and junk (`.DS_Store`, `Thumbs.db`, `*~`, `*.swp`, `*.bak`, `*.orig`).
- **Drift is one fingerprint compared with the last row**, as REQ-APR-002 does for the constitution (`append_approval` and `approval_rows` reused; design rows have their own `DESIGN_ROW` pattern, `· fingerprint (<12 hex>)\s*$`, as they carry no level). The naming hashes sit in `specs/ui.json`, which is fingerprinted, so editing them is drift naming the UI record; with no design row the item is `never approved`. A UI record or approvals file that fails to read (`OSError`, `UnicodeDecodeError`, `ValueError`) is a `problem` naming the file: drift, never a traceback.
- **Gates refuse through `analyze()`**, as `CONSTITUTION_ERROR` does: one line per reason, so approve spec, plan, results and amend, advance verified and archive refuse with both and change nothing. approve constitution, approve design and new don't call it. `early_lines` adds the REQ-UIK-003 next line after the constitution's (REQ-ORC-004). Rejected: a guard in six commands.
- **All or nothing: check, stage, swap, UI record last.** Set-up writes the app into `specs/.sdd/ui-staging/` (git-ignored by a `*` `.gitignore`), then `os.replace`s it onto the folder (an empty folder is removed first), then writes `specs/ui.json`; an `OSError` removes what was moved, restores the empty folder and names the file. Update stages each new file, then swaps: each replaced file is moved to `staging/backup/` first, listed in `staging/journal.json`; on an `OSError` the backups go back, added files are removed, and `specs/ui.json` is untouched. A staging folder left by a killed run is undone from its journal, then deleted, before the next set-up or update. approve design writes the approvals header if absent, `approved.json`, `specs/ui.json`, then the row.
- **Paths:** `inside(path, base)` is true when the nearest existing ancestor of `path.resolve()`, or a parent of it, is `os.path.samefile` to `base`, so `SPECS/web` on a case-insensitive disk is refused. Versions compare as integer tuples (`1.10.0` > `1.9.0`). The shipped tree carries `.gitattributes` (`* text eol=lf`, binary types `-text`) in `ui/` and in `ui/app/`, so a clone or checkout doesn't rewrite shipped bytes.
- **Release step (rule 9), outside sdd.py:** `tools/ui_release.py <shadcn checkout> <scratch app>` copies the regenerated components into `ui/app/`, records the upstream commit, rewrites the manifest with the SKILL.md version, then in a temporary copy runs `npm install`, lint, the formatter check and build, and checks the manifest on a fresh `git clone`. Paths are arguments (rule 6).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: ui setup
- interface: ui update
- interface: approve design
- interface: specs/ui.json
- interface: design profile
- interface: specs/design-approvals.md
- interface: skill/sdd/ui/manifest.json
- interface: design fingerprint
- **`UI_DIR = SKILL_DIR / "ui"`; `load_standard() -> (version, files)`** (REQ-UIK-001.N6, N9, REQ-UIK-005.N4): reads the manifest, refuses a listed file that is missing or whose SHA-256 differs.
- **`Project.ui_state() -> dict`** (REQ-UIK-003, REQ-UIK-006): `has_ui`, `rows`, `problem` (UI record or profile missing or unreadable, approvals file unreadable), `fingerprint`, `drift`, `items` (each named drifted item), `review`. Nothing is read when there is no `specs/ui.json` and no row.
- **`analyze()`** gains, next to the constitution error, `the design has unapproved changes: <items>: review the gallery, then sdd approve design; the gates refuse until then`, or the `problem` (REQ-UIK-004).
- **`cmd_check`**: with no active change and `has_ui` or rows, prints the design findings only and exits 1 on drift or a `problem`, 0 otherwise; with an active change they come from `analyze()` (REQ-UIK-003).
- **`cmd_status`** prints `design: <folder> · standard <version> · approved` or the drift line, then `to review: <files>`; `--json` gains `design_drift` and `design` only when `has_ui` or rows (REQ-UIK-003.S1, REQ-UIK-005.S1, REQ-UIK-006.S2).
- **`cmd_ui_setup`, `cmd_ui_update`, the `design` branch of `cmd_approve`; `build_parser`**: `ui setup [folder]` (`nargs="?"`), `ui update`, `approve design`; `approve --evidence` defaults to `""`, so a missing one gets "approval needs --evidence", exit 1, every gate; `design` is dispatched before `project.current()` (REQ-UIK-001, REQ-UIK-002, REQ-UIK-005).
- **`tools/ui_release.py`** (repository only, not shipped), the release step above.

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`, as the existing classes do: `UiSetupTests`, `DesignApproveTests`, `DesignDriftTests`, `DesignGateTests`, `UiUpdateTests`, `NoUiTests`.
- Test double, the fake standard: a tiny `ui/` folder per test (manifest version 1.2.0 or 1.3.0; button, dialog, table, carousel, rating), installed with `mock.patch.object(sdd, "UI_DIR", ...)`; N6 and N9 drop a file or alter its bytes; REQ-UIK-001.N10 and REQ-UIK-005.N7 patch `os.replace` and the copy helper to raise `OSError` on the n-th call. One test checks the real `skill/sdd/ui/` manifest.
- Gate and check refusals assert as the REQ-APR-002 tests do: exit 1, `assertIn` of the design error in `Repo.run`'s combined stdout and stderr, and the change file unchanged.
- REQ-UIK-001.S2 patches `subprocess.Popen` and `subprocess.run` to fail if called. Mutation check (rule 4): one `## Mutations` entry per rule, pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Method changes (design work, project rule 1)
- `phases/init.md` and `phases/propose.md`: ask whether the project has a UI; if so, `SDD ui setup <folder>`. A new `method/ui.md`: turn the operator's colors, fonts, logo and screenshots into `theme.css`, build only from `CATALOG.md` and `UI-RULES.md`, show the gallery, then `approve design`; design changes go through a change. `format.md`: the three records. `SKILL.md`, README, RELEASE_NOTES, the version (rule 9), and the release step in the release checklist.

## Failure modes
- FM1 not initialized, no folder named, a UI already set up → REQ-UIK-001.N5, REQ-UIK-001.N1, REQ-UIK-001.N4
- FM2 a folder outside the project (`..`, absolute, a symlink resolving outside), inside specs/, a file, not empty → REQ-UIK-001.N2, REQ-UIK-001.N8, REQ-UIK-001.N7, REQ-UIK-001.N3
- FM3 the shipped standard lacks a file or a file is corrupt → REQ-UIK-001.N6, REQ-UIK-001.N9, REQ-UIK-005.N4
- FM4 sdd.py installs packages or runs Node → REQ-UIK-001.S2
- FM5 approve design with no evidence (argparse exit 2), no UI, rows but no record, no profile, nothing changed → REQ-UIK-002.N1, REQ-UIK-002.N3, REQ-UIK-002.N5, REQ-UIK-002.N4, REQ-UIK-002.N2
- FM6 a drifted item not named: theme, component added (anywhere in the folder), changed or removed, shipped file changed or removed, UI record → REQ-UIK-003.S1, REQ-UIK-003.N1, REQ-UIK-003.N9, REQ-UIK-003.N5, REQ-UIK-003.N6, REQ-UIK-003.N2, REQ-UIK-003.N3, REQ-UIK-003.N7
- FM7 a one-byte edit missed, or lock, packages, build output, pages or junk counted → REQ-UIK-003.B1, REQ-UIK-003.B2, REQ-UIK-003.B3
- FM8 the profile or the UI record deleted to escape the check → REQ-UIK-003.N4, REQ-UIK-003.N8, REQ-UIK-004.N4, REQ-UIK-004.N6
- FM9 a gate passes with drift or a never-approved UI, or shows one reason of two → REQ-UIK-004.N1, REQ-UIK-004.N2, REQ-UIK-004.N3, REQ-UIK-004.N5, REQ-UIK-004.N7
- FM10 drift blocks what it must not → REQ-UIK-004.B1, REQ-UIK-004.B2, REQ-UIK-004.S3
- FM11 an update overwrites a changed file or a project file, or deletes a removed-upstream file → REQ-UIK-005.S1, REQ-UIK-005.S4, REQ-UIK-005.S3, REQ-UIK-005.B2
- FM12 an update during drift, at the same or an older version, with no UI or no profile → REQ-UIK-005.N5, REQ-UIK-005.B3, REQ-UIK-005.N1, REQ-UIK-005.N2, REQ-UIK-005.N3, REQ-UIK-005.N6
- FM13 a kept file leaves the watch after approval → REQ-UIK-005.B4
- FM14 a project without a UI sees a design line or a refusal → REQ-UIK-006.S1, REQ-UIK-006.S2, REQ-UIK-006.N1, REQ-UIK-006.B1
- FM15 a design row not read as the reference, or the first approval failing on a missing approvals file → REQ-UIK-002.S2, REQ-UIK-002.N2, REQ-UIK-002.B1
- FM16 a UI record or approvals file that can't be read crashes or passes → REQ-UIK-003.N10, REQ-UIK-003.N11, REQ-UIK-004.N8
- FM17 next hides the drift → REQ-UIK-003.S4
- FM18 check with no active change reports nothing → REQ-UIK-003.N2, REQ-UIK-003.N3, REQ-UIK-003.N4, REQ-UIK-003.N7, REQ-UIK-003.N8, REQ-UIK-003.B1
- FM19 the naming data deleted or edited, or a never-approved UI naming nothing → REQ-UIK-003.N7, REQ-UIK-004.N5
- FM20 a clone or checkout rewrites line endings of shipped files → N/A: `.gitattributes` pins them and the release step checks the manifest on a fresh clone
- FM21 `SPECS/web` or a case variant of the root slips past on a case-insensitive disk → REQ-UIK-001.N8, REQ-UIK-001.N2
- FM22 a kept clash path named twice, or "changed" at the next update → REQ-UIK-005.S4, REQ-UIK-005.B4
- FM23 versions compared as text (`1.10.0` < `1.9.0`) → N/A: compared as integer tuples
- FM24 a removed file's marker equals a file's content → N/A: file entries are length-tagged, the removed tag is not
- FM25 set-up or update stops part way (a failing write, a killed run) → REQ-UIK-001.N10, REQ-UIK-005.N7
- FM26 an update re-adds an approved deletion, or calls a changed manifest at the same version up to date → REQ-UIK-005.S5, REQ-UIK-005.B5

## Contracts
### ui setup
- Input: `sdd.py ui setup <folder>`. Errors in order, `error: …`, exit 1, nothing written: not initialized; `a folder is required`; `this project already has a UI`; `folder must be inside the project` (absolute, or resolving outside the root); `folder must be outside specs/`; `<folder> is not a folder`; `<folder> is not empty`; the standard's missing or mismatching file; an `OSError` while writing names the file, project unchanged.
- Output: exit 0; every manifest file under `<folder>/`, `<folder>/design/theme.css` from `ui/profile/`, then `specs/ui.json`; prints each file written and `install: cd <folder> && npm install`.
### ui update
- Input: `sdd.py ui update`. Errors in order: not initialized; `no UI is set up`; the `ui_state` problem or drift error; the standard's missing or mismatching file; `installed standard <a> is older than <b>`. Same version and manifest `files` equal to `bases`: `already up to date`, exit 0, nothing written. An `OSError` while writing names the file, project unchanged.
- Output: per new manifest path: base matched → replaced; file missing (an approved deletion) → not re-added, review `deleted`; differs → kept, review `changed`; new path taken, or a path already kept → kept, review `clash`, kept list; old path no longer shipped → kept, review `removed upstream`, kept list. Then `specs/ui.json` with the new version and bases; prints each file and its outcome.
### approve design
- Input: `sdd.py approve design --evidence <text>`. Errors in order: `approval needs --evidence`; `no UI is set up` (no record, no row); `the UI record is missing (specs/ui.json)` (rows, no record); an unreadable record or approvals file; the missing profile; `nothing changed since approval` (fingerprint equals the last row's).
- Output: writes the approvals file's header if absent; `approved.json`; `specs/ui.json` with `review` cleared and `approved` set; computes the fingerprint; appends `design` (first) or `design (re-approval)` with `<evidence> · fingerprint <12 hex>`.
### specs/ui.json
- JSON, `sort_keys`, indent 2: `folder` (relative, POSIX), `version`, `bases` {path: sha256 hex}, `kept` {path: "removed upstream" | "clash"}, `review` {path: reason}, `approved` {item: sha256} (absent until the first approval). A project has a UI when the file exists.
### design profile
- `<folder>/design/`: `theme.css` (the theme; missing means the profile is missing), `approved.json` ({`changed`: [paths]}, written by approve design, read by nothing). Project components are defined in Approach, not by this folder.
### specs/design-approvals.md
- `## Approvals` table, `| Gate | Date | Evidence |`; the newest row matching `DESIGN_ROW` is the reference. Rows and no `specs/ui.json` → `the UI record is missing (specs/ui.json)`.
### skill/sdd/ui/manifest.json
- `version` (the SKILL.md version at release), `upstream` {repository, commit}, `files` {path under `app/`: sha256 hex}. `ui/profile/` and `tools/` are not on it.
### design fingerprint
- First 12 hex of SHA-256 over, sorted by path, `path NUL f<length> NUL bytes` for: `specs/ui.json`, `theme.css`, each project component and kept file, each shipped file not kept whose hash differs from its base (missing: `path NUL r NUL`, which no file entry can equal). A kept path counts once, as a component. Nothing else counts.
