<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec.md; anything new goes back as a question. -->

## Approach
- **One new reader, `interview_context()`, feeds the existing command** (REQ-STK-001, REQ-STK-002). `cmd_stakeholders_interview` keeps its round checks, then calls it to read the capabilities line, the constitution and each named living spec, each failure raising at once; only then run the four content checks of 0033, with the private-detail scan now also over the Vision and the titles. `interview_text()` appends the new parts after the Terms. Rejected: reading the context after the content checks (REQ-STK-001.N15 puts a read error first and alone).
- **The Vision is found as the constitution's checks find it, and taken with its code blocks** (REQ-STK-001.B5 to B8, REQ-STK-002.N11): the span is located in `blank_fences(strip_comments(text))`, the text `constitution_parts()` splits (front matter skipped; the last `## Vision` line to the next `## ` line, both outside fences), so a `## ` line in a code block neither starts nor ends it; the carried text is the same lines of `strip_comments(text)`, trimmed, fences kept, left out when empty or `is_declined()`. A fenced block reaches the scan and refuses the file. Rejected: `constitution_parts()["Vision"]`, which blanks fences and would carry nothing of a fenced Vision; `sections(strip_comments(text))`, which a fenced `## Vision` or `## ` line misleads.
- **Requirement titles are read as `Project.registry()` reads a living spec's requirements** (REQ-STK-001.S5 to S7, B9 to B11): each line of `strip_comments(text)` matching `REQ_HEAD`, in file order, title `group(5).strip()`, ID dropped. The path is `specs/capabilities/<name>/spec.md` by the front-matter name, not by prefix. Rejected: `registry()` itself (it reads every living spec, so an unrelated unreadable one would refuse the file, and it keys by prefix).
- **The instructions are rewritten as shipped text** (REQ-STK-008 to REQ-STK-010; rule 1: design work, checked by review and the next pilot), each phrase the spec quotes placed where its scenario looks for it. The return layout block is unchanged (REQ-STK-010.B1).
- **The reconciliation restatement is method text only** in `method/stakeholders.md` (Scope; Known gap 6): no column, no check.
- **Release 1.8.0** (rule 9: a small functional change raises MINOR).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: interview_context
- interface: stakeholders interview
- interface: stakeholders/interview.md
- interface: private-details scan
- interface: templates/stakeholder-interview.md
- **`interview_context(project, fm) -> dict`** (REQ-STK-001, new): in order, (1) `parse_capabilities(fm.get("capabilities", ""))` for its errors (REQ-STK-001.N12), then the names in front-matter order, each taken once (`dict.fromkeys` over the `name` part of each item), since `parse_capabilities` keys by prefix and would lose order on a repeated prefix; (2) `project.constitution.read_text()`, the Vision taken as in Approach (`vision_text(text)`, a private helper, same line numbers in both texts since `blank_fences` keeps them); (3) for each name whose `spec.md` exists, its `read_text()`. `OSError` or `UnicodeDecodeError` on (2) or (3) → `SddError("interview file not written: cannot read <path relative to the root>")` (REQ-STK-001.N13, N14). Returns `{"Vision": str or "", "Current": [(name, [titles])]}`; a name with no file or no title adds nothing (B9, B10, B11).
- **`cmd_stakeholders_interview`** (REQ-STK-001): after `round_closed`, `parts.update(interview_context(project, fm))`, before `interview_parts`' content checks (N15). The rest unchanged: nothing created before every check passes; an earlier file is never touched by a refusal (N13, REQ-STK-002.N12).
- **`private_findings(parts)`** (REQ-STK-002): blocks extended with `("Vision", parts["Vision"])`, then `(f"Current behavior ({name})", "\n".join(titles))` per capability; the `text_findings` rules unchanged.
- **`interview_text(change_id, parts)`** (REQ-STK-001): after Topics and Terms, `\n## Vision\n<vision>\n` when the Vision is not empty, then `\n## Current behavior (<name>)\n` + one `- <title>\n` per title. Appended after `render()`, so no `{{…}}` in the context is replaced.
- **`templates/stakeholder-interview.md`** (REQ-STK-008 to REQ-STK-010): see "Method changes".
- Unchanged: `round_refusal`, `round_closed`, `interview_parts`, `topic_lines`, `text_findings`, `read_return`, `stakeholders return` and `close`, `check_stakeholders` (REQ-STK-010.B1: an open point is a point line).

