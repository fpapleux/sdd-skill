<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **The interview is method text; sdd.py only checks what it left behind** (rule 1). A new `method/interview.md` holds the topic set, depths and interviewer instructions; sdd.py reads two tables, Topics and Terms, from the main change file (`proposal.md`, or `spec.md` for a mini) and counts headings across the whole change to catch a second section. Rejected: sdd.py asking the questions (an interactive CLI breaks rule 3, state in files).
- **One table reader for three tables.** `read_table(body, header)` returns the rows of the first table of a section, or `None` when its first table line is not the header; Topics, a change's Terms and the lexicon's Terms share it, and `term_problems` gives the same row errors for a change and the lexicon (with the `specs/lexicon.md: ` prefix). Rejected: a separate lexicon parser (two placeholder rules drifting apart).
- **Checks hook into `analyze()`, so every gate refuses with no new guard**: approve spec and approve plan (mini) already refuse on any error, archive on the verify check. The Topics rule runs only for a feature or hardening change while open; the Terms rule always, its lexicon warning only while open. Rejected: a check in each approve command.
- **The lock adds Topics and Terms only when they hold text, read from the main file** (the file `check_topics` reads, so a heading added to a sibling file can't replace the hashed one), and `spec_hash` of a change with neither is the 1.2.1 value (rule 5). Rejected: always adding both names (every in-flight lock would break).
- **Fenced code never counts**: `blank_fences(text)`, factored out of `design_view`, blanks fenced lines before headings are counted and the three tables are read. Lexicon rewrites keep the file's line endings (read and written with `newline=""`).
- **next reuses the report**: analyze records the uncovered core topics and the errors propose fixes; `spec_stage_steps` and `mini_draft_steps` put the propose step first and leave those errors out of "specify". The vision and domain notes are computed from the constitution text only, printed by status and added as warnings by check, never in `analyze()` (so status --json, which counts analyze's warnings, is unchanged).
- **Archive builds the new lexicon in memory with the capability specs**, then writes it after them, before the folder move; only the rows it adds or replaces change, every other line keeps its bytes. sdd.py creates no git tag (0019).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: Topics table
- interface: Terms table
- interface: specs/lexicon.md
- interface: spec lock
- interface: init
- interface: archive lexicon merge
- interface: constitution Vision and Domain
- interface: next propose step
- **Constants**: `CORE_TOPICS` (why, outcome, users, today, scope, priority, must-never, unknowns, stakeholders, in that order), `CONDITIONAL_TOPICS` (terms, data, systems, constraints, quality, ui, risk, impact), `TOPIC_HEADER`, `TERM_HEADER`, `TABLE_PLACEHOLDERS` (`""`, `-`, `…`, `tbd`, `todo`, `n/a`, case ignored), `LEXICON_SKELETON` (the 5 lines), `OPTIONAL_LOCKED = ("Topics", "Terms")`.
- **`blank_fences(text) -> str`** (from `design_view`, which then calls it), **`read_table(body, header) -> list | None`** (header cells compared trimmed, case ignored), **`heading_count(text, name) -> int`** (lines equal to `## <name>` once comments and fences are removed): REQ-PRP-001, REQ-LEX-002.
- **`check_topics(main_secs, whole, report, err, warn)`** (REQ-PRP-001): called by `analyze()` after `check_defect` when `type` is feature or hardening and the effective status (`blocked_from` for a blocked change) is draft or clarifying. Sets `Report.uncovered_topics` (core order) and `Report.topic_errors` (the missing-section, header, uncovered core-row errors).
- **`term_problems(rows, prefix) -> (terms, problems)`**, **`read_lexicon(project) -> (exists, terms, problems)`**, **`check_terms(project, main_secs, whole, open_, err, warn)`** (REQ-LEX-002): called by `analyze()` for every change and stage.
- **`spec_hash(text, main=None)`** appends `OPTIONAL_LOCKED` parts, from the main file's sections, only when non-empty (callers pass the main file's text); `LOCK_ERROR`'s message names the seven sections (REQ-PRP-002).
- **`cmd_init`**: new "already initialized" text; the lexicon check before any write; creates the lexicon (REQ-LEX-001).
- **`merge_lexicon(text, terms) -> (text, added, changed)`**, called by `cmd_archive` (REQ-LEX-003).
- **`constitution_section_error(text) -> str | None`** in the `constitution` branch of `cmd_approve`; **`constitution_notes(text) -> list`** printed by `cmd_status`, appended to the warnings by `cmd_check` after `defect_findings` and by `check_design_only` (REQ-APR-004).
- **`propose_step(report) -> str | None`**; `spec_needs_work` leaves out `report.topic_errors` (REQ-ORC-004, REQ-ORC-005).

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`, as the existing classes do: `TopicsCheckTests`, `TopicsLockTests`, `LexiconInitTests`, `TermsCheckTests`, `LexiconArchiveTests`, `ConstitutionVisionTests`, and the new REQ-ORC-005 scenarios in `NextTests`; "no file changed" compares snapshots.
- Existing fixtures: the change templates gain a Topics table with empty rows, so `Base.new` and `DesignedBase.spec_approved` write a covered table (`COVERED_TOPICS`, source "product owner") unless a test asks for none; fixtures that init then approve the constitution (`ConstitutionTests` and the lifecycle, dogfood and fingerprint tests) write Vision and Domain, or "declined", first; tests expecting no warning do the same or assert on the other lines.
- "Written by 1.2.1": a test helper copies the 1.2.1 five-section formula to write `spec_hash` (REQ-PRP-002.S3, B2), and writes a constitution with neither heading (REQ-APR-004.S3, S6). REQ-LEX-002.N7 writes non-UTF-8 bytes; REQ-LEX-001.N3 makes the lexicon a folder. No other test double: nothing outside the temporary repository is read.
- Mutation check (rule 4): one `## Mutations` entry per new rule, run with the pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Method changes (design work, project rule 1)
- `method/interview.md` (the subskill): the 9 core and 8 conditional topics, how deep each goes at proposal time (intent, not specification), the order (why, outcome, users, today, scope, then the rest), the operator's words, "product owner" as the source, N/A with a reason, and terms only from the domain's sources. `phases/propose.md` and `phases/quick.md` run it by size (standard every topic, mini the core briefly, bug its defect intake); `SKILL.md` lists it.
- `phases/init.md`: ask for the vision and the domain with its sources, or record "declined"; for a constitution with no Vision or Domain section the agent asks the operator and writes the section, then re-approval.
- Templates: `standard/proposal.md` and `mini-spec.md` gain the Topics table (header and the 9 core rows, empty), for every type (a defect change leaves it unfilled: REQ-PRP-001 exempts it; `cmd_new` is unchanged), and a Terms table (header only); their lock comment names Topics and Terms; `constitution.md` gains `## Vision` and `## Domain` with guidance comments. `format.md`: the three tables and the lexicon.
- `docs/glossary.md` becomes `specs/lexicon.md` in the canonical form, each term with its source; its change list moves to the README roadmap. README, `RELEASE_NOTES.md`, version 1.3.0 (rule 9).
- 0019: the README versioning text and release checklist say when MINOR and BUILD are raised, that each MINOR is tagged `v<MAJOR>.<MINOR>.0` after its merge, and that a push never reuses a pushed version; 0019 is closed as folded into this change.

## Failure modes
- FM1 a core topic missing, recorded twice, or the section or its header missing → REQ-PRP-001.N1, REQ-PRP-001.N6, REQ-PRP-001.N2, REQ-PRP-001.N11
- FM2 a placeholder answer or source, or a short N/A reason, passes; a 3-word reason is refused → REQ-PRP-001.N3, REQ-PRP-001.N12, REQ-PRP-001.N5, REQ-PRP-001.N4, REQ-PRP-001.B1
- FM3 topic names compared with their case → REQ-PRP-001.B2
- FM4 a second Topics section in a sibling file is lost, since `sections()` keeps the last → REQ-PRP-001.N13
- FM5 the rule reaches a defect or a locked change, or misses a hardening or blocked draft → REQ-PRP-001.S3, REQ-PRP-001.S4, REQ-PRP-001.N10, REQ-PRP-001.N14
- FM6 a gate passes with an uncovered topic, or an unknown topic blocks it → REQ-PRP-001.N8, REQ-PRP-001.N9, REQ-PRP-001.N7, REQ-PRP-001.B4
- FM7 an edit to Topics or Terms escapes the lock → REQ-PRP-002.S1, REQ-PRP-002.S2, REQ-PRP-002.N1
- FM8 a 1.2.1 lock breaks: an absent or comment-only section hashed, or spacing hashed → REQ-PRP-002.S3, REQ-PRP-002.B2, REQ-PRP-002.B1
- FM9 init overwrites a lexicon, or writes part way when the lexicon path is a folder → REQ-LEX-001.N1, REQ-LEX-001.B1, REQ-LEX-001.N3
- FM10 an older project gets no lexicon, or plain init creates one → REQ-LEX-001.S2, REQ-LEX-001.N2
- FM11 a term row with no term, meaning or source, a case-only duplicate, a wrong header or a second section passes → REQ-LEX-002.N4, REQ-LEX-002.N1, REQ-LEX-002.N2, REQ-LEX-002.N3, REQ-LEX-002.N8, REQ-LEX-002.N9, REQ-LEX-002.S3
- FM12 an invalid or unreadable lexicon passes or crashes, or blocks a change it should not → REQ-LEX-002.N5, REQ-LEX-002.N6, REQ-LEX-002.N10, REQ-LEX-002.N7, REQ-LEX-002.B1, REQ-LEX-002.B2
- FM13 a redefinition goes unwarned, or a spacing-only difference or a verified change warns → REQ-LEX-002.N11, REQ-LEX-002.N12, REQ-LEX-002.B3, REQ-LEX-002.S4
- FM14 archive misplaces, reorders or duplicates rows, or touches text outside the table → REQ-LEX-003.S1, REQ-LEX-003.S2, REQ-LEX-003.S5, REQ-LEX-003.B2, REQ-LEX-003.B4
- FM15 archive rewrites an unchanged lexicon, or creates one for a change with no terms → REQ-LEX-003.S3, REQ-LEX-003.B3, REQ-LEX-003.B1, REQ-LEX-003.B5
- FM16 archive fails with no lexicon, or moves the change with an invalid one → REQ-LEX-003.S4, REQ-LEX-003.N1
- FM17 an empty Vision, or a Domain without a usable Source line, approved; a valid form refused → REQ-APR-004.N1, REQ-APR-004.N2, REQ-APR-004.B1, REQ-APR-004.B2, REQ-APR-004.B3, REQ-APR-004.B4, REQ-APR-004.S2, REQ-APR-004.S4
- FM18 an older constitution, or one with one heading, refused → REQ-APR-004.S3, REQ-APR-004.S5
- FM19 a note missing, shown after "declined", or changing check's exit code → REQ-APR-004.S6, REQ-APR-004.S9, REQ-APR-004.S8, REQ-APR-004.S7, REQ-APR-004.S1
- FM20 status --json gains the notes → N/A: the notes are printed lines and never enter the status data
- FM21 next sends an uncovered topic to specify, or a duplicate row to propose → REQ-ORC-005.S5, REQ-ORC-005.N9, REQ-ORC-005.N11, REQ-ORC-005.B4, REQ-ORC-005.N12, REQ-ORC-005.N10
- FM22 next lists propose for a defect or a locked change, or before the constitution or blocked line → REQ-ORC-005.N13, REQ-ORC-005.N14, REQ-ORC-005.N15, REQ-ORC-005.N16
- FM23 the propose step loses its place in a mini plan, or covered fixtures change the old steps → REQ-ORC-005.S6, REQ-ORC-005.B3, REQ-ORC-004.S1, REQ-ORC-004.S9, REQ-ORC-004.B2, REQ-ORC-004.B3
- FM24 a cell holding an escaped pipe is split or rewritten unescaped → N/A: cells are read by `table_cells` and every written cell is escaped again
- FM25 a Topics or Terms heading added to a sibling file after approval replaces the hashed section → REQ-PRP-002.S1, REQ-PRP-002.S2
- FM26 a `## Topics` or `## Terms` line quoted in a fenced example counts as a second section → REQ-PRP-001.N13, REQ-LEX-002.N9
- FM27 existing fixtures that approve a fresh constitution are refused for an empty Vision → REQ-APR-004.N1, REQ-APR-004.S2
- FM28 a CRLF lexicon gets its line endings rewritten by the merge → REQ-LEX-003.B4
- FM29 a header written in another case or spacing is refused → REQ-PRP-001.S1, REQ-LEX-002.S1
- FM30 check with no active change in a UI project skips the vision and domain warnings → REQ-APR-004.S7
- FM31 a 1.2.1 change or constitution already using a Topics, Terms or Domain heading in its own format → N/A: accepted by the operator, none exists here, a report becomes a defect
- FM32 an answer like "N/A." or "..." passes as text → N/A: the placeholder list is the spec's, answer quality is the operator's
- FM33 an amendment weakens the Topics table after the spec gate → N/A: the check applies while open, and the operator reviews the amendment
- FM34 two in-flight changes define the same term → N/A: the later archive replaces the entry and prints changed
- FM35 a placeholder conditional topic routes next to specify, not propose → N/A: REQ-ORC-005 words it so, accepted by the orchestrator
- FM36 rows after a blank line are not read as table rows → N/A: a blank line ends a markdown table

## Contracts
### Topics table
- Input: the `## Topics` section of the main file, fences blanked; the first table line must have the cells Topic, Answer, Source (trimmed, case ignored). A row with fewer cells reads the missing ones as empty. Names match ignoring case; a core topic is covered by its first row.
- Errors, in this order: `the change has two '## Topics' sections`; `missing '## Topics' section: record the proposal interview` or `the Topics table needs the header | Topic | Answer | Source |` (no row is read, all 9 uncovered); then per row: `topic <name> is recorded twice`, `topic <name> has no answer` (placeholder), `topic <name>: N/A needs a reason of at least 3 words` (`N/A:` or `N/A —` with fewer than 3 words), `topic <name> has no source`; then per core topic in order with no row `topic <name> is not covered: answer it or write N/A: <reason>`. Warning: `unknown topic <name>`. Names as written in the row.
### Terms table
- Input: the `## Terms` section of the main file, fences blanked, header Term, Meaning, Source (trimmed, case ignored). Errors: `the change has two '## Terms' sections`; `the Terms table needs the header | Term | Meaning | Source |`; per row `a Terms row has no term`, `term <t> has no meaning`, `term <t> has no source`, `term <t> is listed twice` (as first written); when the change has a term, the lexicon's problems. Warning while open: `term <t> changes the lexicon's entry` when meaning or source differ once runs of spaces are collapsed.
### specs/lexicon.md
- Format: optional text, `## Terms`, the Terms header, its separator, rows `| term | meaning | source |`, optional later sections. Created as `LEXICON_SKELETON`: `# Lexicon`, blank, `## Terms`, header, separator.
- Errors (only when the change has a term): `specs/lexicon.md can't be read: <reason>` (`OSError`, `UnicodeDecodeError`); `specs/lexicon.md is not a valid lexicon: no Terms table` (no section, or not the header); `specs/lexicon.md: a Terms row has no term`, `specs/lexicon.md: term <t> has no meaning`, `… has no source`, `… is listed twice`.
### spec lock
- `spec_hash`: the five sections of the whole change as before, then `Topics` and `Terms` of the main file each only when it has a line of text once comments are removed. Error: `the spec changed since it was approved (Intent, Defect, Scope, Requirements, Known gaps, Topics or Terms): log it under ## Amendments and get the operator's approval (sdd amend)`.
### init
- Errors, in order, nothing written: `already initialized (specs/constitution.md exists); use --force to refresh the folders, AGENTS.md/CLAUDE.md and a missing specs/lexicon.md only`; `specs/lexicon.md is not a file`.
- Output: when missing, writes `LEXICON_SKELETON` and prints `created specs/lexicon.md` after the constitution line; an existing file is not touched or named.
### archive lexicon merge
- Input: the change's terms (verify check passed). A term in the lexicon (case ignored) with the same meaning: kept; another meaning or source: its row replaced in place by the change's row; absent: appended after the last line of the Terms table, in the change's order. No lexicon: `LEXICON_SKELETON` then the rows.
- Output: written after the capability specs, before the move, with the file's line endings kept (`newline=""`); prints `specs/lexicon.md: added <t>, <t>; changed <t>` (terms as the change writes them, an empty part left out). Nothing added or changed, or no terms: no write, no line.
### constitution Vision and Domain
- approve constitution, after the level check and before "nothing changed": `the constitution's Vision is empty` (a `## Vision` with no text once comments are removed); `the constitution's Domain names no source` (a `## Domain` that is not "declined" with no line matching `^\s*[-*]\s+source:[ \t]*\S`, case ignored). "declined": the text, comments removed, is `declined` with an optional final period, case ignored.
- Notes (status prints them after the assurance lines; check, with or without an active change, adds them as warnings): `the constitution has no vision: ask the operator for the vision, or record 'declined'` while the heading is missing or the section has no text; the Domain note likewise.
### next propose step
- While `check_topics` ran and `uncovered_topics` is not empty: first step `propose: finish the interview (missing: <topics>)`, core names in core order, joined by ", "; printed as `1. sdd propose: …`. `topic_errors` never adds `specify`; the other Topics errors do.
