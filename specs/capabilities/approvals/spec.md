---
capability: approvals
prefix: APR
---

# Capability: approvals

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- Only the constitution gains a fingerprint; capability specs stay protected by being written only through sdd.py. (0001-approval-integrity)
- A constitution approved by an earlier version is unprotected until its first approval under this version; that approval records a fingerprint but cannot label a lowering. (0001-approval-integrity)
- A constitution that was never approved blocks no gate (Q7); a later change may require the first approval. (0001-approval-integrity)
- Approvals are plain-text records: a deliberately forged approval row is not detected. Review approval rows in pull requests. (0001-approval-integrity)
- sdd.py cannot tell who ran a command: an agent can record a spec or plan approval without `--ultra`, or an intent, amend or results approval in the operator's name, and sdd.py doesn't check that the evidence of a spec or plan approval marked ultra quotes the operator's intent approval; approval rows are plain-text records, as for every approval. (0040-ultra-mode)
- Right after the intent approval, before any requirement exists, the intent cannot be amended: `approve amend` runs the full check and refuses on "no requirements yet". An intent fix waits until the first requirement is written. (0040-ultra-mode)

## Change history
- 0001-approval-integrity — Results gate ignores the verdict; constitution edits go undetected (2026-10-14): added REQ-APR-001, added REQ-APR-002, added REQ-APR-003
- 0032-propose-interview — A formal proposal interview with a full topic set (2026-12-02): added REQ-APR-004
- 0040-ultra-mode — Ultra mode runs every step after the interview without the operator, and every change keeps an execution log (2026-12-03): added REQ-APR-005, added REQ-APR-006, added REQ-APR-007, added REQ-APR-008, added REQ-APR-009
- 0033-stakeholder-input — Stakeholders contribute to a change's intent through one interview file (2026-12-06): modified REQ-APR-008, modified REQ-APR-009
- 0025-baseline — Draft specs from existing code (baseline) (2026-12-15): modified REQ-APR-005

## Requirements

