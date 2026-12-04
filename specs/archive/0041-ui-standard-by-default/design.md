<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **The opt-out is one more constitution section, read like Vision and Domain.** The template gains `## UI` after `## Domain`, holding only a comment; `constitution_section_error` checks it last, through the same `constitution_parts` and `is_declined` (comments and fences removed, spacing collapsed, case ignored, a final period allowed), so empty and "declined" pass and any other text is refused before anything is written (REQ-UIK-007). Rejected: a `ui:` front-matter key (the constitution approval and its fingerprint already make a section the operator's own, and Vision/Domain set the pattern).
- **A missing heading is the default, never a note.** `parts.get("UI")` is `None` for a 1.5.0 constitution, so the check is skipped, and `CONSTITUTION_NOTES` gains no UI entry: a project with no screens is never nagged (REQ-UIK-007.S4, REQ-UIK-008.S3, S4).
- **Status prints one text line for "declined", nothing else reads it.** `cmd_status` prints `UI_DECLINED_LINE` after the design and "to review" lines, in text mode only; `data`, `cmd_check`, `check_design_only`, `analyze()`, the gates and `ui setup` are untouched (REQ-UIK-008). Rejected: a `ui_declined` JSON key or a check warning (the spec keeps both unchanged).
- **No new lock or gate code.** The UI section is part of the constitution body, so `constitution_fingerprint` already covers it, and an edited section in an approved constitution makes every gate refuse with "the constitution changed since approval" (REQ-UIK-007.N3).
- **The default itself is method text** (project rule 1, Known gaps): `method/ui.md`, `propose.md` step 5, `init.md`, SKILL.md, `interview.md`'s `ui` topic, `format.md` and `ultra.md` say that a change adding or changing a screen sets up the UI standard first unless the UI section reads "declined", that only the operator declines, and that a project with no screens is never asked. Release 1.6.0 (rule 9).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: constitution UI section
- interface: approve constitution UI check
- interface: status declined line
- **Constants:** `UI_SECTION_ERROR = "the constitution's UI section must be empty or 'declined'"`, `UI_DECLINED_LINE = "ui: declined in the constitution (screens are not built from the UI standard)"`.
- **`templates/constitution.md`:** a `## UI` section between `## Domain` and `## Assurance level`, holding one comment: leave it empty (the default: every screen is built from the UI standard, `method/ui.md`); write "declined" only when the operator opts out. `cmd_init` writes it unchanged (REQ-UIK-007.S1).
- **`constitution_section_error(text)`:** after the Domain test, `ui = parts.get("UI")`; `ui is not None and ui.strip() and not is_declined(ui)` → `UI_SECTION_ERROR`. Its caller, `cmd_approve constitution`, already raises it before any write (REQ-UIK-007.S2, S3, N1, N2, B1, B2, S4).
- **`ui_declined(text) -> bool`:** `is_declined(constitution_parts(text).get("UI", ""))`; an empty or missing section is `False` (`is_declined("")` is false).
- **`cmd_status`:** in the text branch, after the "to review" line and before the active change, `if ui_declined(state["text"]): print(UI_DECLINED_LINE)` (REQ-UIK-008.S1, S3, S4, N1, B1). No other function changes (REQ-UIK-008.S2, S5, B2-B5).

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`. A new class `ConstitutionUiTests(DesignBase)` reuses `constitution_sections` and the `approved`/`refused` pattern of `ConstitutionVisionTests`; "the S2 constitution" is `Vision="A helper", Domain="- Source: the SDD method docs"` with the template's UI comment, and each variant replaces the UI body. REQ-UIK-007.S4 writes a constitution without the UI heading (`UI=None`), approves it, edits a rule and re-approves; N3 approves, edits the UI body to "declined" and runs `approve plan` on `mini_ready()`.
- REQ-UIK-008 tests in the same class: "a UI set up in web with an approved design" uses the `DesignBase` setup and design-approval helpers; "no line mentions the UI choice" asserts that neither `UI_DECLINED_LINE`, "declined in the constitution" nor `UI_SECTION_ERROR` is in the output and that the warnings equal those of the same repository with an empty UI section; N1 compares `status --json` for "declined" and for an empty section, key for key and note for note.
- No test doubles: only files in a temporary repository. Existing tests: none lists the constitution's headings exactly; the REQ-APR-004 tests start from the init template, whose empty UI section passes, and `no_design` matches no "ui:" line.
- Mutation check (rule 4): one `## Mutations` entry per new rule (the UI check's presence test, its empty test, its declined test, the status condition), run with the pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Method changes (design work, project rule 1)
- **`method/ui.md`, "Set up":** the UI standard is the default for every screen. When a change adds or changes a screen and `SDD status` shows no `design:` line, set up the standard first (`SDD ui setup <folder>`, the install command, theme, gallery, `SDD approve design`) unless status shows `ui: declined in the constitution …`. Don't ask whether the project should have a UI. Only the operator declines: if they say the project's screens should not use the standard, write `declined` under `## UI` (add the heading after `## Domain` if missing) and ask for the constitution approval; never write it, or skip set-up, on your own judgment. A project with no screens (a CLI, a library) is never asked. With "declined", screens follow the project's own conventions.
- **`method/phases/propose.md` step 5:** replaces "ask whether the project should have a UI" with the rule above: a change that adds or changes a screen sets up the standard first, unless the UI section reads "declined"; the agent never declines on its own; no question for a change with no screen. A project that already has its own hand-made UI and no `design:` line: tell the operator the standard is the default and ask which to keep, setting up the standard or recording "declined" (change 0018 covers upgrading such a UI). The theme and components paragraph stays.
- **`method/phases/init.md`:** step 8 no longer asks whether the project has a UI: the `## UI` section stays empty (the default), and the standard is set up at init only when the operator has already said the project has screens, otherwise at the first change that adds one. Step 1 notes that a constitution without `## UI` (before 1.6.0) is the default too; the heading is added only to record an opt-out. Step 6's refusal list names the UI section.
- **`SKILL.md`, the UI paragraph:** every screen is built from the UI standard; a change that adds or changes a screen sets it up first unless the constitution's `## UI` reads "declined", which only the operator decides; a project with no screens is never asked.
- **`method/interview.md`, the `ui` topic:** "Enough" adds: the UI step of `propose` then sets up the standard before any screen is built, unless the constitution declines it; never ask whether the project wants a UI standard.
- **`method/format.md`:** "Constitution: Vision and Domain" becomes "Vision, Domain and UI": the `## UI` section, empty or `declined`, its refusal, and the status line. **`method/ultra.md`, Pauses:** a run that sets up the standard pauses at its design approval (already listed); an opt-out is a constitution change, so it pauses too.
- **Reading the opt-out:** the method (`ui.md` "Set up" and `propose` step 5) tells the agent to read the opt-out from the constitution's `## UI` section or the text output of `SDD status`, never from `status --json`.
- **Release:** `SKILL.md` `metadata.version` 1.6.0; README status 1.6.0, the roadmap row 0041 done (1.6.0), the counts; `RELEASE_NOTES.md` 1.6.0 with the two Behavior entries (REQ-UIK-007, REQ-UIK-008) and the method entries. This repository's constitution has no screens and keeps no UI heading.

## Failure modes
- FM1 init omits the UI heading, places it elsewhere, or puts text in it → REQ-UIK-007.S1
- FM2 the template comment or a blank line counts as text and is refused → REQ-UIK-007.S2, REQ-UIK-007.B2
- FM3 "declined" refused in another case or with a final period → REQ-UIK-007.S3, REQ-UIK-007.B1
- FM4 other text accepted, or a reason after "declined" accepted → REQ-UIK-007.N1, REQ-UIK-007.N2
- FM5 the refusal writes a row or the front matter → REQ-UIK-007.N1, REQ-UIK-007.N2
- FM6 a constitution without the UI heading refused or nagged → REQ-UIK-007.S4, REQ-UIK-008.S3
- FM7 an edited UI section not seen as a constitution change → REQ-UIK-007.N3
- FM8 status misses the declined line or prints another text → REQ-UIK-008.S1
- FM9 status prints a UI line or note for an empty or missing section → REQ-UIK-008.S3, REQ-UIK-008.S4
- FM10 status --json gains a key or a note → REQ-UIK-008.N1
- FM11 check mentions the UI choice, with or without an active change → REQ-UIK-008.S2, REQ-UIK-008.S5, REQ-UIK-008.B5
- FM12 the declined line replaces or hides the design line → REQ-UIK-008.B1
- FM13 a gate or ui setup refuses because of the UI section → REQ-UIK-008.B2, REQ-UIK-008.B3, REQ-UIK-008.B4
- FM14 the agent builds a screen without the standard or declines on its own → N/A: method text under project rule 1, a recorded known gap
- FM15 the UI error shows before an empty Vision's error (the order REQ-UIK-007 states) → N/A: accepted edge case, no scenario tests the order; the code checks the UI section last, after constitution_section_error's Vision and Domain checks; listed as a finding
- FM16 two `## UI` headings: sections() keeps only the last → N/A: accepted edge case, the same as Vision and Domain today; listed as a finding
- FM17 a near-miss heading ("## UI standard") drops a "declined" → N/A: accepted edge case; the default then applies, which errs toward the operator's rule, not against it; listed as a finding
- FM18 "declined" inside fenced code is blanked and the opt-out is dropped → N/A: accepted edge case, implied by REQ-UIK-007's statement; the default applies; listed as a finding
- FM19 a project with no screens writes "N/A: this is a CLI" under `## UI` and is refused (deliberate; the error names the two accepted forms) → REQ-UIK-007.N1
- FM20 an agent reading `status --json` misses the opt-out (deliberate) → REQ-UIK-008.N1

## Contracts
### constitution UI section
- Input: `init --assurance <level>` writes `specs/constitution.md` from `templates/constitution.md`.
- Output: a line `## UI` after `## Domain` and before `## Assurance level`, whose body holds only a comment; `approved: no`.
- Errors: none new.

### approve constitution UI check
- Input: `approve constitution --evidence <text>`; the UI body as `constitution_parts` gives it.
- Output: no heading, an empty body or a body `is_declined` accepts → the approval runs as before (row with a fingerprint, or "constitution (re-approval)").
- Errors: other text → exit 1, `error: the constitution's UI section must be empty or 'declined'`, no row, the file unchanged; raised after the Vision and Domain errors.

### status declined line
- Input: `status`, with the constitution's UI body.
- Output: a body `is_declined` accepts → the line `ui: declined in the constitution (screens are not built from the UI standard)` after the design lines, exit 0, no file changed; otherwise no `ui:` line.
- Errors: none; `status --json` and `check` output unchanged.
