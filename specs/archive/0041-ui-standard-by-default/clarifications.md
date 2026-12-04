<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the spec gate (standard changes at internal
and above; any size at production and above). -->

## Clarifications

### Round 1 — 2026-12-04 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-007 | issues | F1, F2 |
| REQ-UIK-008 | issues | F3, F4, F5, F6 |

- F1 [ambiguity] REQ-UIK-007: the comparison says "comments removed, case ignored and a final period allowed", but the text sdd.py compares (constitution_parts, is_declined) also has fenced code blanked and spacing collapsed, so "Declined ." across lines or a section holding only a fenced block behave in ways the statement doesn't say → fixed: the REQ-UIK-007 statement now reads "compared with comments and fenced code removed, spacing collapsed, case ignored and a final period allowed" (as constitution_parts and is_declined do)
- F2 [untestable] REQ-UIK-007 N1, N2: the Givens don't say the Vision and Domain are valid, and the statement doesn't say which error wins when the Vision is empty and the UI text is invalid; a test could get "the constitution's Vision is empty" instead → fixed: N1 and N2 Givens read "the S2 constitution, but its UI section reads …"; the statement says the UI section is checked after the Vision and the Domain (as constitution_section_error orders them)
- F3 [coverage] REQ-UIK-008: "no command shall refuse or warn" is stated only while the heading is missing or the section empty; with "declined" the statement is silent on the gates and only ui setup (B2) has a scenario → fixed: REQ-UIK-008 states that whatever the UI section holds, the named commands do not refuse or warn because of it (the approve constitution check and the constitution-change refusal aside); B4 added: "declined", no UI, mini draft ready · approve plan · exit 0 · planned
- F4 [ambiguity] REQ-UIK-008: "no command" is unbounded and can't be tested as written → fixed: the commands are named: approve spec, approve plan, approve results, ui setup, check and status
- F5 [weak-negative] REQ-UIK-008 N1: "the same keys as with an empty UI section" doesn't show that the notes list holds no UI entry → fixed: N1 Then reads "the same JSON as with an empty UI section (no ui key, the same notes)"
- F6 [conflict] REQ-UIK-008 S1 / REQ-UIK-006: REQ-UIK-006 says that with no UI record status reports nothing about a design; S1 prints a "ui:" line in that state, and the delta doesn't say whether that line counts as a design report → fixed: REQ-UIK-008 adds "the declined line is not a design line under REQ-UIK-006"; REQ-UIK-006 unchanged
- F7 [coverage] Known gaps: the must-never "setup changes the approved theme or components without a design approval" is mapped to nothing in the delta; the existing REQ-UIK-001 N4 ("this project already has a UI") and REQ-UIK-004 already hold it → fixed: Known gaps line added: this must-never rests on REQ-UIK-001 N4 ("this project already has a UI") and REQ-UIK-004, unchanged
- F8 [contradiction] proposal title: "and the tool enforces it" contradicts Scope Out (tool enforcement kept out, operator: "Keep the default only") → fixed: proposal title and H1 now read "The shadcn UI standard is the default for every screen"; Intent, Scope, Topics untouched

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (substantive only, any number): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->

No questions: every point above is settled by the code, the living spec, the locked intent or a safe default.

### Round 2 — 2026-12-04 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-007 | issues | F1 |
| REQ-UIK-008 | issues | F2, F3 |

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (substantive only, any number): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->

- F1 [untestable] REQ-UIK-007 B1, B2: the Givens ("a constitution whose UI section reads …") don't say the Vision and Domain are valid; built from the init template, the Vision is empty and approve constitution refuses with "the constitution's Vision is empty" before the UI section is read, so the expected exit 0 fails for a reason the scenario doesn't name → suggested fix: B1 and B2 Givens read "the S2 constitution, but its UI section reads …" as N1 and N2 already do → fixed: B1 and B2 Givens now read "the S2 constitution, but its UI section reads \"Declined.\" under the template comment" and "the S2 constitution, but its UI section holds a blank line and a comment only"
- F2 [coverage] REQ-UIK-008: check with no active change and a UI set up takes its own path (check_design_only, which adds constitution_notes), and no scenario shows that path stays silent about a "declined" UI section; S2 and S5 both have an active draft → suggested fix: add B5: an approved constitution whose UI section reads "declined", a UI set up in "web" with an approved design, no active change · check · exit 0 · no line mentions the UI choice · no warning added → fixed: REQ-UIK-008 B5 added: "declined", a UI set up in "web" with an approved design, no active change · check · exit 0 · "check design (no active change)" · no line mentions the UI choice · no warning added · result: OK (the check_design_only path, whose warnings are constitution_notes: Vision and Domain only)
- F3 [conflict] Known gaps: "A 'declined' written but not yet approved already shows in status; the gates refuse until the operator approves the constitution" is true only for a constitution approved before; per REQ-APR-002 S4 (constitution_state: changed only against a fingerprint reference), a never-approved constitution, as init writes it, blocks no gate, so a "declined" written there passes every gate unapproved → suggested fix: reword the gap line: "a 'declined' not yet approved already shows in status; in an approved constitution the gates refuse until it is re-approved (REQ-APR-002), while a never-approved constitution blocks no gate (REQ-APR-002 S4) and status shows 'constitution not approved' beside the declined line" → fixed: the Known gaps line now reads as suggested (checked against REQ-APR-002 S4 and constitution_state: no fingerprint reference means not changed; status prints "(constitution not approved)")

No questions: every point above is settled by the code, the living spec, the locked intent or a safe default.