### REQ-APR-001 The results gate requires a PASS verdict
When the operator approves the results of a standard change, or a mini change
is marked verified, sdd.py shall proceed only if the latest verdict line of the
Verification section has the verdict word PASS. A verdict line is a line of that
section, outside fenced code blocks and HTML comments, whose text after an
optional list marker (`-`, `*`, `+`, or a number followed by `.` or `)`) and
`*`/`_` emphasis begins with "Verdict:" in any case;
table rows and mid-line mentions are not verdict lines. The verdict word is the
run of letters after the colon: PASS or GAPS in any case; anything else, such as
PASSED, is unknown.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard change in verifying, verify check OK, the Verification section ending with "Verdict: PASS" | approve results | exit 0 · status verified · one results row in Approvals |
| R1 | validation | the S1 change, but the latest line is "Verdict: GAPS — F1 open" | approve results | exit 1 · the error contains "GAPS — F1 open" · status stays verifying · no results row |
| N1 | validation | the S1 change, but no verdict line | approve results | exit 1 · error "no verdict" · status stays verifying · no results row |
| N2 | validation | the S1 change, but the latest line is "Verdict: maybe" | approve results | exit 1 · the error lists PASS and GAPS · status stays verifying · no results row |
| B1 | boundary | the S1 change, but the latest line is "Verdict: pass — 0 findings" | approve results | exit 0 · status verified |
| B2 | boundary | the S1 change, with an earlier "Verdict: PASS" and a later "**Verdict:** GAPS — F3" | approve results | exit 1 · status stays verifying · no results row |
| B3 | boundary | the S1 change, with "Verdict: PASS" followed by a fenced code block containing "Verdict: GAPS" | approve results | exit 0 · status verified |
| B4 | boundary | the S1 change, with an earlier "Verdict: PASS" and a later "1. Verdict: GAPS — F4" | approve results | exit 1 · status stays verifying · no results row |
| B5 | boundary | the S1 change, with an earlier "Verdict: PASS" and a later "1) Verdict: GAPS — F4" | approve results | exit 1 · status stays verifying · no results row |
| B6 | boundary | the S1 change, with "Verdict: GAPS — F1" followed by a table row "\| Verdict \| PASS \|" | approve results | exit 1 · status stays verifying · no results row (a table row is not a verdict line) |
| B7 | boundary | the S1 change, with "Verdict: GAPS — F1" followed by "The final Verdict: PASS was expected" | approve results | exit 1 · status stays verifying · no results row (a mid-line mention is not a verdict line) |
| B8 | boundary | the S1 change, with "Verdict: GAPS — F1" followed by a multi-line HTML comment whose middle line is "Verdict: PASS" | approve results | exit 1 · status stays verifying · no results row (a comment is not a verdict line) |
| N3 | state | the S1 change, with an earlier "Verdict: PASS" and a later "Verdict: GAPS — F2" | approve results | exit 1 · status stays verifying · no results row |
| S2 | state | the S1 change, with an earlier "Verdict: GAPS" and a later "Verdict: PASS" | approve results | exit 0 · status verified (the latest verdict wins) |
| N6 | validation | the S1 change, but the latest line is "Verdict: PASSED" | approve results | exit 1 · the error lists PASS and GAPS · status stays verifying · no results row |
| N4 | dependency | the S1 change, but its verification.md file was deleted | approve results | exit 1 · error "no verdict" · status stays verifying · no results row |
| S3 | happy | a mini change in verifying, verify check OK, the Verification section ending with "Verdict: PASS" | advance verified | exit 0 · status verified |
| R2 | validation | a mini change in verifying, verify check OK, the Verification section ending with "Verdict: GAPS" | advance verified | exit 1 · the error contains "GAPS" · status stays verifying · spec.md is unchanged |
| N5 | validation | a mini change in verifying, verify check OK, no verdict line | advance verified | exit 1 · error "no verdict" · status stays verifying · spec.md is unchanged |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-APR-002 Constitution changes after approval are detected
When the operator approves the constitution, sdd.py shall record its
fingerprint and approved level in the front matter (fingerprint,
approved_level) and at the end of that approval row's Evidence cell; only a
note at the very end of the cell counts. The constitution is changed since
approval when the newest approval row that carries a fingerprint differs from
the current content, or when the front matter's fingerprint is missing,
unreadable or different from that row's. When no approval row carries a
fingerprint, a valid fingerprint in the front matter is the reference. While
it is changed, status shall report it, check shall report it as an error and
exit 1, and approve spec, plan, results and amend, advance verified and archive
shall refuse; approve constitution, new and the other advance moves are not
blocked. The fingerprint is the first 12 hex digits of a SHA-256 over the
constitution with HTML comments and blank lines removed and runs of whitespace
inside each line collapsed (re-wrapping a paragraph is a change); it excludes
the Approvals section and the front-matter keys approved, fingerprint and
approved_level.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized repository whose constitution isn't approved | approve constitution | exit 0 · the front matter holds "fingerprint: <12 hex digits>" and "approved_level: <level>" · the row's Evidence cell ends with the same fingerprint and level · status shows no change note |
| R1 | state | an approved constitution to which "10. Anything goes." was then added | status | the output says the constitution changed since approval and names sdd approve · status --json has constitution_changed true and constitution_approved true · exit 0 |
| N1 | state | that changed constitution and a mini draft ready for plan approval | approve plan | exit 1 · the error says the constitution changed since approval · the change stays draft · no plan row · spec.md is unchanged |
| N5 | state | that changed constitution and an active change | check | exit 1 · the error says the constitution changed since approval |
| N6 | state | that changed constitution and a mini change in verifying, verify check otherwise OK, "Verdict: PASS" | advance verified | exit 1 · the error says the constitution changed since approval · status stays verifying |
| S2 | happy | that changed constitution | approve constitution | exit 0 · a "constitution (re-approval)" row · status shows no change note |
| N2 | validation | a constitution with approved: yes and a fingerprint that matches its content | approve constitution | exit 1 · error "nothing changed since approval" · no new row · the constitution file is unchanged |
| N3 | validation | an approved constitution whose fingerprint line was edited by hand | status | the output says the constitution changed since approval · exit 0 · nothing is rewritten |
| N7 | validation | an approved constitution whose fingerprint line was deleted | status | the output says the constitution changed since approval · exit 0 · nothing is rewritten |
| N8 | validation | an approved constitution whose front-matter delimiters were removed | status | the output says the constitution changed since approval · exit 0 · nothing is rewritten |
| B1 | boundary | an approved constitution with only blank lines and an HTML comment added | status | no change note · exit 0 · nothing is rewritten |
| B2 | boundary | an approved constitution with a double space added inside one rule | status | no change note · exit 0 · nothing is rewritten |
| B3 | boundary | an approved constitution with a row added by hand to the Approvals section, without a fingerprint | status | no change note · exit 0 · nothing is rewritten |
| B4 | boundary | an approved constitution in which one rule's line was split into two lines with the same words | status | the output says the constitution changed since approval · exit 0 · nothing is rewritten |
| N4 | state | a constitution approved by an earlier version (approved: yes, no fingerprint anywhere) | status | no change note · exit 0 · nothing is rewritten |
| S3 | state | that earlier-version constitution | approve constitution | exit 0 · a fingerprint is recorded in the front matter and the row · status shows no change note |
| S4 | state | a constitution that was never approved (approved: no, as init writes it) and a mini draft ready for plan approval | approve plan | exit 0 · the change is planned, as today |
| N9 | validation | approved at internal, edited to production, then re-approved with evidence quoting an older note "fingerprint 0123456789ab · level prototype" | status | no change note · assurance production · new changes are created at production |
| N10 | state | an approved constitution, then a hand-added newer row without a fingerprint and the front-matter fingerprint line deleted | status | the output says the constitution changed since approval · exit 0 · nothing is rewritten |
| S5 | state | an approved constitution whose fingerprinted approval rows were all deleted, front-matter fingerprint kept, then a rule added | status | the output says the constitution changed since approval · the front-matter approved level stays in force |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules
- N/A dependency: only the local constitution file is read; a missing file is already reported as not initialized

