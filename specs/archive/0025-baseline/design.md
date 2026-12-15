<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec.md; anything new goes back as a question. -->

## Approach
- **A baseline is a feature change with a `baseline_from` line, created by its own command** (REQ-BSL-001, REQ-BSL-002). `cmd_baseline` runs `new`'s refusals, then refuses while another baseline is open, picks the number (0000 when specs/archive/ holds no `NNNN-` folder and no `0000-` folder exists, else `next_number()`), asks git for the catch-up record before any write, then writes `new`'s seven standard files, `findings.md` from a template, and the front-matter lines. Rejected: `new --baseline` (it would share `new`'s numbering and output, which the spec keeps unchanged: REQ-BSL-001.S3).
- **The baseline's spec gate is its archive** (REQ-BSL-005). `approve spec` on a baseline branches to `approve_baseline()`: every check first (ultra, status, `--tests`, the standard spec checks, the archive folder, the hold record for `hold`), then every text built in memory with the merge code `archive` uses, factored into `merge_plan()`, then an access check on every file to be written, then the writes in the spec's order: capability specs, lexicon, `specs/holds.md`, proposal.md last, then the folder move. Rejected: `approve spec` then a separate `archive` at spec-approved (the stall the Intent describes; archive wants verified).
- **Tested means what the verify stage means, plus a valid link** (REQ-BSL-010, REQ-BSL-011, REQ-BSL-009). One reader of the project's test files (`project_text_files()` filtered by `is_test_path()`, searched with `scenario_pattern()`) and one reader of a `test-links.md` serve the open baseline's check and count, the approval's count and coverage gaps, and the hold's closure. Each command reads the files once.
- **The hold record copies the defect log's pattern** (REQ-BSL-013, REQ-BSL-006 to REQ-BSL-009): a `HoldRecord` reader with the first problem, a row written with `\|` escapes, only sdd.py writing it, an invalid record refusing the plan gate (fail closed). Unlike the defect log, it is written whole with `write_atomic()` after an `os.access()` check, since `os.replace` succeeds over a read-only file. The closure is computed at each read and never written.
- **The agent rules live in a new phase file**, `method/phases/baseline.md` (project rule 1: design work, checked by review and a dogfood run): touch nothing, doubtful behavior as known gaps, the findings report, the linking decision material, the capability-by-capability review, the test decision at the gate.
- **Release 1.9.0** (rule 9: a small functional change raises MINOR; 1.8.2 is the last release on main). The size cap warning on this change (spec over 400 lines) was accepted by the operator (round 2, Q1).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: baseline
- interface: hold lift
- interface: approve spec --tests
- interface: specs/holds.md
- interface: test-links.md
- interface: findings.md
- **`is_baseline(fm) -> bool`**: the `baseline_from` key is present, whatever its value (REQ-BSL-003; Known gaps).
- **`cmd_baseline`** and the `baseline` subparser (`slug`, `--title`, `--capability` repeatable; no `--type`, `--size`, `--assurance`) (REQ-BSL-001, REQ-BSL-002). Order: `require_init`; slug; `parse_capabilities` and the registry checks of `new` (shared as `check_declared(project, declared)`, called by both); an open baseline among `in_flight()` (`is_baseline`, status not in `TERMINAL`) refuses; then the number; for a catch-up, `catch_up(project, last)`; then the writes and the output. `last` = the archived `NNNN-` folder with the highest number (name breaks a tie). The notes come from `open_adders(project, skip)`: each folder of specs/changes/ in sorted order, not archived or abandoned, whose Requirements hold an untagged requirement (the test `analyze` uses for "also added by in-flight change").
- **`catch_up(project, last) -> (commit or None, [paths])`** (REQ-BSL-002), run from the project root: `git log -1 --format=%H --diff-filter=A -- specs/archive/<last>/`; then `git diff --name-only --no-renames --relative -z <commit> --` (tracked files, the working tree against the commit, deletions included) and `git ls-files --others --exclude-standard -z` (untracked, ignored left out); paths under `specs/` dropped, deduplicated, sorted. A shallow clone (`git rev-parse --is-shallow-repository` prints `true`, checked first), an `OSError`, a non-zero exit, an empty hash or output that is not UTF-8 (read as bytes, decoded strictly, `UnicodeDecodeError` caught) at any step returns `(None, [])`. `-z` keeps paths unquoted; `--relative` keeps them relative to the project root when it is a subfolder of the repository.
- **`templates/change/findings.md`** (new): `# Findings`, a blank line, one HTML comment naming what the report holds (`method/phases/baseline.md`).
- **`analyze()`** (REQ-BSL-003, REQ-BSL-004, REQ-BSL-010): no size-cap warning when `is_baseline(fm)`; while the effective status is draft or clarifying, `check_baseline(project, path, reqs, secs, err)`: the findings report (absent: the needs-report error; `OSError` or `UnicodeDecodeError`: `cannot read findings.md`; after `strip_comments` and dropping the first `# Findings` line, nothing but blanks: the needs-report error), the Known gaps bullet (`has_bullet`), and, when `test-links.md` exists, `read_links()`'s problems.
- **`read_links(folder, refs, files) -> (links, problems)`** (REQ-BSL-010): `links` maps a scenario reference to `(path, name)` for each valid row; the path is the text before the first `::` and the name the rest, and a name that holds `::` (a pytest ID such as `Class::method`) is found when each of its parts is in the file; problems are the errors of the contract below. `files` is the test-file dict, read only when the file exists.
- **`test_files(project) -> dict`, `tested(refs, files) -> set`** (REQ-BSL-011, REQ-BSL-009): the verify stage's definition, kept in one place; the verify stage's loop calls `tested()` too.
- **`baseline_count(refs, tested_set, links) -> (n, m, k)`** (REQ-BSL-011): `m = len(refs)`, `n = |tested ∪ linked|`, `k = |linked − tested|`; `refs` are the change's scenarios, [REMOVED] blocks having none.
- **`cmd_status`** (REQ-BSL-003, REQ-BSL-011, REQ-BSL-007, REQ-BSL-013): for a baseline the counts line ends `<n> lines (baseline: no size cap)` in place of `<n>/<cap> lines`; while it is open, `  tests: <n> of <m> scenarios have a test (<k> by link)` follows the counts line. Whether or not a change is active, after the defect line: one hold line per open row of the record (waiting or closed, REQ-BSL-009), or `holds: <problem>`. JSON: `"holds"` always present (`[]` with no record); JSON counts unchanged.
- **`cmd_approve`** (REQ-APR-005, REQ-BSL-005, REQ-BSL-006): the `--tests` option (any string, default None). Before the evidence check, `--tests` on a gate other than spec refuses. After the change is read: a baseline's spec gate with `--ultra` refuses; `--tests` on a change that is not a baseline refuses; a baseline's spec gate goes to `approve_baseline`. In the plan branch, after the status check and `require_intent_for_ultra`, a feature change calls `hold_gate(project)`; a defect or hardening change does not.
- **`approve_baseline(project, path, args, evidence)`** (REQ-BSL-005): size and status as the spec gate; `--tests` missing or not hold/proceed; `require_intent_for_round`; `analyze(…, "spec")` errors, open questions, Critic; `specs/archive/<id>` exists; for `hold`, `read_holds()` problem. Then `merge_plan(project, path, history_note="baseline: recorded as observed")`, the per-capability coverage gaps added to its Known gaps lines, the lexicon merge, the new record text, and the new proposal.md text (the `spec` row with `<evidence> · tests: <decision>`, `spec_hash` over the new main text, status `archived`). Each file to write is checked with `os.access` (an existing file, else its folder), and so is every folder the run writes into or moves between (specs/, specs/archive/, specs/changes/, each capability folder, or its parent when it is new); a write that raises `OSError` gives `cannot write <path>`. Output: archive's lines, the count line, the final line.
- **`merge_plan()`** (REQ-BSL-005): the in-memory part of `cmd_archive` moved out unchanged (requirements merged, gaps routed, history line), with a history note and extra gap lines per capability file as parameters; `cmd_archive` calls it with neither, so its output and files stay as today.
- **`HoldRecord`, `read_holds(project)`, `hold_row(cells)`** (REQ-BSL-013): reads `specs/holds.md` as UTF-8, comments blanked with line numbers kept; problems in the contract below; rows numbered from 1 after the header, separator rows skipped.
- **`hold_states(project, record, files) -> [dict]`** (REQ-BSL-009, REQ-BSL-007): per open row, in record order, `{"baseline", "since", "closed", "tested", "scenarios"}`. The archived `spec.md` is parsed for untagged and [MODIFIED] requirements; each still in `living_scenarios()` contributes its current scenarios; a scenario counts when `tested()` or a row of the archived `test-links.md` whose file is a test file still containing the name. An unreadable or missing archived spec gives 0 of 0 and `closed: false`; an unreadable links file gives no link. Test files are read only when the record has an open row.
- **`hold_gate(project)`** (REQ-BSL-006): the record's problem refuses; open rows not closed refuse with one message naming them, in record order.
- **`cmd_hold_lift`** and the `hold lift <baseline> --evidence` subparser (REQ-BSL-008).
- **Method and docs:** see "Method changes".

## Method changes (design work, project rule 1)
- **`method/phases/baseline.md`** (new), the rules the known gaps rely on, as steps:
  1. *Before:* the installed sdd.py is 1.9.0 or later; `SDD baseline <slug> --title … [--capability …]`; read the created line and the catch-up lines; for each `note:` line, the operator abandons that change when the baseline records its requirements.
  2. *Touch nothing:* no edit, create, rename or delete of code, tests, data or configuration; reading and running the existing tests is allowed when it changes no tracked file, never a test that can write to a database or an outside service (the must-never covers data), and never one that logs a defect. Only the change folder is written.
  3. *Record as observed:* a requirement states what the code does now, with scenarios from the code and its tests. Behavior that looks like a bug, a leftover or an unapproved change is written as observed and flagged: a finding `F<n>` in `findings.md` and a known gap `- F<n> <what> (REQ-…)` naming it. Never write doubtful behavior as intended, and never leave a finding without its gap.
  4. *Catch-up:* only the listed files and the behavior they reach; new behavior untagged, changed behavior `[MODIFIED]`, gone behavior `[REMOVED]`. With no git history, compare the whole code with the living spec. The list is printed once: before asking for the approval, rerun the diff from `baseline_commit` (`git diff --name-only <commit>` and the untracked files) so edits made during a long draft are seen. List in findings.md the open changes that touch the same capabilities, for the operator.
  5. *Capability by capability:* name the capabilities first and confirm them with the operator; draft and review one capability at a time (Spec Author subagents per capability allowed, one writer to spec.md); the Critic round audits every capability (subagents per capability allowed, merged into one round); the operator reviews a digest per capability before the gate.
  6. *Findings report* (`findings.md`, for the developers): the findings; the tests that exist (how many, where); how many recorded scenarios have a test naming them and how many an existing test proves without naming them; the rough effort of linking those and of writing the missing tests; the test coverage gap, matching `SDD status`'s tests line.
  7. *Linking:* before the gate, give the operator those figures and ask whether to link; when they say yes, write `test-links.md` (format.md), one row per scenario and existing test, never renaming or changing a test; run `SDD check`. A file counts only when it is a real test of the project; a failing or unrun linked test is reported in findings.md. Tell the operator that a link counts only for the baseline and its hold: a later change that modifies a linked requirement needs tests named after its scenarios.
  8. *Gate:* tell the operator the tests line and the coverage gap, ask hold or proceed, and record `SDD approve spec --evidence "<their words>" --tests hold|proceed`; never `--ultra`, never the agent's choice; approve the baseline while it is the active change. `next` and `status` show the plain spec gate. When a write fails part way, restore the modified files and remove the files the run created (new capability specs, a new lexicon or holds.md), for example `git restore` and `git clean` of exactly those paths, then approve again.
  9. *Hold:* `specs/holds.md` is written only by sdd.py; `SDD hold lift <id> --evidence` only on the operator's words. Never write a file that names scenarios only to get past a hold.
- **`SKILL.md`:** a `baseline` row in the phase table; "Not built yet" keeps `full` and `harden`; `metadata.version` 1.9.0.
- **`overview.md`:** "Changing code that has no spec yet" points to `baseline`; script rows for `SDD baseline`, `SDD hold lift`, `approve spec --tests`, the status tests and hold lines; the files tree gains `holds.md`, `findings.md`, `test-links.md`.
- **`format.md`:** front matter `baseline_from` and `baseline_commit` (written by `baseline`, never edited); sections for `findings.md`, `test-links.md` and `specs/holds.md` (the contracts below).
- **`method/ultra.md`:** a plan gate refused by a hold pauses the run for the operator; `hold lift` is never run in ultra; a baseline's questions on doubtful behavior are never answered by the agent. **`phases/clarify.md`:** the ultra answering rule names that exception.
- **`phases/approve.md`:** a baseline's spec gate takes `--tests` and archives; a plan gate refused by a hold: show the hold line, the options (tests, links, or the operator lifts it). **`phases/archive.md`:** a baseline is archived by its spec approval. **`roles/spec-author.md`, `roles/spec-critic.md`:** in a baseline, follow `method/phases/baseline.md`.
- **README:** status, roadmap (0025 done, 1.9.0; v2 row), "Existing codebases" row, the limitation lines, the test count. **RELEASE_NOTES 1.9.0:** a Behavior entry per requirement group, method entries.

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`. `BaselineBase(Base)`: production project; `baseline(slug, *caps)`; `ready(...)` sets the Topics (`COVERED_TOPICS`), the sessions requirements of REQ-BSL-005.S1 (three scenarios), Known gaps, `findings.md` with text, a complete Critic round of `ok` verdicts, optional Terms, `tests/test_ses.py` and `test-links.md`.
- Classes: `BaselineNewTests` (REQ-BSL-001), `BaselineCatchUpTests` (REQ-BSL-002), `BaselineSizeTests` (REQ-BSL-003), `BaselineFindingsTests` (REQ-BSL-004), `BaselineLinkTests` (REQ-BSL-010), `BaselineCountTests` (REQ-BSL-011), `BaselineApprovalTests` (REQ-BSL-005, REQ-APR-005.N8), `HoldRecordTests` (REQ-BSL-013), `HoldGateTests` (REQ-BSL-006), `HoldStatusTests` (REQ-BSL-007), `HoldLiftTests` (REQ-BSL-008), `HoldClosureTests` (REQ-BSL-009). Hold fixtures for the plan gate: `DesignedBase.designed()` first, then the record, the archived baseline and the living spec written as the approval writes them; one test per class builds them through the real approval. Mini feature, defect and hardening drafts for BSL-006.N2, B2, B4 come from `new` and `fill`.
- Test doubles: `mock.patch.object(sdd, "today")` (BSL-005, BSL-008.S1, BSL-013.S2); a git repository through the `GIT` helper with `GIT_CEILING_DIRECTORIES` (BSL-002); no git program by `PATH` set to an empty temp folder (BSL-002.N4); read-only files by `os.chmod(0o444)`, restored in cleanup, skipped as root (BSL-005.N10, BSL-008.N5); a folder in place of a file and non-UTF-8 bytes (BSL-004.N5, N6, BSL-010.N11, BSL-013.N5, BSL-006.N5).
- BSL-013.B1: the JSON entry has no evidence key (REQ-BSL-007), so the test asserts `status --json` lists the hold with no `holds:` problem, the row line splits into 6 unescaped cells, and `sdd.read_holds()` returns the evidence with its pipe.
- Mutation check (rule 4), with the pinned `SDD mutate` (rule 7), one entry per rule: number 0000 vs `next_number()`; the `0000-` folder fallback; the open-baseline refusal; the untagged filter of the notes; the highest archived change; `--diff-filter=A`; the `specs/` filter; `--others`; `--exclude-standard`; the no-history fallback; the size-cap exemption; the status size text; the absent, comment-only and unreadable findings checks; the gaps bullet check; each `test-links.md` error; a link counting as tested; `k` excluding tested scenarios; the `--tests` missing, value and non-baseline refusals; the baseline ultra refusal; the archive-exists check; the record read for `hold` only; the coverage gap condition `n < m`; the history note; the hold row for `hold` only; the access check before the writes; the feature-only plan gate; the invalid-record refusal; the closure (all scenarios, removed requirements out, current scenarios, links, missing archive open); the closed status line; the lift refusals (evidence, no open hold, invalid, unwritable) and the single row changed.
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Failure modes
- FM1 an initial baseline takes 0001, or `new` starts taking 0000 → REQ-BSL-001.S1, REQ-BSL-001.S2, REQ-BSL-001.S3
- FM2 an existing 0000 folder is reused, overwritten or makes the baseline a catch-up → REQ-BSL-001.B1
- FM3 open or abandoned changes turn an initial baseline into a catch-up → REQ-BSL-001.S4, REQ-BSL-001.B1
- FM4 a refused baseline leaves a folder or changes the active change → REQ-BSL-001.N1, REQ-BSL-001.N3, REQ-BSL-001.N4, REQ-BSL-002.N1
- FM5 the notes miss an adding change, name one with no requirement, or edit it → REQ-BSL-001.S4, REQ-BSL-001.B3
- FM6 no `--capability` gives an error or a malformed capabilities line → REQ-BSL-001.B2
- FM7 the catch-up starts from an open change instead of the last archived one → REQ-BSL-002.B2, REQ-BSL-002.S1
- FM8 the wrong commit is recorded, or the short hash is not its first 12 characters → REQ-BSL-002.S1, REQ-BSL-002.B1
- FM9 the list holds specs/ paths or ignored files, misses untracked or deleted files, or is unsorted → REQ-BSL-002.S1, REQ-BSL-002.B3, REQ-BSL-002.B4
- FM10 no repository, no git program or an uncommitted archive folder raises or refuses → REQ-BSL-002.N2, REQ-BSL-002.N3, REQ-BSL-002.N4
- FM11 git prints paths relative to the repository top or quoted → N/A: git runs from the project root with `--relative` and `-z`
- FM12 a later git step fails after the commit is found → N/A: every git failure takes the no-history path, before any write
- FM13 the size-cap warning shows for a baseline, or goes for other changes → REQ-BSL-003.S1, REQ-BSL-003.S2, REQ-BSL-003.B1
- FM14 a missing, template-only, folder or non-UTF-8 findings report passes or raises → REQ-BSL-004.N1, REQ-BSL-004.N2, REQ-BSL-004.N5, REQ-BSL-004.N6, REQ-BSL-004.B2
- FM15 the template comment counts as a gap, or "- None" does not → REQ-BSL-004.N3, REQ-BSL-004.S2
- FM16 the baseline checks fire on other changes → REQ-BSL-004.B1, REQ-BSL-011.S2
- FM17 the approval passes while a baseline check fails → REQ-BSL-004.N4, REQ-BSL-010.N9
- FM18 a bad link row, header, scenario, repeat, path or name passes → REQ-BSL-010.N1, REQ-BSL-010.N2, REQ-BSL-010.N4, REQ-BSL-010.N5, REQ-BSL-010.N6, REQ-BSL-010.N7
- FM19 a links file that is a folder raises → REQ-BSL-010.N11
- FM20 linking writes or renames a test file → REQ-BSL-010.S1, REQ-BSL-010.S2
- FM21 a test name with spaces, or an empty or absent links file, gives an error → REQ-BSL-010.B1, REQ-BSL-010.B2, REQ-BSL-010.B3
- FM22 the count adds invalid links, README mentions, or counts a tested and linked scenario twice → REQ-BSL-011.N1, REQ-BSL-011.N2, REQ-BSL-011.B2, REQ-BSL-011.S1
- FM23 a baseline with no requirement crashes the count → REQ-BSL-011.B1
- FM24 `--tests` missing, misspelled or on another change passes, or the open-question error comes first → REQ-BSL-005.N1, REQ-BSL-005.N2, REQ-BSL-005.N3, REQ-BSL-005.N4
- FM25 a baseline's spec approval is marked ultra, or other ultra approvals change → REQ-APR-005.N8, REQ-APR-005.S1, REQ-APR-005.B2
- FM26 an existing archive folder, an invalid record or an invalid lexicon is found after a write → REQ-BSL-005.N5, REQ-BSL-005.N7, REQ-BSL-005.N8
- FM27 `proceed` reads the hold record → REQ-BSL-005.B3
- FM28 an unwritable capability spec leaves the baseline approved or moved → REQ-BSL-005.N10
- FM29 a write fails after the access check, part way through → N/A: accepted in Known gaps; recovery restores modified files and removes created ones (baseline.md step 8)
- FM30 the coverage gap is written when all are tested, missing otherwise, in the wrong capability, or not for `hold` → REQ-BSL-005.S1, REQ-BSL-005.S4, REQ-BSL-005.B2, REQ-BSL-005.B4
- FM31 the history line lacks the baseline note or the modified and removed actions → REQ-BSL-005.S1, REQ-BSL-005.S3
- FM32 "- None" is carried as a gap → REQ-BSL-005.B1
- FM33 the approval row lacks the decision, or the hold row carries it → REQ-BSL-005.S1, REQ-BSL-005.S2, REQ-BSL-013.S1
- FM34 a record is written for `proceed` → REQ-BSL-005.S1
- FM35 a failed record write leaves part of the file → N/A: `write_atomic` replaces the whole file or nothing
- FM36 a pipe in the evidence breaks the row → REQ-BSL-013.B1
- FM37 a record without header, with a short row, an unknown status, or unreadable passes or raises → REQ-BSL-013.N1, REQ-BSL-013.N2, REQ-BSL-013.N3, REQ-BSL-013.N5
- FM38 status creates the record or fails without one → REQ-BSL-013.B2
- FM39 the plan gate misses an open hold, refuses for a lifted one, or skips mini and ultra → REQ-BSL-006.N1, REQ-BSL-006.S1, REQ-BSL-006.S2, REQ-BSL-006.N2, REQ-BSL-006.N3
- FM40 an invalid or unreadable record lets a feature plan through → REQ-BSL-006.N4, REQ-BSL-006.N5
- FM41 a defect or hardening plan gate reads the record → REQ-BSL-006.B2, REQ-BSL-006.B4
- FM42 several holds are named partly, or a lift releases the others → REQ-BSL-006.B3, REQ-BSL-008.B1
- FM43 hold lines or JSON entries are missing, list lifted holds, or need an active change → REQ-BSL-007.S1, REQ-BSL-007.S2, REQ-BSL-007.S3, REQ-BSL-007.B1
- FM44 a lift with empty evidence, an unknown or lifted baseline, no record, an invalid or unwritable record changes the file → REQ-BSL-008.N1, REQ-BSL-008.N2, REQ-BSL-008.N3, REQ-BSL-008.N4, REQ-BSL-008.N6, REQ-BSL-008.N5
- FM45 a lift writes the wrong date or cells → REQ-BSL-008.S1, REQ-BSL-013.S2
- FM46 the closure is written to the record, or stays closed when a test goes → REQ-BSL-009.S1, REQ-BSL-009.N3
- FM47 removed requirements count, or later scenarios are ignored → REQ-BSL-009.B1, REQ-BSL-009.B3
- FM48 an archived link is ignored, or one whose name is gone counts → REQ-BSL-009.S3, REQ-BSL-009.N1
- FM49 a missing archived baseline closes its hold → REQ-BSL-009.N2
- FM50 a closed hold shows as waiting → REQ-BSL-009.S2, REQ-BSL-007.B3
- FM51 an empty `baseline_from` value is not a baseline → N/A: the key's presence marks it (Known gaps)
- FM52 two open rows for one baseline → N/A: only a hand edit makes them (Known gaps); lift takes the first
- FM53 the agent edits code or writes doubtful behavior as intended → N/A: agent rules in method/phases/baseline.md (Known gaps)
- FM54 status --json hides an invalid record → N/A: the problem is added to the JSON notes list
- FM55 two archived folders share the highest number → N/A: the name breaks the tie; only a hand edit makes them
- FM56 a shallow clone hides the commit that archived the last change → REQ-BSL-002.N3, REQ-BSL-002.N2
- FM57 git prints a file name that is not UTF-8 and the decode raises → REQ-BSL-002.N2, REQ-BSL-002.N4
- FM58 files edited during a long draft are missing from the printed list → N/A: baseline.md reruns the diff before the gate
- FM59 a folder the run writes into or moves between is not writable → REQ-BSL-005.N10
- FM60 the access check passes as root while a write still fails → N/A: accepted, Known gaps recovery applies
- FM61 a pytest ID `path::Class::method` is split wrong or never found → REQ-BSL-010.N5, REQ-BSL-010.N6, REQ-BSL-010.B1
- FM62 a submodule's files count differently with and without git → N/A: accepted, the existing test-file listing decides
- FM63 a test file with a non-ASCII name is left out of the test files → N/A: accepted, existing verify-stage behavior, out of scope
- FM64 a baseline approved with `--change` while another change is active → N/A: accepted, baseline.md approves it as the active change
- FM65 archive's defect gate is not run by the baseline approval → N/A: accepted, a baseline runs no test that logs a defect
- FM66 an open change modifies a requirement the baseline also restates → N/A: accepted, baseline.md lists such changes in findings.md
- FM67 a later change modifying a linked requirement loses the link's credit → N/A: accepted, a link counts for its baseline only (baseline.md linking material)
- FM68 an archived link still counts after its scenario was rewritten → N/A: accepted, a link names a test, not its content
- FM69 several holds and lifts interact wrongly → REQ-BSL-006.B3, REQ-BSL-008.B1, REQ-BSL-009.B1
- FM70 a hold recorded when every scenario already has a test shows as closed until lifted → REQ-BSL-009.S2, REQ-BSL-007.B3
- FM71 coverage gap lines stay after the tests catch up → N/A: accepted, retiring gaps is change 0009
- FM72 a file written only to name scenarios, or a test touching data, gets past a hold → N/A: agent rules in baseline.md (Known gaps)
- FM73 an ultra run lifts a hold or answers a doubtful-behavior question → N/A: method rules in ultra.md and clarify.md
- FM74 a catch-up on a detached HEAD, with paths holding spaces, or with the project in a subfolder of the repository lists wrong files → N/A: cannot happen, `git log` works from HEAD detached or not, `-z` keeps paths whole, `--relative` from the project root keeps them project-relative

## Contracts
### baseline
- Input: `sdd.py baseline <slug> --title "<title>" [--capability name=PREFIX]…`.
- Output: exit 0; `specs/changes/<id>/` with `new`'s seven standard files and `findings.md`; front matter `type: feature`, `size: standard`, the project level, `status: draft`, `baseline_from: none|<id>`, and for a catch-up `baseline_commit: <hash>|none`; specs/.sdd/active set. Lines: `created specs/changes/<id>/ (<8 files>) (initial baseline|catch-up baseline, size: standard, assurance: <level>)`; for a catch-up with history `catch-up baseline: covers what changed since <last> (commit <12>)`, `changed since <last>: <n> file(s)`, then `  <path>` sorted; without history `no git history for <last>: the agent compares the whole code with the living spec`; then the `note:` lines.
- Errors (exit 1, nothing written): `new`'s (not initialized, slug, capability, prefix); `baseline <id> is still open (<status>): approve or abandon it first`.
### hold lift
- Input: `sdd.py hold lift <baseline-id> --evidence "<words>"`.
- Output: exit 0, `hold on <id> lifted: new work may pass the plan gate`; that baseline's first open row gets `lifted`, today, the evidence on one line (`|` as `\|`); every other byte unchanged.
- Errors (exit 1, the record byte-for-byte unchanged, none created), in order: `hold lift needs --evidence: the operator's words and where they were given`; no record: `no open hold for <id>`; the record's problem; no open row for the id: `no open hold for <id>`; `cannot write specs/holds.md`.
### approve spec --tests
- Input: `approve spec --evidence "…" --tests hold|proceed` on an open baseline.
- Output: the living spec, lexicon, record (`hold`), proposal.md (`spec` row `<evidence> · tests: <decision>`, `spec_hash`, status `archived`), the folder in specs/archive/, the active change cleared; archive's lines, `tests: <n> of <m> scenarios have a test (<k> by link)`, `<id>: spec approved → archived (baseline; tests: <decision>)`. Per touched capability with `n < m`: `- <m-n> of <m> scenarios have no test naming them; the operator chose to <decision> (<id>)`.
- Errors, in order, nothing written: `the spec approval of a baseline is the operator's own: it cannot be marked ultra`; the size and status errors; `a baseline's spec approval needs the operator's test decision: --tests hold or --tests proceed`; `--tests takes hold or proceed, not '<v>'`; the standard spec-gate errors; `specs/archive/<id> already exists; nothing was changed`; the record's problem (`hold`); `cannot write <path>`. `--tests applies only to the spec approval of a baseline` on another gate or change.
### specs/holds.md
- `# Holds`, then `| Baseline | Status | Since | Evidence | Lifted | Lift evidence |`, a separator, one row per hold: Status `open` or `lifted`, dates `YYYY-MM-DD`, Lifted and Lift evidence empty while open, `|` written `\|`, line breaks as spaces. A new row is appended after the last row; the file is written whole.
- Problems (first one only): `specs/holds.md: the table needs the header | Baseline | Status | Since | Evidence | Lifted | Lift evidence |`; `specs/holds.md: row <n> has <c> cells, not 6`; `specs/holds.md: row <n> has an unknown status '<s>' (open, lifted)`; `cannot read specs/holds.md` (not a file, not UTF-8). No file: no hold.
### test-links.md
- In an open baseline's folder: a table `| Scenario | Test |`, a separator, one row per link: `REQ-<PREFIX>-<NNN>.<ID>` and `<path>::<name>` (the path before the first `::`, the name the rest; a name holding `::` is found when each part is in the file; `\|` read as `|`).
- Errors from `check`: `test-links.md: the table needs the header | Scenario | Test |`; `cannot read test-links.md`; per row, the first of `test-links.md row <n>: the row needs two cells, | Scenario | Test |`, `… the Test cell needs <path>::<name>` (no `::` or an empty name), `… <ref> is not a scenario of this baseline`, `… <ref> is linked twice` (the later row), `… <path> is not a test file of the project`, `… <name> is not in <path>`.
### findings.md
- Written by `baseline` as `# Findings` and one HTML comment. While the baseline is open, `check` needs a line of text outside comments and that heading: else `a baseline needs its findings report: write findings.md for the developers`; `cannot read findings.md` when it is not a readable UTF-8 file. Its content is the agent's (`method/phases/baseline.md`).
