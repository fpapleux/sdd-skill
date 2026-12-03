<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

A change "run in ultra" is one whose Approvals table holds a spec or plan row
marked ultra: a row whose Gate cell, trimmed of spaces, equals "spec (ultra)" or
"plan (ultra)" exactly, as the unmarked gates match exactly today. In these scenarios, "ready for
spec approval" and "ready for plan approval" mean a change that the unmarked
approval accepts today, and "verify-ready" means a change at verifying whose
verify check is OK, with no open defect and a latest "Verdict: PASS". An
"intent" row is an Approvals row whose Gate cell, trimmed of spaces, equals
"intent" exactly. "Covered topics" means Topics that pass the topics check of
REQ-PRP-001. Every change given to `approve spec --ultra` or `approve plan
--ultra` below holds an "intent" row unless its scenario says otherwise.

### REQ-APR-005 Spec and plan approvals can be marked ultra
When the operator approves the spec or the plan with `--ultra`, the evidence
quoting the operator's intent approval, sdd.py shall refuse it, right after the
gate's size and status checks and before every later check, unless the change
holds an "intent" row, then apply every check of the unmarked approval, record the approval row with the gate "spec (ultra)" or
"plan (ultra)" and that evidence, and move and lock the change as the unmarked
approval does; the marked row counts as that gate's approval wherever one is
required, and only a Gate cell equal to "spec (ultra)" or "plan (ultra)" exactly
is marked.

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
whose topics check fails, and a defect change whose Defect section has an empty
field other than Root cause.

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
| B1 | boundary | the S1 draft with requirements whose spec-delta.md holds one open clarification marker, none in Intent or Scope | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row (a marker outside the intent still blocks the spec gate, not this one) |
| B2 | boundary | the S1 draft with an extra Topics row "budget" | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row (an unknown topic is a warning, as in check) |

- N/A dependency: it reads and writes only the change's own files, as the other approvals do
- N/A access: sdd.py runs locally with no users or roles; that the evidence is the operator's own words is governed by the agent rules

### REQ-APR-009 The approved intent is locked until an amendment is approved
If an open change (draft or clarifying) holds an "intent" row and its Intent,
Defect (its Root cause line excepted), Scope, Topics or Terms differ from their
text at the last intent or amend approval, compared as the spec lock compares
(comments ignored, whitespace normalized), then sdd.py shall report in `check`,
and so in every gate that runs it, "the spec changed since it was approved (the
approved intent: Intent, Defect, Scope, Topics or Terms): log it under ##
Amendments and get the operator's approval (sdd amend)", and `approve amend`
shall accept that open change, with its usual checks, and lock its intent again
with the status unchanged; once the spec gate locks the spec, the spec lock
alone covers these sections.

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
| B1 | boundary | the REQ-APR-008.S3 defect change after its intent approval, its Root cause filled in | check | no lock error |
| B2 | boundary | the S1 change with one Scope line re-wrapped and an HTML comment added to its Intent | check | no lock error |
| B3 | boundary | the S1 change after approve spec, then one Scope line edited | check | exit 1 · exactly one "the spec changed since it was approved" error, the spec lock's "(Intent, Defect, Scope, Requirements, Known gaps, Topics or Terms)" one |
| B4 | boundary | the N1 change with the edit undone exactly | check | no lock error |

- N/A validation: check takes no new input, and amend's evidence check is unchanged
- N/A dependency: only the change's own files are read; no other component is called
- N/A access: sdd.py runs locally with no users or roles; that only the operator approves an amendment is governed by the agent rules