### REQ-APR-003 The approved assurance level stays in force
While the constitution has unapproved changes, sdd.py shall use the level
recorded at its last approval as the project level: the default and the floor
for new, the floor in check, and the level status shows. When an approval
accepts a lower level than the previous approved level, that row's Evidence
cell shall end with "assurance lowered <old> → <new>". When no approved level is
recorded and the front matter's level is missing or not one of the four
levels, new, check and status shall refuse with an error naming the four levels.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a constitution approved at internal, unchanged | new demo | the change is created at internal |
| R1 | state | approved at internal, then edited to "assurance: prototype", not re-approved | new demo | the change is created at internal · status shows "internal (prototype pending approval)" · status --json has assurance internal and assurance_pending prototype |
| N3 | state | approved at internal, edited to "assurance: prototype", not re-approved | new demo --assurance prototype | exit 1 · the error says it is lower than the project level 'internal' · no change folder is created |
| S2 | state | that edit, then the operator re-approves | approve constitution | exit 0 · the row's Evidence cell ends with "assurance lowered internal → prototype" · later changes are created at prototype |
| N1 | validation | the front matter edited to "assurance: sloppy", or its assurance line deleted | approve constitution | exit 1 · the error lists the four levels · no new row · internal stays in force · the constitution file is unchanged |
| B1 | boundary | approved at internal, edited to "assurance: production", not re-approved | new demo | the change is created at internal · status shows "internal (production pending approval)" |
| B2 | boundary | approved at internal, edited to "assurance: production" | approve constitution | exit 0 · the row has no "lowered" note · later changes are created at production |
| B3 | boundary | approved at internal, a project rule added, level unchanged | approve constitution | exit 0 · the row has no "lowered" note |
| N2 | state | a constitution approved by an earlier version (no recorded level) | new demo | the change uses the level in the front matter, as before · nothing is rewritten |
| S4 | state | a constitution approved by an earlier version at internal, then edited to "assurance: prototype" | approve constitution | exit 0 · fingerprint and approved_level prototype are recorded · the row has no "lowered" note |
| N4 | validation | a never-approved constitution with "assurance: prodution" | new demo | exit 1 · the error names "prodution" and lists the four levels · no change folder is created |
| N5 | validation | that never-approved constitution with "assurance: prodution" | status | exit 1 · the error names "prodution" and lists the four levels |
| N6 | validation | a constitution approved by an earlier version, then edited to "assurance: prodution", with an active change | check | exit 1 · the error names "prodution" and lists the four levels |
| N7 | validation | a never-approved constitution whose assurance line was deleted | new demo | exit 1 · the error says "(missing)" and lists the four levels · no change folder is created |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules
- N/A dependency: only the local constitution file is read; a missing file is already reported as not initialized