## Method changes (design work, project rule 1)
- **The instructions** (old six example sentences and "Don't ask for rules" removed; label examples `finance`, `support`, `store-ops` and the privacy rewordings kept: REQ-STK-009.S4, S7):
  - *Before `### Your role`* (REQ-STK-008.S1): run this on the most capable model the chat offers, with extended thinking or the highest reasoning effort on; never a small or fast model. No model version.
  - *Your role* (REQ-STK-009.S1, S8, B1): the Vision and Current behavior parts come from the project's specs and say what the app already does; the current behavior is a partial list (titles of the capabilities the change names). With neither part, every example comes from the Intent and the Scope.
  - *Interview, open with behaviors* (REQ-STK-009.S2, S5): what they want the app to do, what it must never do, a recent situation from their work; then situations made up from the context in the file for them to react to, their answer kept in their own words. Every use-case example and situation comes from the file, never a random use case (S4). Only after this does the text name the checklist.
  - *The checklist* (REQ-STK-009.S3): the eight areas (what matters most, what is missing, what they would change, what must never happen, what success looks like, constraints, their answer to each open question, anything else); map each answer to the areas it covers; ask a remaining area only near the end, around a concrete case.
  - *Check against current behavior* (REQ-STK-009.S6, S8): "This is already covered by <behavior>: do you want it changed to <alternative>?"; a point matching nothing listed is recorded as given; never say the app lacks a behavior.
  - *Follow-ups* (REQ-STK-010.S1 to S4): after each answer, offer a follow-up on a topic or area it opens that is not covered; the stakeholder chooses whether and how deep; one or two follow-ups per answer unless they want more; any other topic stays on the checklist and is raised later in the interview; a topic left aside or not taken up becomes a point `Left open: <topic>`; never drop a topic. The kept rules ("a question they skip gives no point", "keep their words", "never make a point up", the single `No change needed` point) get one stated exception: a topic the stakeholder set aside after an offered follow-up, or a checklist area they chose to leave open, becomes one `Left open: <topic>` point they confirm at the read-back; an area they say does not concern them gives no point; an answer that can be read two ways is cleared with them before it is recorded.
  - *Depth* (REQ-STK-009.S7): behaviors ("when X happens, the app should Y") are welcome as examples of intent; fields, screens and exact values stay out.
  - *Points* (REQ-STK-010.S5): every checklist area covered, skipped or left open, then read the list back. "read the list back" appears nowhere earlier, "checklist" nowhere before the behavior questions. No line of the instructions starts with `## Vision` or `## Current behavior`.
- **`method/stakeholders.md`**: §1 lists the Vision and Current behavior parts, the refusals `cannot read <path>` and the capability-name error, and that a private detail in the Vision is reworded through a constitution change (operator approval) and one in a requirement title needs a change (Known gap 4). §3 Reconciliation: the agent may restate a point as a behavior ("when X, the app should Y") beside the stakeholder's words to affirm it with the product owner, never to choose between readings of an ambiguous point; that point goes to the product owner as written; a `Left open:` point is reconciled like any other, typically `merged` into the `unknowns` topic or `decided: not taken — <reason>`. No script.
- **Pointers and release:** `format.md` "The `stakeholders/` folder" (the new parts); `overview.md` command row unchanged; `method/interview.md` unchanged (Scope: Out); README (status, roadmap row 0044 done (1.8.0), test count); `RELEASE_NOTES.md` 1.8.0 (Behavior: REQ-STK-001, 002, 008 to 010; method entries); `SKILL.md` `metadata.version` 1.8.0.

