<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the spec gate (standard changes at internal
and above; any size at production and above). -->

## Clarifications

### Round 1 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-PRP-001 | issues | F1, F2, F3, F4, F5, F6 |
| REQ-PRP-002 | issues | F7, F8, F9 |
| REQ-LEX-001 | issues | F10, F11, F12 |
| REQ-LEX-002 | issues | F13, F14, F15, F16 |
| REQ-LEX-003 | issues | F17, F18, F19, F20, F21, F22 |
| REQ-APR-004 | issues | F23, F24, F25, F26 |

- F1 [coverage] REQ-PRP-001: no scenario for a `## Topics` section that has no table, or a table with another header (e.g. `| Topic | Answer |`, no Source column). Suggested fix: add a validation scenario, error "the Topics table needs the header | Topic | Answer | Source |" · no file changed. → fixed: N11 added, header error in the statement
- F2 [coverage] REQ-PRP-001: the placeholder rule covers every row, conditional topics included, but no scenario shows it. Suggested fix: add a scenario where the "risk" row answers "TBD": exit 1 · error "topic risk has no answer" · no file changed. → fixed: N12 added (risk row "TBD")
- F3 [ambiguity] REQ-PRP-001: "while draft or clarifying" does not say what happens to a blocked change; everywhere else sdd.py uses the status it was blocked from. Suggested fix: say the rule uses that status, and add a state scenario (a feature change blocked from draft with no Topics section: check reports the missing-Topics error). → fixed: the rule applies while open, blocked from draft or clarifying included; N14 added
- F4 [weak-negative] REQ-PRP-001.N10: the Then checks the error but not "no file changed". Suggested fix: add it. → fixed: N10 asserts no file changed
- F5 [ambiguity] REQ-PRP-001: check reads a standard change as one document (proposal.md plus its sibling files), so a `## Topics` in spec-delta.md also counts, and with two `## Topics` headings only the last one is read. Suggested fix: say the section is read from proposal.md (standard) or spec.md (mini), and that a second `## Topics` heading in the change is an error "the change has two '## Topics' sections"; add a scenario. → fixed: Topics read from proposal.md or spec.md; a second section is an error; N13 added
- F6 [ambiguity] REQ-PRP-001: the Terms comment says "Core topics (Q1)", a question that is not in this change. Suggested fix: drop "(Q1)" or point to the proposal's Open questions. → fixed: Terms comment points to the proposal's Open questions
- F7 [ambiguity] REQ-PRP-002: "a change locked by an earlier version" cannot be observed: sdd.py does not record which version wrote spec_hash. Suggested fix: restate it as "a missing Topics or Terms section adds nothing to the fingerprint, so a change with neither section keeps the fingerprint it had before this version"; S3 then reads "a change whose spec_hash was written by 1.2.1, with no Topics or Terms section". → fixed: statement restated: a missing section adds nothing to the fingerprint; S3 says spec_hash written by 1.2.1
- F8 [coverage] REQ-PRP-002: a change locked before this version that already had a `## Topics` or `## Terms` section (written by hand) will report a lock error after the upgrade; this is not stated. Suggested fix: add a Known gap line saying such a change reports the lock error until `sdd amend` relocks it. → fixed: Known gap added (hand-written sections locked before this version need sdd amend)
- F9 [weak-negative] REQ-PRP-002.S1, S2, N1: "status unchanged" but not that the change files and spec_hash are unchanged. Suggested fix: add "no file changed". → fixed: S1, S2 and N1 assert no file changed
- F10 [ambiguity] REQ-LEX-001: today's "already initialized" error says --force refreshes "the folders and AGENTS.md/CLAUDE.md only", which becomes wrong once --force also creates a missing lexicon. Suggested fix: give the new error text in the statement and quote it in N2. → fixed: new init error text in N2
- F11 [weak-negative] REQ-LEX-001.N3: the Then names AGENTS.md and CLAUDE.md, but not the constitution, the folders' .gitkeep files or specs/.sdd/active, which init --force writes today before AGENTS.md. Suggested fix: say the lexicon check runs before any write, and assert "no file is written". → fixed: the lexicon is checked before init writes anything; N3 asserts no file is written
- F12 [untestable] REQ-LEX-001.S1: "holds the Terms header" does not give the file's exact content (a title line? the separator row?). Suggested fix: give the exact text, or say "a `## Terms` section whose table has the header | Term | Meaning | Source |, its separator and no other row". → fixed: the 5 exact lines in the statement and S1
- F13 [ambiguity] REQ-LEX-002: a lexicon is valid when "every row has all three cells", while a change's term uses the placeholder rule; is the lexicon row "cart | a list | TBD" valid? Suggested fix: apply the same placeholder rule to lexicon rows, and add a scenario (error "specs/lexicon.md: term cart has no source"). → fixed: the placeholder rule applies to lexicon rows; N6 uses source "TBD"
- F14 [coverage] REQ-LEX-002: a lexicon that lists "cart" twice is not covered, and REQ-LEX-003's "replace the row of a term" would then be unclear. Suggested fix: a lexicon with a term listed twice (ignoring case) is not valid, error "specs/lexicon.md: term cart is listed twice"; add a scenario. → fixed: a term listed twice makes the lexicon invalid; N10 added
- F15 [coverage] REQ-LEX-002: no scenario for a change's `## Terms` section with no table or another header (e.g. `| Term | Definition | Source |`). Suggested fix: add a validation scenario, error "the Terms table needs the header | Term | Meaning | Source |" · no file changed. → fixed: N8 added, header error in the statement
- F16 [ambiguity] REQ-LEX-002.N3: with "Basket" and "basket", it is not said which spelling the error names. Suggested fix: the error names the term as first written ("term Basket is listed twice"), and N3 quotes that. → fixed: the error names the term as first written; N3 quotes "Basket"
- F17 [ambiguity] REQ-LEX-003: "identical" is not defined: is "Cart | a list | docs/glossary.md" identical to "cart | a list |  docs/glossary.md" (another case, extra space)? Suggested fix: compare meaning and source with runs of spaces collapsed; a term that differs only in case or spacing is identical and its row is left as it is; add a boundary scenario. → fixed: same meaning defined (spaces collapsed, case ignored for the term); B3 added in REQ-LEX-002 and REQ-LEX-003
- F18 [untestable] REQ-LEX-003: the output format is fixed only for one added term (S1) and part of a changed one (S2: "changed Cart"). Suggested fix: give one line, e.g. "specs/lexicon.md: added basket, changed Cart", and a scenario with both. → fixed: one output line "specs/lexicon.md: added <terms>, changed <terms>"; S5 added
- F19 [coverage] REQ-LEX-003: no scenario for a lexicon with text around the table (an intro paragraph, another section after Terms). Suggested fix: add a boundary scenario: the new row goes at the end of the Terms table and the rest of the file is byte-for-byte unchanged. → fixed: B4 added (intro and a later section unchanged)
- F20 [coverage] REQ-LEX-003: with no specs/lexicon.md and a change with no terms, it is not said whether archive creates the lexicon. Suggested fix: state it is not created; add a boundary scenario. → fixed: no terms never creates the lexicon; B5 added
- F21 [ambiguity] REQ-LEX-003.N1: archive runs the verify check first, which already reports the invalid lexicon (REQ-LEX-002), so the refusal is today's "archive refused: the verify check fails". Suggested fix: say so in the Then, with the REQ-LEX-002 error text. → fixed: N1 states the verify-check refusal with the REQ-LEX-002 error
- F22 [conflict] REQ-LEX-003: a change's term silently replaces an existing lexicon meaning at archive, after every review (S2 replaces a glossary definition with the change's own). → fixed: Q1 answer A: REQ-LEX-002 warns while open; N11 and S4 added
- F23 [contradiction] REQ-APR-004: the proposal says the vision is captured "at init or the first change", but the requirement refuses to approve a constitution whose Vision is empty, which blocks the "first change" route for a new project. → fixed: Q2 answer: "declined" passes for Vision and Domain; S4 added; Scope says the vision is captured at init
- F24 [coverage] REQ-APR-004: only one of the two headings present (Vision kept, Domain deleted) is not covered; "without these headings" reads as both missing. Suggested fix: check each section when its heading is present; add a scenario (Vision with text, no Domain heading: exit 0). → fixed: each section checked only when its heading is present; S5 added
- F25 [ambiguity] REQ-APR-004: the Source line form is not exact: does "* Source:" or "- source:" count? Suggested fix: a bullet line (- or *) starting with "Source:", ignoring case, as sdd.py reads Defect fields today. → fixed: a - or * bullet starting "Source:", ignoring case; B3 added
- F26 [weak-negative] REQ-APR-004.B1: the Then lacks "the front matter is unchanged". Suggested fix: add it. → fixed: B1 asserts the front matter is unchanged

