<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **One file set, one template folder.** `CHANGE_FILES` (proposal.md, spec.md, clarifications.md, design.md, tasks.md, verification.md) replaces `STANDARD_FILES`; `new` writes them from `templates/change/` at both sizes. A mini change differs only in `design-mini.md` (label, then `## Design notes`) and the proposal label, which code inserts so `new` and `migrate` share it (REQ-CHG-001, 002). Rejected: a template folder per size (five identical files kept twice).
- **Files decide how a change is read, the front matter's size decides the gates.** `main_file` tries proposal.md before spec.md; `change_text` reads spec.md, else spec-delta.md, in second place; a mini change's `design_text` reads `## Design notes` from the whole change, so it works in both mini layouts. Locks, rounds, approvals, the size cap, Topics and Mutations already go through `change_text` and the main file, so they follow (REQ-CHG-003, 004, PRP-001, EVD-002). Rejected: a layout key in the front matter (a new locked field for what the files already show).
- **Both spec files is an error of that change only.** `analyze` reports it; `change_text` never raises, so checks that read every in-flight change keep working (REQ-CHG-004.N1).
- **Migrate plans everything before the first write.** It classifies each folder, reads and decodes every file it needs, renders the templates, runs every refusal (an unclosed comment or fence included), builds each change's new files in memory, then moves the changes in ID order, each written whole or put back. Mini: the old spec.md is split on raw text (line endings kept) at `## ` lines outside comments and fences, and each section is routed by its name under the rule of `sections()` (`line[3:].strip()`, so a CRLF `\r` is dropped); new files are created first, spec.md is replaced last through a temp file in the same folder and `os.replace`; standard: the missing files first, then `os.rename` of spec-delta.md to spec.md (REQ-CHG-005). Rejected: moving drafts as a side effect of other commands (silent writes; the spec makes it a command).
- **One layout in the docs** (project rule 1): the method, the templates and README describe the seven files for every change, with a "mini:" note where the content differs, and the earlier layouts as still read until `SDD migrate`. Release 1.8.0 (rule 9). This repo's drafts move after the release with the installed migrate (proposal Open questions, Q2; rule 7).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: migrate command
- interface: new file set
- interface: mini labels
- **Constants:** `CHANGE_FILES`, `EARLIER_SPEC = "spec-delta.md"`, `MINI_DESIGN_LABEL`, `MINI_PROPOSAL_LABEL`, `BOTH_SPECS_ERROR`; `MIGRATE_ROUTES`: Requirements, Known gaps → spec.md; Clarifications → clarifications.md; Design notes → design.md; Tasks, Mutations → tasks.md; Verification → verification.md; any other section → proposal.md.
- **`Project.main_file`:** order `("proposal.md", "spec.md")` (REQ-CHG-003, REQ-CHG-004).
- **`change_text`:** after proposal.md, spec.md if present else spec-delta.md, then `CHANGE_FILES[2:]`, a missing file read as empty (REQ-CHG-003.S1, S2, N1; REQ-CHG-004.S2).
- **`design_text`:** standard as today; mini: `sections(strip_comments(change_text(path))).get("Design notes", "")` (REQ-CHG-003.S5).
- **`analyze`:** `BOTH_SPECS_ERROR` when the change's folder holds spec.md and spec-delta.md (REQ-CHG-004.N1).
- **`cmd_new`:** writes `CHANGE_FILES` from `templates/change/` (`design-mini.md` as design.md for mini, the proposal label for mini) and the 7 names in its created line (REQ-CHG-001, REQ-CHG-002.S1-S3).
- **`add_proposal_label(lines) -> lines`:** inserts the label after the first `# ` line between the front matter and the first section, else after the closing `---`, with the line ending of the line it follows (REQ-CHG-002.S2, S5).
- **`split_sections(text) -> (preamble, [(name, text)], unclosed)`:** lines kept with their endings, each tested with its ending removed; one scan tracks two states: outside a comment a `FENCE` line opens or closes a fence, outside a fence `<!--` opens and `-->` closes a comment, several per line; a heading is a `## ` line with neither open, named `line[3:].strip()` as in `sections()`; `unclosed` is true when a comment or fence is still open at the end, i.e. a `<!--` with no `-->` after it or an odd count of fence lines (REQ-CHG-005.B3, B4, N7).
- **`plan_migration(project)`, `migrate_change(folder, plan)`, `cmd_migrate`** and the `migrate` subparser (REQ-CHG-005, REQ-CHG-002.S4, S5). The plan's front-matter test runs on raw lines: the first line is `---` and a later one is `---`, each with `\r\n` or `\n` removed, so CRLF front matter is found and a BOM before `---` reads as none (REQ-CHG-005.B4, N2).
- **`cmd_round`:** renders `change/clarifications.md` (REQ-CHG-003.S3).
- **Templates:** `templates/standard/` becomes `templates/change/`: spec-delta.md becomes spec.md; proposal.md takes `size: {{size}}` and a comment listing the files and the gates per size; clarifications.md and verification.md comments name the gate per size; new `design-mini.md` holds the mini Design notes comment and the four Test lines; `mini-spec.md` is deleted.
- **Method docs:** `format.md` (the file table for every change, mini notes on design.md and proposal.md, the main file is proposal.md, "Earlier layouts" and `SDD migrate`); `overview.md` (size table, specs/ tree); `phases/design.md`, `specify.md`, `tasks.md`, `quick.md` (spec.md and tasks.md at every size, mini Design notes in design.md); `roles/planner.md`; `interview.md` and `stakeholders.md` (main file); README (layout, size table, status); RELEASE_NOTES 1.8.0; SKILL.md `metadata.version` 1.8.0.

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`. New classes: `UniformNewTests` (REQ-CHG-001, 002.S1-S3), `UniformReadTests` (REQ-CHG-003, 004, REQ-PRP-001.S5, N15, REQ-EVD-002.B5), `MigrateTests` (REQ-CHG-005, REQ-CHG-002.S4, S5, N1, N2). The earlier layouts are written by hand in the 1.7.0 shapes, from a copy of the old mini template kept in the test file.
- The existing suite moves to the uniform files through the `Repo` helpers: `spec`, `set_section` and `fill` find the change file holding the section (`fill` writes the design part to design.md and the tasks to tasks.md); tests that read the front matter use `main_file`. REQ-ORC-013.S2's test asserts what its scenario states (spec.md and execution-log.md present), no longer the exact earlier set.
- Test doubles: REQ-CHG-005.N5 makes the folder read-only with `os.chmod` (restored in cleanup, skipped as root); B4 writes the CRLF file with `write_bytes`. Nothing else.
- Mutation check (rule 4): a `## Mutations` entry per new rule, run with the pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Failure modes
<!-- One line per way the design can fail, answered by scenarios or N/A:
- FM1 <what fails> → REQ-ABC-001.N1
- FM2 <what fails> → N/A: <why this design rules it out>
or, when nothing new can fail, a single line:
- None — <reason>
At production and above, analyze reports an empty section as an error. -->
- FM1 an sdd.py of 1.7.0 or earlier reads a change in the uniform files → N/A: accepted Known gap (amendment A1), the release is installed before migrate runs
- FM2 an unclosed comment or unbalanced fence in an earlier mini spec.md makes the split drop or misplace sections → REQ-CHG-005.N7
- FM3 migrate routes a CRLF heading under a different name than `sections()` reads → REQ-CHG-005.B4
- FM4 an earlier mini spec.md with CRLF front matter or a BOM before it is misread by migrate → REQ-CHG-005.B4, REQ-CHG-005.N2
- FM5 writing a new file or replacing spec.md fails part way through a change → REQ-CHG-005.N5
- FM6 a migrate run killed in the middle of a change → N/A: accepted Known gap, migrate doesn't repair a half-moved folder
- FM7 another sdd.py run edits the changes while migrate runs → N/A: accepted Known gap (amendment A1), migrate assumes it runs alone
- FM8 a git merge across the earlier and the uniform layouts → N/A: accepted Known gap (amendment A1), it happens outside sdd.py
- FM9 a change folder holding only proposal.md → REQ-CHG-003.N1
- FM10 a folder holding both spec.md and spec-delta.md → REQ-CHG-004.N1, REQ-CHG-005.N1
- FM11 earlier-layout changes in specs/archive/ are rewritten or misread → REQ-CHG-004.S4, REQ-CHG-004.B2, REQ-CHG-005.S3, REQ-CHG-004.B1
- FM12 the spec lock drifts after a change is moved → REQ-CHG-005.S4, REQ-CHG-005.S2, REQ-CHG-004.S5
- FM13 a file migrate would create already exists → REQ-CHG-005.N6
- FM14 extra files of a change folder are lost by migrate → REQ-CHG-005.S5
- FM15 a file migrate reads can't be decoded → N/A: accepted Known gap, the read stops with the system's error, and every read and decode happens in the plan before any write
- FM16 templates/change/ is missing → N/A: accepted Known gap for new, and migrate renders every template during the plan before any write
- FM17 a heading with trailing spaces is routed under another name than check reads → N/A: routing names a heading with `line[3:].strip()` exactly as `sections()` does, so both read the same name