### REQ-APR-004 The constitution names the vision and the domain
The constitution init writes shall hold a `## Vision` section and a
`## Domain` section, and approve constitution shall refuse, changing
nothing, while a Vision section has no text, or a Domain section has no
bullet line (`-` or `*`) starting "Source:" (ignoring case) with text after
it; a section whose text is "declined" passes, compared with comments
removed, case ignored and a final period allowed. Each section is checked only
when its heading is present, so a constitution without them is approved as
before; while a heading is missing or its section is empty (no text, not
"declined"), status shall print the note "the
constitution has no vision: ask the operator for the vision, or record
'declined'" (Domain likewise: "the constitution has no domain: ask the
operator for the domain and its sources, or record 'declined'"), and check shall report it as a warning, neither changing its
exit code; status --json is unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an empty folder | init --assurance internal | specs/constitution.md has the headings "## Vision" and "## Domain" · approved: no |
| S2 | happy | a constitution with the vision "A spec-first helper for agent teams" and the domain line "- Source: the SDD method docs" | approve constitution --evidence "ok" | exit 0 · a constitution row with a fingerprint |
| S4 | happy | a constitution whose Vision and Domain each read "declined" | approve constitution --evidence "ok" | exit 0 · a constitution row |
| N1 | validation | a constitution whose Vision holds only a comment | approve constitution --evidence "ok" | exit 1 · error "the constitution's Vision is empty" · no row · the front matter is unchanged |
| N2 | validation | a constitution whose Domain has text and no Source line | approve constitution --evidence "ok" | exit 1 · error "the constitution's Domain names no source" · no row · the front matter is unchanged |
| S3 | state | a constitution approved by 1.2.1 with neither heading, then a rule edited | approve constitution --evidence "ok" | exit 0 · a "constitution (re-approval)" row |
| S5 | state | a constitution with a Vision holding text and no Domain heading | approve constitution --evidence "ok" | exit 0 · a constitution row |
| S6 | state | an approved constitution with neither heading | status | exit 0 · the Vision note and the Domain note · no file changed |
| S7 | state | an approved constitution with a Vision and no Domain heading, and an active draft with no errors | check | exit 0 · a warning with the Domain note · no Vision note · no file changed |
| S9 | state | a project just initialized | status | exit 0 · the Vision note and the Domain note · no file changed |
| S8 | state | an approved constitution whose Vision and Domain each read "declined" | status | exit 0 · no Vision or Domain note |
| B1 | boundary | a Domain with the line "- Source:" and nothing after it | approve constitution --evidence "ok" | exit 1 · error "the constitution's Domain names no source" · no row · the front matter is unchanged |
| B2 | boundary | a Domain with two Source lines | approve constitution --evidence "ok" | exit 0 · a constitution row |
| B3 | boundary | a Domain with the line "* source: the SDD method docs" | approve constitution --evidence "ok" | exit 0 · a constitution row |
| B4 | boundary | a constitution whose Vision reads "Declined." under a template comment, and a Domain with a Source line | approve constitution --evidence "ok" | exit 0 · a constitution row |