## Test strategy
- Integration through `sdd.main()` with `Repo`, `snapshot()` and `StakeholderBase.s1()`. New helpers on `StakeholderBase`: `vision(body)` (the `constitution_sections` helper; None removes the heading), `living(name, prefix, titles, extra="")` writes `specs/capabilities/<name>/spec.md` with `capability:`/`prefix:` front matter and one `### REQ-<prefix>-<nnn> <title>` block per title, `names(value)` sets the change's `capabilities:` line, `instructions()` returns the lower-cased text from `## Interview instructions` to `## Intent`.
- Classes: `StakeholderContextTests` (REQ-STK-001.S5 to S7, N12 to N15, B5 to B11); `StakeholderPrivateTests` gains REQ-STK-002.N9 to N12, B5, B6; `StakeholderInstructionTests` (REQ-STK-008.S1, REQ-STK-009.S1 to S8, B1, REQ-STK-010.S1 to S5, B1, phrases found case-ignored, order checks by `str.find`; REQ-STK-009.S3 finds each area's phrase inside the checklist block, from "checklist" to the next `### ` heading, not anywhere in the file). Every "no `## Vision` / `## Current behavior (…)` heading" assertion (REQ-STK-001.B5, B6, B8 to B11, REQ-STK-009.B1) compares whole lines of interview.md, so instruction prose naming those parts never matches. Existing REQ-STK-001/002 tests stay: their constitution's Vision is the template comment and `duration` has no living spec, so the file gains no part.
- Test doubles: unreadable constitution or living spec with `os.chmod(path, 0)`, restored in cleanup, skipped as root (REQ-STK-001.N13 to N15). Nothing outside temporary folders is read.
- Mutation check (rule 4), with the pinned `SDD mutate` (rule 7): the declined test, the empty-Vision test, the read order before the content checks, each `cannot read` handler (the `OSError` path; the decode path has no scenario and is not mutated), the fence-blanked Vision span, the no-title skip, the ID drop, the Vision and Current behavior scan blocks, the name order.
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Failure modes
- FM1 a malformed capabilities line writes the file, or is reported after the content checks → REQ-STK-001.N12
- FM2 an unreadable constitution gives a traceback or a file without its Vision → REQ-STK-001.N14
- FM3 an unreadable living spec is skipped silently, raises a traceback or replaces an earlier file → REQ-STK-001.N13
- FM4 a read error is printed with, or after, the Intent, Scope, topic or private-detail lines → REQ-STK-001.N15
- FM5 a missing, empty, comment-only or declined Vision still gives a Vision heading or its comment → REQ-STK-001.B5, REQ-STK-001.B6, REQ-STK-001.B8, REQ-STK-009.B1
- FM6 a comment inside a Vision with text is carried → REQ-STK-001.B7
- FM7 titles carry their IDs, come out of order, or capabilities out of front-matter order → REQ-STK-001.S5, REQ-STK-001.S6
- FM8 a capability with no living spec, no requirement or only a commented one gives a heading, an error or a created folder; an empty capabilities line errors → REQ-STK-001.B9, REQ-STK-001.B10, REQ-STK-001.B11, REQ-STK-009.B1
- FM9 a second run keeps old titles → REQ-STK-001.S7
- FM10 the run edits the constitution or a living spec → REQ-STK-001.S5, REQ-STK-002.N9, REQ-STK-002.N10
- FM11 a path, address or fenced block in the Vision or a title is carried → REQ-STK-002.N9, REQ-STK-002.N10, REQ-STK-002.N11
- FM12 a refused run after a Vision edit replaces the earlier file → REQ-STK-002.N12
- FM13 finding lines out of section order, or harmless words in the new parts refused → REQ-STK-002.B6, REQ-STK-002.B5
- FM14 a "## " line inside a fenced block of the Vision cuts the Vision short, while the fence opener stays in it and refuses the file → REQ-STK-002.N11
- FM15 a capability named twice, or a prefix repeated, gives a repeated or a lost part → N/A: names are taken once each, in front-matter order, from the items themselves, not from the prefix-keyed dict
- FM16 `{{id}}` or `{{title}}` written in the Vision or a title is replaced → N/A: the context is appended after `render()`, which only fills the template
- FM17 the model recommendation is missing or after the first step → REQ-STK-008.S1
- FM18 an old random example stays, or a label or privacy example goes → REQ-STK-009.S4
- FM19 the instructions lose the context, behavior-first order, checklist, reaction, coverage check or depth rule → REQ-STK-009.S1, REQ-STK-009.S2, REQ-STK-009.S3, REQ-STK-009.S5, REQ-STK-009.S6, REQ-STK-009.S7, REQ-STK-009.S8
- FM20 the follow-up, limit, open-point, ambiguity or coverage rule is missing or comes after the read-back → REQ-STK-010.S1, REQ-STK-010.S2, REQ-STK-010.S3, REQ-STK-010.S4, REQ-STK-010.S5
- FM21 a return holding a left-open point is refused or stored changed → REQ-STK-010.B1
- FM22 a write failure leaves a partial file or a traceback → REQ-STK-001.N6
- FM23 a stakeholder's chat ignores the instructions or runs on a small model → N/A: Known gaps 1 and 2; sdd.py cannot see the chat
- FM24 a restatement in the reconciliation picks one reading of an ambiguous point → N/A: method text only (Known gap 6); sdd.py stores and checks nothing of it
- FM25 a "Left open" point clashes with the kept rules (a skipped question gives no point, keep their words, never make a point up), so a chat drops it or invents one, answered with the stated exception in the instructions and the reconciliation note in method/stakeholders.md (Method changes) → REQ-STK-010.S3, REQ-STK-010.B1
- FM26 the eight areas are found anywhere in the file, not in the checklist, so a lost checklist passes (its test is scoped to the checklist block, Test strategy) → REQ-STK-009.S3
- FM27 a "no heading" test matches instruction prose naming the Vision or Current behavior part (whole lines compared, and the template never starts a line with those headings: Test strategy, Method changes) → REQ-STK-001.B5, REQ-STK-001.B6, REQ-STK-001.B8, REQ-STK-001.B9, REQ-STK-001.B10, REQ-STK-001.B11, REQ-STK-009.B1
- FM28 interview.md is read back as a return, its context mistaken for points → N/A: nothing in sdd.py parses interview.md's text; `stakeholders return` reads only the given file
- FM29 a fenced `## Vision` example or a fenced `## ` line picks or cuts the wrong Vision → N/A: the span is located with fences blanked, as the constitution checks locate it; a second `## Vision` heading outside fences is accepted, not a valid constitution, and the last one is taken as `sections()` takes it
- FM30 a Vision edited since the constitution's approval is carried → N/A: accepted, the product owner reads the whole file before sending (method/stakeholders.md §1 step 3), and constitution drift already blocks the gates
- FM31 a private detail in the Vision can only be reworded through a constitution re-approval → N/A: accepted, method/stakeholders.md §1 says to reword it through a constitution change the operator approves
- FM32 a path inside a link or after a symbol in the Vision or a title is not found → N/A: accepted, the existing known limit of REQ-STK-002's scan, the same narrow rule as for the Intent and Scope (method/stakeholders.md §1 step 3)
- FM33 the constitution or a living spec read in the locale's default encoding → N/A: accepted, sdd.py reads every file this way today; out of scope
- FM34 the decode-error half of "cannot read" has no test → N/A: accepted, no scenario names it; it is left out of the mutation list
- FM35 an empty requirement title gives a bare "- " line → N/A: accepted, archive never writes a heading without a title

## Contracts
### interview_context
- Input: the project and the change's front matter.
- Output: `{"Vision": <text, comments removed, trimmed; "" when missing, empty or declined>, "Current": [(<name>, [<title>, …]), …]}`, names in front-matter order, each once, only those whose living spec exists and holds a requirement heading outside comments; titles in file order, without IDs.
- Errors: the `parse_capabilities` errors (`capability name '<x>' must use lowercase letters, digits and hyphens`, the prefix and `name=PREFIX` errors); `interview file not written: cannot read specs/constitution.md`; `interview file not written: cannot read specs/capabilities/<name>/spec.md`.
### stakeholders interview
- Input: `sdd.py stakeholders interview`, the active change.
- Output: as in 1.7, exit 0 and `<id>: wrote specs/changes/<id>/stakeholders/interview.md: send it to each stakeholder`; the constitution and living specs unchanged.
- Errors (exit 1, nothing written, an earlier file unchanged), in order: status, intent row, type, round closed (each alone); then the `interview_context` errors (each alone); then the topic and finding lines of every failing content check and `interview file not written: ` + the first of `the Intent section is empty`, `the Scope section is empty`, `the interview is not covered`, `remove the private details first`; `cannot write …/interview.md`.
### stakeholders/interview.md
- `# Stakeholder interview — <id>: <title>`, `## Interview instructions`, `## Intent`, `## Scope`, `## Topics`, `## Terms` (only with a term), then `## Vision` (only when not empty or declined), then one `## Current behavior (<name>)` per capability with titles, each line `- <title>`. Earlier files and the return layout are unchanged.
### private-details scan
- Input: the title, Intent, Scope, Topics and Terms cells, the Vision, each capability's titles.
- Output: `private detail in <Section>: <text>` or `… fenced code block "<first line>"`, Section in the order Title, Intent, Scope, Topics, Terms, Vision, `Current behavior (<name>)` in front-matter order.
### templates/stakeholder-interview.md
- Rendered with `{{id}}` and `{{title}}`; holds, case ignored, every phrase REQ-STK-008 to REQ-STK-010 quote, in the order their scenarios state; none of the six old example sentences nor "Don't ask for rules"; ends with the unchanged return layout and `Change: {{id}}`.