- Q1 When a change redefines a term the lexicon already has, should check point it out before the spec gate? Example: the lexicon says "cart: a list (source docs/glossary.md)"; change 0040 lists "cart: the items a customer will buy (source product owner)". Today's spec replaces the row at archive with no warning, so the reviewer at the spec gate may not notice that an existing meaning is being changed. A) check warns "term cart changes the lexicon's meaning" while the change is open, and archive replaces the row as specified. B) no warning; archive replaces it and prints "changed cart". — recommended: A
  - Answer: A, check warns while the change is open; archive replaces the row (operator, 2026-12-02)
- Q2 Must a new project's constitution have its Vision and Domain filled before it can be approved? Example: the operator runs init, skips the vision questions, and runs `approve constitution`; with today's spec it is refused ("the constitution's Vision is empty"), yet the proposal says the vision can also be captured "at the first change". A) yes: approval is refused until both are filled; "the first change" covers projects initialized before this version, whose constitution has no Vision heading and is approved as before (deleting the headings also skips the check, recorded as a Known gap). B) no: approval with an empty Vision or Domain succeeds with a warning, and the first change's propose interview fills them. — recommended: A
  - Answer: the vision is captured during init, not at any change; if the operator chooses not to have one, the constitution records "declined" and is approved; an empty Vision is still refused (operator, 2026-12-02). The orchestrator applies the same to Domain.