- N/A dependency: only the constitution is read; a missing one is the existing "not initialized" refusal
- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-APR-005 Spec and plan approvals can be marked ultra, except a baseline's spec approval
When the operator approves the spec of a change that is not a baseline, or
the plan, with `--ultra`, the evidence
quoting the operator's intent approval, sdd.py shall refuse it, right after the
gate's size and status checks and before every later check, unless the change
holds an "intent" row, then apply every check of the unmarked approval, record the approval row with the gate "spec (ultra)" or
"plan (ultra)" and that evidence, and move and lock the change as the unmarked
approval does; the marked row counts as that gate's approval wherever one is
required, and only a Gate cell equal to "spec (ultra)" or "plan (ultra)" exactly
is marked; the spec approval of a baseline given with `--ultra` shall be
refused right after the change is read, with the error "the spec approval of
a baseline is the operator's own: it cannot be marked ultra", changing no
file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard draft ready for spec approval | approve spec --ultra --evidence "intent approved (operator, chat 2026-12-03), ultra requested" | exit 0 · status spec-approved · the spec is locked · one row with gate "spec (ultra)" and that evidence · no row with gate "spec" |
| S2 | happy | a standard change at designed, ready for plan approval | approve plan --ultra --evidence "intent approved (operator, chat 2026-12-03), ultra requested" | exit 0 · status planned · one row with gate "plan (ultra)" and that evidence |
| S3 | happy | a mini draft ready for plan approval | approve plan --ultra --evidence "intent approved (operator, chat), /sdd fix the parser ultra mode" | exit 0 · status planned · the spec is locked · one row with gate "plan (ultra)" |
| S4 | state | the S1 change after its approval, unedited | check | exit 0 · no error about a missing spec approval |
| N1 | validation | a standard draft ready for spec approval | approve spec --ultra --evidence "" | exit 1 · the error asks for --evidence · status stays draft · no approval row |
| N2 | state | a standard draft with one unanswered question, otherwise ready for spec approval | approve spec --ultra --evidence "/sdd ultra" | exit 1 · error "1 open question(s) must be answered first" · status stays draft · no approval row · no spec_hash in front matter |
| N3 | state | the S1 change after its approval | approve spec --ultra --evidence "/sdd ultra" | exit 1 · the error says spec approval applies to a draft change · still one "spec (ultra)" row · status stays spec-approved |
| N4 | state | a standard change at spec-approved (not designed) | approve plan --ultra --evidence "/sdd ultra" | exit 1 · the error says plan approval comes after design · no plan row · status stays spec-approved |
| N5 | dependency | a standard change at designed whose analysis has an error | approve plan --ultra --evidence "/sdd ultra" | exit 1 · error "plan approval refused: fix the analyze errors first" · no plan row · status stays designed |
| N6 | state | a standard draft ready for spec approval, with no "intent" row | approve spec --ultra --evidence "/sdd ultra" | exit 1 · error "an ultra approval needs the operator's intent approval first (sdd.py approve intent)" · status stays draft · no approval row · no spec_hash in front matter |
| N7 | state | a mini draft ready for plan approval, with no "intent" row | approve plan --ultra --evidence "/sdd ultra" | exit 1 · the same error · status stays draft · no approval row · no spec_hash in front matter |
| B1 | boundary | a standard change at designed whose Approvals hold "intent" and an unmarked "spec", ready for plan approval | approve plan --ultra --evidence "intent approved (operator)" | exit 0 · status planned · Approvals hold "intent", "spec", then "plan (ultra)" · the change counts as run in ultra |
| B2 | boundary | a standard draft ready for spec approval, with no "intent" row | approve spec --evidence "ok (operator)" with no --ultra | exit 0 · one row with gate "spec" · no row marked ultra (unchanged behavior: the unmarked gate needs no intent row) |
| B3 | boundary | a mini change at implementing whose only Approvals row was hand-edited to the gate "Plan (Ultra)" | check | exit 1 · error "status is 'implementing' but no plan approval is recorded in ## Approvals" · no file changed |
| B4 | boundary | a standard draft ready for spec approval whose only Approvals row has the gate "Intent" | approve spec --ultra --evidence "/sdd ultra" | exit 1 · the "needs the operator's intent approval first" error · status stays draft · no spec row |
| N8 | validation | the REQ-BSL-005.S1 baseline with an "intent" row | approve spec --ultra --evidence "/sdd ultra" --tests proceed | exit 1 · error "the spec approval of a baseline is the operator's own: it cannot be marked ultra" · status stays clarifying · no spec row · specs/capabilities/, specs/archive/ and specs/holds.md unchanged |

- N/A access: sdd.py runs locally with no users or roles; that the evidence quotes the operator's own intent approval is governed by the agent rules