### REQ-DEF-007 [MODIFIED] A blocking defect refuses the verify gates
When `sdd.py approve results` (standard, or a mini change run in ultra as REQ-APR-007 allows), `sdd.py advance verified` (from verifying or back from blocked) or `sdd.py archive` is run on a change that has a blocking defect, a row of a valid specs/defects.md whose Change cell is the change's ID and which is open, critical or major, and undecided or decided fix-now, sdd.py shall exit 1, print for each blocking defect, in the log's order, `D<n> (<severity>, <decision>) is open: close it, or decide later or wont-fix, first`, and change no file; this is the only refusal shown, checked right after the gate's argument, size, run-in-ultra and status checks and before the verify check, the verdict and archive's destination check; a minor or closed defect, one decided later or wont-fix, and one whose Change cell names another change never block, and no other approve or advance is refused because of the defects.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard change 0007-x in verifying, verify check OK, "Verdict: PASS", a log with D1 open, critical, later and D2 open, major, wont-fix, both of 0007-x | approve results | exit 0 · status verified · one results row · specs/defects.md is byte-for-byte unchanged |
| S2 | happy | a mini change 0007-x in verifying, verify check OK, "Verdict: PASS", a log with D1 closed, critical, fix-now, of 0007-x | advance verified | exit 0 · status verified (a closed defect never blocks) |
| S3 | happy | a verified mini change 0007-x and the S1 log | archive | exit 0 · the change is in specs/archive/0007-x |
| N1 | state | the S1 change and a log with D1 open, critical, fix-now, of 0007-x | approve results | exit 1 · the output has "D1 (critical, fix-now) is open: close it, or decide later or wont-fix, first" · status stays verifying · no results row · specs/defects.md is byte-for-byte unchanged |
| N2 | state | the S2 change and a log with D1 open, major, undecided, of 0007-x | advance verified | exit 1 · the output has "D1 (major, undecided) is open: close it, or decide later or wont-fix, first" · status stays verifying · spec.md is byte-for-byte unchanged |
| N3 | state | a verified mini change 0007-x and a log with D1, added after verified, open, critical, undecided, of 0007-x | archive | exit 1 · the output has "D1 (critical, undecided) is open: …" · status stays verified · the change stays in specs/changes · spec.md is byte-for-byte unchanged · no capability spec is written · specs/defects.md is byte-for-byte unchanged |
| N4 | state | a verified standard change 0007-x whose verify check fails (its test file no longer names a scenario) and a log with D1 open, critical, fix-now, D2 open, minor, undecided and D3 open, major, fix-now, all of 0007-x | archive | exit 1 · the output is only the D1 and D3 lines: D1, then "D3 (major, fix-now) is open: …" (no "verify check fails") · it doesn't name D2 · status stays verified · the change stays in specs/changes · spec.md is byte-for-byte unchanged · no capability spec is written · specs/defects.md is byte-for-byte unchanged |
| N5 | state | the N1 setup, then defect decide D1 later --evidence "After the demo" | approve results | exit 0 · status verified (deciding later clears the block) |
| N6 | state | the N1 setup, with T1 left unticked (the verify check fails) and the latest line "Verdict: GAPS — F1" | approve results | exit 1 · the output is only the D1 refusal "D1 (critical, fix-now) is open: …" (no "verify check fails", no "GAPS") · status stays verifying · no results row |
| N7 | state | a mini change 0007-x blocked from verified (blocked_from: verified), with T1 left unticked (the verify check fails), the latest line "Verdict: GAPS — F1", a log with D1 open, critical, undecided, of 0007-x | advance verified | exit 1 · the output is only the D1 refusal "D1 (critical, undecided) is open: …" (no "verify check fails", no "GAPS") · status stays blocked · spec.md is byte-for-byte unchanged |
| N8 | state | a mini change 0007-x run in ultra (row "plan (ultra)"), in verifying, verify check OK, "Verdict: PASS", a log with D1 open, critical, fix-now, of 0007-x | approve results --evidence "ok (operator)" | exit 1 · the output is only "D1 (critical, fix-now) is open: close it, or decide later or wont-fix, first" · status stays verifying · no results row · spec.md and specs/defects.md are byte-for-byte unchanged |
| N9 | state | a mini change 0007-x run in ultra (row "plan (ultra)"), in verifying, verify check OK, "Verdict: PASS", a log with D1 open, critical, fix-now, of 0007-x | advance verified | exit 1 · the output is only the "this change ran in ultra: …" error, no D1 line · status stays verifying · spec.md and specs/defects.md are byte-for-byte unchanged |
| B1 | boundary | the S2 change and no specs/defects.md | advance verified | exit 0 · status verified · no specs/defects.md is created |
| B2 | boundary | the S1 change and a log with D1 open, minor, undecided and D2 open, minor, fix-now, both of 0007-x | approve results | exit 0 · status verified (minor never blocks) |
| B3 | boundary | the S1 change and a log with D1 open, critical, fix-now, of 0008-y | approve results | exit 0 · status verified (another change's defect doesn't block) |
| B4 | boundary | a mini draft 0007-x ready for plan approval and a log with D1 open, critical, undecided, of 0007-x | approve plan, then advance implementing | exit 0 each time · status implementing (the plan gate and other moves aren't refused because of defects) |
| B5 | boundary | the N2 setup | advance implementing | exit 0 · status implementing (the way back to fix a defect isn't refused) |

- N/A validation: the gates take no new argument; a log whose rows aren't valid is covered by REQ-DEF-008
- N/A dependency: a missing log is B1; a log that can't be read as rows is covered by REQ-DEF-008
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-013 Every new change starts with an empty execution log
When the operator creates a change, at any size and type, sdd.py shall also
create `execution-log.md` in the change's folder, holding a table header with
the columns Timestamp, Agent model, Effort level, Action and Result and no
entry, and name it in the output; sdd.py shall not read the log in any check,
analysis, lock or gate, and archive shall carry it with the change's folder.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project | new parser --title "Parser" --capability parser=PAR --size standard | exit 0 · the change folder holds execution-log.md with the header row "\| Timestamp \| Agent model \| Effort level \| Action \| Result \|", its separator row and no other row · the output names execution-log.md |
| S2 | happy | an initialized project | new fix --title "Fix" --capability parser=PAR (mini) | exit 0 · the folder holds spec.md and execution-log.md with the same header and no entry · the output names execution-log.md |
| S4 | happy | an initialized project | new crash --title "Crash" --capability parser=PAR --type defect --size standard | exit 0 · the folder holds execution-log.md with the same header and no entry · proposal.md has its ## Defect section as today |
| S3 | happy | a verified standard change whose execution-log.md holds 12 entries | archive | exit 0 · specs/archive/<id>/execution-log.md holds the same 12 entries byte-for-byte |
| N1 | state | an otherwise clean standard change at spec-approved, its spec unedited since approval, whose execution-log.md gained 3 rows after approval | check | exit 0 · no amendment is reported · next prints no amend step |
| N2 | validation | a standard draft, otherwise clean, whose execution-log.md holds a row with 2 cells and the text "Verdict: GAPS" | check --stage spec | exit 0 · no line mentions execution-log.md · no file changed |
| N3 | dependency | a verifying standard change, verify-ready, whose execution-log.md was deleted | approve results --evidence "ok (operator)" | exit 0 · status verified · no file is created for the log |
| N4 | validation | an initialized project | new "Bad Slug" --title "x" --capability parser=PAR | exit 1 · the slug error as today · no change folder · no execution-log.md |
| B1 | boundary | a project with change 0040 created before this version, with no execution-log.md | check | exit 0 · no line mentions the log · no file is created |

- N/A access: sdd.py runs locally with no users or roles; who writes log entries is governed by the agent rules

### REQ-ORC-014 The agent rules written by init say to replan and ask for help after 5 analyses
When the operator initializes a project, or refreshes it with `init --force`,
sdd.py shall write in the SDD section of AGENTS.md the rule "When something
breaks: stop, analyze, replan, execute. No blind retries and no brute force
through a defect. After 5 analyses of the same problem, ask the operator for
help. Report every workaround in the findings." in place of the rule "When
something breaks: stop, analyze, think, plan, execute. No blind retries. After
two failed fixes for the same problem, report to the operator.", leaving every
line outside the section unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an empty folder | init --assurance internal | exit 0 · AGENTS.md's SDD section holds the new rule, ending "Report every workaround in the findings." · no line holds "two failed fixes" |
| S2 | state | a project whose AGENTS.md holds "# My project" and the SDD section written by 1.4.0 between its markers | init --force | exit 0 · the section holds the new rule, ending "Report every workaround in the findings.", and not "two failed fixes" · "# My project" and every line outside the markers are unchanged · CLAUDE.md still holds one "@AGENTS.md" line |
| N1 | state | an initialized project whose AGENTS.md holds the 1.4.0 section | init (no --force) | exit 1 · the "already initialized" error as today · AGENTS.md is byte-for-byte unchanged |
| B1 | boundary | an initialized project whose AGENTS.md has no sdd:begin/sdd:end markers and holds the line "After two failed fixes, report" | init --force | exit 0 · the line is kept · one SDD section, holding the new rule, is appended at the end |

- N/A validation: init takes no new input; --assurance is checked as before
- N/A dependency: init writes the same files as before; only the section's text changes
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- Ultra's agent behavior is method text, design work verified by review and a dogfood run under project rule 1, not sdd.py behavior: recognizing an ultra request in any words and never suggesting ultra; running clarify, design, tasks, analyze, implement and verify without the operator; answering the Critic's questions with the recommended option and recording each answer as an assumption and a finding; the single findings report after verification and the disposition discussion; raising a change to the approved intent or scope as a finding instead of amending it (orchestration).
- Writing the execution log, one entry per agent step (every action, decision, test, plan and result) with timestamp, agent model, effort level, action and result, in normal and ultra mode, is method text under project rule 1; sdd.py does not check it (operator's answer) (orchestration).
- The replan rule and "after 5 analyses of the same problem, ask for help; in ultra, pause until the operator can attend" in SKILL.md, the implementer role and the next phase are method text under project rule 1 (orchestration).
- Tier escalation is method text under project rule 1, for design: after every failed analysis of a task, the Implementer moves up one tier (light to mid to strong) until strong, then keeps analyzing on strong up to 5 analyses of the same problem and asks the operator for help (operator's answer to Q1). This replaces "after two failed attempts" in the implementer role, in format.md's tier escalation line and in SKILL.md's Orchestration "Escalation"; sdd.py still only reads a task's tier history (orchestration).
- In ultra, the run pauses at an amend, constitution or design approval as it does after 5 analyses, until the operator decides (Article 3); open defects stay undecided and go into the findings report, and the agent never runs `defect decide` in ultra; this is method text, not sdd.py behavior (orchestration).
- Merging, pushing and tagging are not sdd.py commands: that ultra does none of them before the findings discussion is an agent rule, not enforced (orchestration).
- sdd.py cannot tell who ran a command: an agent can record a spec or plan approval without `--ultra`, or an intent, amend or results approval in the operator's name, and sdd.py doesn't check that the evidence of a spec or plan approval marked ultra quotes the operator's intent approval; approval rows are plain-text records, as for every approval (approvals).
- `next` and `status` don't show that a change runs in ultra: `next` still prints the review gate for a mini change run in ultra, where `advance verified` refuses and points to `approve results`, and its gate lines still say the operator approves the spec and plan; neither names the intent approval step, and `next` does not show an intent edited after its approval at all: it still lists `sdd specify` and the spec gate, while `status` and `check` report the lock error (orchestration).
- Right after the intent approval, before any requirement exists, the intent cannot be amended: `approve amend` runs the full check and refuses on "no requirements yet". An intent fix waits until the first requirement is written (approvals).
- Changes created before this version, 0040 included, have no execution-log.md; the agent creates it when it starts logging (orchestration).
- An ultra request made after a change's last marked gate is not seen by sdd.py, which knows ultra only from a "spec (ultra)" or "plan (ultra)" row: a mini change asked into ultra after its plan gate can still reach verified with `advance verified`. The agent rule still holds the results back until the findings discussion, but nothing enforces it (orchestration).