### Round 2 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-PRP-001 | ok | Round 1 fixes F1 to F6 landed |
| REQ-PRP-002 | issues | F27 |
| REQ-LEX-001 | ok | Round 1 fixes F10 to F12 landed |
| REQ-LEX-002 | issues | F28 |
| REQ-LEX-003 | issues | F29, F30 |
| REQ-APR-004 | issues | F31 |

- F27 [ambiguity] REQ-PRP-002: "a missing Topics or Terms section adds nothing to the fingerprint" does not say what happens to a heading with nothing under it (e.g. `## Terms` holding only a template comment), which old changes created from a new template could have. Suggested fix: say a section with no text once comments are removed counts as missing; add a boundary scenario (a change whose spec_hash was written by 1.2.1, then an empty `## Terms` heading added: no lock error). → fixed: a section with no text once comments are removed counts as missing; B2 added
- F28 [coverage] REQ-LEX-002: "same meaning" covers both the meaning and the source, so a change that keeps the lexicon's wording but gives another source also gets the warning "term cart changes the lexicon's meaning". No scenario shows this. Suggested fix: add a state scenario (lexicon "cart | a list | docs/glossary.md", draft "cart | a list | product owner": exit 0 · warning "term cart changes the lexicon's meaning" · no file changed). The wording of the warning can stay. → fixed: the warning covers meaning or source, worded "term cart changes the lexicon's entry"; N12 added
- F29 [untestable] REQ-LEX-003: in the one-line output "specs/lexicon.md: added <terms>, changed <terms>", the comma separates the two parts and may also separate terms, so "added a, b, changed c" is ambiguous. The line is also not given for the case where only one part has terms (S1 shows "added basket" alone). Suggested fix: write the terms in each part separated by ", ", put "; " between the parts, and leave out an empty part ("specs/lexicon.md: added a, b; changed Cart"); B2 then asserts "specs/lexicon.md: added a, b, c". → fixed: "; " between the parts, ", " between terms, an empty part left out; S5 and B2 assert it
- F30 [ambiguity] REQ-LEX-003.S2: "one cart row, holding the change's row" does not say where the replaced row goes. Suggested fix: the change's row replaces the old one in the same place; S2's Then says "at the old row's position" and gives a lexicon with a row after cart. → fixed: the row is replaced in place; S2 has a tax row after cart and asserts the position
- F31 [ambiguity] REQ-APR-004: "a section whose text is 'declined' passes" does not say whether "Declined", "declined." or "declined" next to a template comment count. Suggested fix: compare with comments removed, case ignored and a final period allowed; add a boundary scenario ("Declined." in Vision: exit 0 · a constitution row). → fixed: "declined" compared with comments removed, case ignored, final period allowed; B4 added

### Round 3 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-PRP-001 | ok | unchanged since Round 2 |
| REQ-PRP-002 | ok | F27 landed: empty section counts as missing, B2 |
| REQ-LEX-001 | ok | unchanged since Round 2 |
| REQ-LEX-002 | ok | F28 landed: warning on meaning or source, N12 |
| REQ-LEX-003 | ok | F29 and F30 landed: "; " between parts, in-place replacement, S2 and B2 |
| REQ-APR-004 | ok | F31 landed: comments and case ignored, final period allowed, B4 |