### REQ-APR-006 Only spec and plan approvals can be marked ultra
If an intent, results, amend, constitution or design approval is given with `--ultra`,
then sdd.py shall exit 1, right after the check that the project is
initialized and before the evidence check and every other check of that gate,
with the error "the <gate> approval is the operator's own: it cannot be marked
ultra", and change no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | validation | a standard change run in ultra, verify-ready | approve results --ultra --evidence "/sdd ultra" | exit 1 · error "the results approval is the operator's own: it cannot be marked ultra" · status stays verifying · no results row |
| N2 | validation | a mini change run in ultra, verify-ready | approve results --ultra --evidence "/sdd ultra" | exit 1 · the same error · status stays verifying · spec.md is unchanged |
| N3 | validation | a standard change at implementing with an approved spec edited since approval and its Amendments entry logged | approve amend --ultra --evidence "/sdd ultra" | exit 1 · error "the amend approval is the operator's own: it cannot be marked ultra" · spec_hash unchanged · no amend row |
| N4 | validation | an edited, valid constitution | approve constitution --ultra --evidence "/sdd ultra" | exit 1 · error "the constitution approval is the operator's own: it cannot be marked ultra" · the constitution file is byte-for-byte unchanged |
| N5 | validation | a project with a UI whose design changed since approval | approve design --ultra --evidence "/sdd ultra" | exit 1 · error "the design approval is the operator's own: it cannot be marked ultra" · specs/design-approvals.md is unchanged |
| N6 | state | a standard change at implementing (not verifying) | approve results --ultra --evidence "/sdd ultra" | exit 1 · the "cannot be marked ultra" error, not the status error · status stays implementing |
| N8 | validation | a standard change run in ultra, verify-ready | approve results --ultra --evidence "" | exit 1 · only the "cannot be marked ultra" error, not the error asking for --evidence · status stays verifying · no results row |
| N9 | validation | a standard feature draft with covered topics and no "intent" row | approve intent --ultra --evidence "/sdd ultra" | exit 1 · error "the intent approval is the operator's own: it cannot be marked ultra" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N7 | state | a standard change at verified whose Approvals hold "spec (ultra)", "plan (ultra)" and a hand-written "results (ultra)" row, and no "results" row | check | exit 1 · error "status is 'verified' but no results approval is recorded in ## Approvals" · no file changed |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-APR-007 A change run in ultra needs the operator's results approval at any size
While a mini change is run in ultra, sdd.py shall refuse to move it from
verifying to verified with `advance verified` (a standard change, run in ultra
or not, keeps its current refusal), shall accept `approve results` for it at
any size, with the checks of the standard results gate (status verifying, the
defect gate of REQ-DEF-007, the verify check, a PASS verdict), and shall report
in `check`, and so in every gate that runs it, a mini change run in ultra at
verified (or blocked from verified) with no "results" row with the standard
error "status is 'verified' but no results approval is recorded in ## Approvals",
so that it reaches verified, and can be archived, only through the operator's
results approval; a change run in ultra blocked from verified may still return
to verified with `advance verified`, and a mini change not run in ultra keeps
its single gate.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a mini change run in ultra, verify-ready | approve results --evidence "findings F1-F3 accepted (operator, chat 2026-12-04)" | exit 0 · status verified · one row with gate "results" and that evidence |
| S2 | happy | the S1 change after its results approval | archive | exit 0 · the change is archived as a verified mini change is today |
| S3 | happy | a standard change run in ultra, verify-ready | approve results --evidence "findings accepted (operator)" | exit 0 · status verified · one "results" row (unchanged behavior) |
| N1 | state | a mini change run in ultra, verify-ready | advance verified | exit 1 · error "this change ran in ultra: the operator approves the results (sdd.py approve results)" · status stays verifying · spec.md is unchanged |
| N2 | state | a mini change run in ultra, verify-ready | archive | exit 1 · error "archive needs a verified change (status is 'verifying')" · nothing moved to specs/archive/ · no capability spec changed |
| N3 | state | a mini change run in ultra at verified, its status set by hand, with no "results" row | archive | exit 1 · error "archive refused: the verify check fails" · the check reports "status is 'verified' but no results approval is recorded in ## Approvals" · nothing moved · no capability spec changed |
| N8 | state | a mini change run in ultra at verified, its status set by hand, with no "results" row | check | exit 1 · error "status is 'verified' but no results approval is recorded in ## Approvals" · no file changed |
| N4 | validation | a mini change run in ultra at verifying, verify check OK, latest "Verdict: GAPS — F1 open" | approve results --evidence "ok (operator)" | exit 1 · the error contains "GAPS — F1 open" · status stays verifying · no results row |
| N5 | state | a mini change run in ultra at implementing | approve results --evidence "ok (operator)" | exit 1 · the error says results approval applies to a verifying change · status stays implementing · no results row |
| N7 | state | a mini change not run in ultra (row "plan"), verify-ready | approve results --evidence "ok (operator)" | exit 1 · error "mini changes have no results gate: use sdd.py advance verified" (unchanged behavior) · status stays verifying |
| N9 | state | a standard change run in ultra (row "spec (ultra)"), verify-ready | advance verified | exit 1 · error "standard changes need the operator's results approval: sdd.py approve results" (unchanged behavior) · status stays verifying |
| N10 | state | a mini change run in ultra blocked from verified (blocked_from: verified), its Approvals holding "plan (ultra)" and no "results" row, "Verdict: PASS" | advance verified | exit 1 · error "cannot mark verified: the verify check fails" · status stays blocked · spec.md is byte-for-byte unchanged |
| B1 | boundary | a mini change not run in ultra, verify-ready | advance verified | exit 0 · status verified (unchanged behavior) |
| B2 | boundary | a mini change run in ultra at verifying, verify-ready | check --stage verify | exit 0 · no error about a missing results approval before verified |
| B3 | boundary | a mini change run in ultra blocked from verified (blocked_from: verified), its Approvals holding "plan (ultra)" and "results", verify check OK, "Verdict: PASS" | advance verified | exit 0 · status verified · no blocked_from in front matter |
| B4 | boundary | a mini change run in ultra (row "plan (ultra)"), verify-ready | advance implementing | exit 0 · status implementing (only the move to verified is refused) |