## Contracts
### migrate command
- Input: `sdd.py migrate`, no options; every folder of specs/changes/ in name order. Earlier mini: spec.md, no proposal.md. Earlier standard: proposal.md and spec-delta.md, no spec.md. Others are left alone.
- Output, exit 0: per moved change `moved <id> to the uniform files`, then `moved <n> change(s); specs/archive/ unchanged`; with none, `nothing to move: every change in specs/changes/ has the uniform files`. Mini: proposal.md is the preamble and the unrouted sections with the label; each other file holds its routed sections in their order, design.md after its label; a file with no section, and a missing execution-log.md, is written as `new` writes it; spec.md is replaced last, written to a temp file in the folder then `os.replace`d. Standard: the missing files from the templates, then the rename. Other files, specs/archive/ and specs/.sdd/active are not touched.
- Errors, exit 1, before any write: `<id> has both spec.md and spec-delta.md: keep one, then run migrate again`; `<id>: spec.md has no front matter, so it can't be moved`; `<id>: <file> already exists, so it can't be moved`; `<id>: spec.md has an unclosed comment or code fence, so it can't be moved: close it, then run migrate again`; the not-initialized error. While writing: `cannot write specs/changes/<id>/<file>: <id> is left as it was`, after removing the files it created and the temp file (spec.md and spec-delta.md are untouched until the last step); no summary line.

### new file set
- Input: `new <slug> --title <t> --capability <name=PREFIX> [--size mini|standard] [--type …]`.
- Output: the 7 files; `created specs/changes/<id>/ (proposal.md, spec.md, clarifications.md, design.md, tasks.md, verification.md, execution-log.md) (size: <size>, assurance: <level>)`; `## Defect` in proposal.md for a defect.
- Errors: unchanged.

### mini labels
- Input: a mini change written by `new` or `migrate`.
- Output: design.md's first line `> Mini change: short design notes, with no failure modes or contracts.`; proposal.md's `> Mini change: one gate, where the plan approval covers the spec and the plan.` after the title. Never read: `change_text` drops a sibling's text before its first `## `, and `sections()` skips the proposal's preamble.
- Errors: none.