No new findings or questions.

### Round 4 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-PRP-001 | ok | unchanged since Round 3 |
| REQ-PRP-003 | issues | F32, F33, F34 |
| REQ-PRP-002 | ok | unchanged since Round 3 |
| REQ-LEX-001 | ok | unchanged since Round 3 |
| REQ-LEX-002 | ok | unchanged since Round 3 |
| REQ-LEX-003 | ok | unchanged since Round 3 |
| REQ-APR-004 | issues | F35 |

- F32 [conflict] REQ-PRP-003: living REQ-ORC-005 says that while a draft has any spec error, `next` lists `sdd specify` first. An uncovered topic is a spec error (REQ-PRP-001), yet REQ-PRP-003 puts the propose line first and says it does not add `sdd specify`. Living REQ-ORC-004 also says every step line is `<n>. sdd <phase>`, and the propose line adds text after the phase. Its fixtures S1 and B2 to B3 ("a clean standard draft") no longer stay clean without a Topics section. Neither requirement is marked [MODIFIED], and orchestration=ORC is missing from the front matter. Suggested fix: restate REQ-ORC-004 (step-line form) and REQ-ORC-005 (topic errors lead to propose, not specify) in full as [MODIFIED], add orchestration=ORC to capabilities, and say the "clean" fixtures cover every core topic. → fixed: REQ-ORC-004 and REQ-ORC-005 restated as [MODIFIED] (step-line form; propose before specify); REQ-PRP-003 folded into REQ-ORC-005 and removed; clean fixtures cover every core topic; orchestration=ORC added
- F33 [ambiguity] REQ-PRP-003: three REQ-PRP-001 errors are not "uncovered topics": a table without the header, a topic recorded twice and a second `## Topics` section. It is not said whether they lead to propose or to specify. Suggested fix: a table without the header counts as a missing section (all 9 named); a duplicate row or a second section adds `sdd specify` as any spec error does. Add one scenario each for the header case and the duplicate case. → fixed: a table without the header lists all 9; a duplicate row or second section leads to specify; N11 and N12 added to REQ-ORC-005
- F34 [untestable] REQ-PRP-003.S2: "the later steps" is not given. Suggested fix: write them out ("3. sdd tasks" · "4. sdd clarify" · the plan gate line), as REQ-ORC-005.S4 does. → fixed: REQ-ORC-005.S6 lists the steps: 3. sdd tasks, 4. sdd clarify, the plan gate
- F35 [coverage] REQ-APR-004: the note appears only while a heading is missing. A new project's constitution has both headings with empty sections (S1), so its missing vision is never pointed out until `approve constitution` refuses. Also, it is not said whether status --json carries the note. Suggested fix: print the note too while a section is empty (not text, not "declined"), with a state scenario (just after init: status shows both notes). Leave status --json unchanged and say so. → fixed: the note also shows while a section is empty; status --json unchanged; S9 added

### Round 5 — 2026-12-02 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-PRP-001 | ok | unchanged since Round 4 |
| REQ-PRP-002 | ok | unchanged since Round 4 |
| REQ-LEX-001 | ok | unchanged since Round 4 |
| REQ-LEX-002 | ok | unchanged since Round 4 |
| REQ-LEX-003 | ok | unchanged since Round 4 |
| REQ-APR-004 | issues | F35 landed (empty sections noted, S9, status --json unchanged); F36 |
| REQ-ORC-004 | ok | F32 landed: restated in full; only the propose-line form and the "every core topic covered" fixtures (S1, S9, B2, B3) differ from the living version |
| REQ-ORC-005 | issues | F32 to F34 landed: living scenarios all kept, PRP-003's moved in as S5, S6, N9 to N16, B3, B4; F37 |

- F36 [ambiguity] REQ-APR-004: the note says "the constitution has no Vision section" even when the section exists and is empty (S9, just after init), which is wrong on its face. Suggested fix: word the notes "the constitution has no vision: ask the operator for the vision, or record 'declined'" and "the constitution has no domain: ask the operator for the domain and its sources, or record 'declined'". → fixed: notes worded "the constitution has no vision: …" and "the constitution has no domain: …"
- F37 [weak-negative] REQ-ORC-005.N11: a table without its header counts as uncovered topics, so it should not add `sdd specify`, but the Then does not assert it. Suggested fix: add "no 'sdd specify' line" to N11, and in the statement say the missing-header error is not one of the "other" spec errors. → fixed: N11 asserts no "sdd specify" line; the statement excludes the missing header from the other spec errors