- N/A dependency: only the change's own files and specs/defects.md are read; a deleted verification file is covered by REQ-APR-001.N4; the defect gate for a mini change run in ultra is REQ-DEF-007.N8
- N/A access: sdd.py runs locally with no users or roles; that the results evidence is the operator's own words is governed by the agent rules

### REQ-APR-008 The operator approves the documented intent
When the operator approves the intent with `approve intent --evidence "<their
words>"` on an open change (draft or clarifying), at any size and type, sdd.py
shall record a row with the gate "intent" and that evidence, leave the status
unchanged, print "<id>: intent approved; the intent is locked (status stays
'<status>')", and lock the intent as REQ-APR-009 says; it shall refuse, printing
the errors found and changing no file, a change whose Intent or Scope holds no
text or an open clarification marker, a feature or hardening change
whose topics check fails, a defect change whose Defect section has an empty
field other than Root cause, and, checked after all of these, a change whose
stakeholder round is still open or whose stakeholder input is not reconciled
(REQ-STK-005).

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard feature draft with covered topics, an Intent and a Scope with text, no marker and no requirement yet | approve intent --evidence "Approve intent (operator, chat 2026-12-03)" | exit 0 · one row with gate "intent" and that evidence · status stays draft · no spec_hash in front matter · the output is "<id>: intent approved; the intent is locked (status stays 'draft')" |
| S2 | happy | a mini hardening draft with covered topics | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row · status stays draft |
| S3 | happy | a standard defect draft whose Defect section fills Symptom, Reproduce, Current behavior, Expected behavior and Violates, Root cause empty, with no Topics section | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row · status stays draft (a defect's topics aren't checked) |
| S4 | state | a standard feature change at clarifying with covered topics | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row · status stays clarifying |
| N1 | validation | the S1 draft | approve intent --evidence "" | exit 1 · the error asks for --evidence · no "intent" row · proposal.md is byte-for-byte unchanged |
| N2 | validation | the S1 draft without its must-never row | approve intent --evidence "ok (operator)" | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" · error "intent approval refused: the interview is not covered" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N3 | validation | the S1 draft whose Scope holds one open clarification marker (the question "guests too?") | approve intent --evidence "ok (operator)" | exit 1 · error "intent approval refused: 1 open question(s) in the intent must be answered first" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N4 | validation | the S1 draft whose Intent holds only the template comment | approve intent --evidence "ok (operator)" | exit 1 · error "intent approval refused: the Intent section is empty" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N8 | validation | the S1 draft whose Scope holds only the template comment | approve intent --evidence "ok (operator)" | exit 1 · error "intent approval refused: the Scope section is empty" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N5 | validation | the S3 defect draft with Expected behavior empty | approve intent --evidence "ok (operator)" | exit 1 · the output has "Defect: 'Expected behavior' is empty" · error "intent approval refused: the Defect section is incomplete" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N6 | state | a standard change at spec-approved | approve intent --evidence "ok (operator)" | exit 1 · error "change is 'spec-approved': intent approval applies to an open change (draft or clarifying)" · no "intent" row · status stays spec-approved |
| N7 | state | the S1 change after its intent approval | approve intent --evidence "again (operator)" | exit 1 · error "the intent is already approved: change it through an amendment (sdd amend)" · still one "intent" row |
| N9 | state | the S1 draft with a stored return from finance, its round closed, and no ## Stakeholder input section | approve intent --evidence "ok (operator)" | exit 1 · error "intent approval refused: the stakeholder input is not reconciled" (REQ-STK-005) · no "intent" row · proposal.md is byte-for-byte unchanged |
| B1 | boundary | the S1 draft with requirements whose spec-delta.md holds one open clarification marker, none in Intent or Scope | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row (a marker outside the intent still blocks the spec gate, not this one) |
| B2 | boundary | the S1 draft with an extra Topics row "budget" | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row (an unknown topic is a warning, as in check) |

- N/A dependency: it reads and writes only the change's own files, as the other approvals do
- N/A access: sdd.py runs locally with no users or roles; that the evidence is the operator's own words is governed by the agent rules

### REQ-APR-009 The approved intent is locked until an amendment is approved
If an open change (draft or clarifying) holds an "intent" row and its Intent,
Defect (its Root cause line excepted), Scope, Topics, Terms or Stakeholder
input differ from their text at the last intent or amend approval, compared
as the spec lock compares (comments ignored, whitespace normalized; a missing
Topics, Terms or Stakeholder input section adds nothing, so a change with no
Stakeholder input section keeps the fingerprint it had before this version),
then sdd.py shall report in `check`, and so in every gate that runs it, "the
spec changed since it was approved (the approved intent: Intent, Defect,
Scope, Topics, Terms or Stakeholder input): log it under ## Amendments and
get the operator's approval (sdd amend)", and `approve amend` shall accept
that open change, with its usual checks, and lock its intent again with the
status unchanged; once the spec gate locks the spec, the spec lock alone
covers these sections.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the REQ-APR-008.S1 change after its intent approval, then requirements added to spec-delta.md and design.md edited | check --stage spec | no "the spec changed since it was approved" error (Requirements and Known gaps stay free until the spec gate) |
| S2 | happy | the S1 change with one Scope line edited and the entry "- A1 2026-12-03: scope narrowed → one Out line added" under ## Amendments | approve amend --evidence "Approve amendment (operator, chat)" | exit 0 · one "amend" row · status stays draft · check then shows no "the spec changed since it was approved" error |
| S3 | happy | the S2 change after its amendment, ready for spec approval | approve spec --evidence "ok (operator)" | exit 0 · status spec-approved · Approvals hold "intent", "amend", then "spec" |
| N1 | state | the S1 change with one word of its Intent changed | check | exit 1 · the "(the approved intent: …)" lock error · no file changed |
| N2 | state | the S1 change with the answer of its "why" topic edited | check | exit 1 · the same error · no file changed |
| N3 | state | the S1 change with a Terms row added | check | exit 1 · the same error · no file changed |
| N4 | state | the N1 change | approve spec --evidence "ok (operator)" | exit 1 · the output has the lock error · error "spec approval refused: fix the check errors first" · status stays draft · no spec row |
| N5 | state | the N1 change with no new Amendments entry | approve amend --evidence "ok (operator)" | exit 1 · error "log the amendment first under ## Amendments: '- A<n> <date>: <reason> → <what changed>'" · no "amend" row · check still shows the lock error |
| N6 | state | the S1 change, its intent unedited | approve amend --evidence "ok (operator)" | exit 1 · error "nothing to amend: the spec hasn't changed since it was last approved" · no "amend" row |
| N7 | state | a standard draft with no "intent" row, its Scope edited and an Amendments entry logged | approve amend --evidence "ok (operator)" | exit 1 · error "change is 'draft': amendments apply to an approved, unfinished change" (unchanged behavior) · no "amend" row |
| N8 | state | the REQ-APR-008.S3 defect change after its intent approval, its Symptom edited | check | exit 1 · the lock error · no file changed |
| N9 | state | the REQ-APR-008.S2 mini change after its intent approval, its Intent edited | check | exit 1 · the lock error · no file changed |
| N10 | state | the REQ-STK-004.S1 change, its round closed, after its intent approval, then the finance.P2 disposition changed to "decided: guests may pay cash" | check | exit 1 · the "(the approved intent: Intent, Defect, Scope, Topics, Terms or Stakeholder input)" lock error · no file changed |
| N11 | state | the REQ-STK-004.S1 change, its round closed, after its intent approval, then the support.P1 disposition changed from "drift: 0051-gift-cards" to "merged" | check | exit 1 · the same lock error · no file changed |
| B1 | boundary | the REQ-APR-008.S3 defect change after its intent approval, its Root cause filled in | check | no lock error |
| B2 | boundary | the S1 change with one Scope line re-wrapped and an HTML comment added to its Intent | check | no lock error |
| B3 | boundary | the S1 change after approve spec, then one Scope line edited | check | exit 1 · exactly one "the spec changed since it was approved" error, the spec lock's "(Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input)" one |
| B4 | boundary | the N1 change with the edit undone exactly | check | no lock error |
| B5 | boundary | a change whose intent_hash was written by 1.6.0, with no Stakeholder input section | check | no lock error |

- N/A validation: check takes no new input, and amend's evidence check is unchanged
- N/A dependency: only the change's own files are read; no other component is called
- N/A access: sdd.py runs locally with no users or roles; that only the operator approves an amendment is governed by the agent rules
