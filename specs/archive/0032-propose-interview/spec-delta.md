<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

<!-- Terms.
- Topics table: a `## Topics` section in proposal.md (standard) or spec.md
  (mini) with the header `| Topic | Answer | Source |`, one row per topic.
  An answer is text, or `N/A: <reason>`. Topic names match ignoring case.
- Core topics (proposal, Open questions): why, outcome, users, today,
  scope, priority, must-never, unknowns, stakeholders. Conditional topics:
  terms, data, systems, constraints, quality, ui, risk, impact.
- Terms table: a `## Terms` section in the same file, header
  `| Term | Meaning | Source |`. Terms match ignoring case.
- Lexicon: `specs/lexicon.md`, a `## Terms` section with the same header.
  It is valid when that table exists, no term is listed twice and every row
  has a term, a meaning and a source that are not placeholders.
- Placeholder: an empty cell, "-", "…", "TBD", "TODO" or a bare "N/A".
- Same meaning: meaning and source equal once runs of spaces are collapsed.
- Open: draft or clarifying, or blocked from one of them.
- Working names, for tests only: "check" = `sdd check --stage spec` unless
  another stage is named. -->

### REQ-PRP-001 The proposal covers every core topic
While a feature or hardening change is open, check shall read its Topics
table from proposal.md (standard) or spec.md (mini) and report an error for
each core topic with no row, for a topic recorded twice, for each row whose
answer is a placeholder, whose N/A reason has fewer than 3 words or whose
source is a placeholder, for a table without the header, and for a second
`## Topics` section in the change, and a warning for a topic that is neither
core nor conditional; approve spec (standard) and approve plan (mini) shall
refuse while any such error remains.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard feature draft whose Topics table answers the 9 core topics, each with source "product owner" | check | no topic error or warning |
| S2 | happy | a mini feature draft with the 9 core topics, "must-never" answered "N/A: nothing can be lost here" | check | no topic error |
| N1 | validation | a standard feature draft whose Topics table has no "stakeholders" row | check | exit 1 · error "topic stakeholders is not covered: answer it or write N/A: <reason>" · no file changed |
| N2 | validation | a standard feature draft with no Topics section | check | exit 1 · error "missing '## Topics' section: record the proposal interview" · no file changed |
| N3 | validation | a draft whose "users" row answers "TBD" | check | exit 1 · error "topic users has no answer" · no file changed |
| N4 | validation | a draft whose "priority" row answers "N/A: not relevant" | check | exit 1 · error "topic priority: N/A needs a reason of at least 3 words" · no file changed |
| N5 | validation | a draft whose "why" row has an empty source | check | exit 1 · error "topic why has no source" · no file changed |
| N6 | validation | a draft with two "outcome" rows | check | exit 1 · error "topic outcome is recorded twice" · no file changed |
| N7 | validation | a draft with the 9 core topics and a row "vision" | check | exit 0 · warning "unknown topic vision" · no file changed |
| N11 | validation | a draft whose Topics table has the header "\| Topic \| Answer \|" | check | exit 1 · error "the Topics table needs the header \| Topic \| Answer \| Source \|" · no file changed |
| N12 | validation | a draft with the 9 core topics and a "risk" row answering "TBD" | check | exit 1 · error "topic risk has no answer" · no file changed |
| N13 | validation | a standard draft with the 9 core topics in proposal.md and a second `## Topics` section in spec-delta.md | check | exit 1 · error "the change has two '## Topics' sections" · no file changed |
| N8 | state | a standard feature draft with no "scope" row, otherwise ready for spec approval | approve spec --evidence "ok" | exit 1 · "spec approval refused" with the scope error · status stays draft · no spec row · no spec_hash |
| N9 | state | a mini feature draft with no "scope" row, otherwise ready for plan approval | approve plan --evidence "ok" | exit 1 · "plan approval refused" with the scope error · status stays draft · no plan row |
| N10 | state | a hardening draft with no Topics section | check | exit 1 · error "missing '## Topics' section: record the proposal interview" · no file changed |
| N14 | state | a feature change blocked from draft, with no Topics section | check | exit 1 · error "missing '## Topics' section: record the proposal interview" · no file changed |
| S3 | state | a defect draft with its Defect record and no Topics section | check | no topic error |
| S4 | state | a standard change spec-approved before this version, with no Topics section | check | no topic error |
| B1 | boundary | a draft whose "priority" row answers "N/A: nothing is scheduled" | check | no topic error |
| B2 | boundary | a draft whose rows are named "Why" and "USERS" | check | both count as core topics · no topic error for them |
| B3 | boundary | a draft with the 9 core topics and no conditional topic | check | no topic error or warning |
| B4 | boundary | a draft with the 9 core topics and the 8 conditional topics, "impact" answered "N/A: nothing existing changes" | check | no topic error or warning |

- N/A dependency: the rule reads only the change file that check already loads
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-PRP-002 Topics and terms are locked with the spec
When a standard change is spec-approved or a mini change is planned, sdd.py
shall lock its Topics and Terms sections with Intent, Defect, Scope,
Requirements and Known gaps, so an edit to either is reported as a spec
change since approval; a missing Topics or Terms section adds nothing to the
fingerprint (a section with no text once comments are removed counts as
missing), so a change with neither keeps the fingerprint it had before this
version.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a spec-approved standard change, then its "priority" answer edited | check | exit 1 · error "the spec changed since it was approved" naming Topics and Terms among the locked sections · status unchanged · no file changed |
| S2 | happy | a spec-approved standard change, then the meaning of its term "lexicon" edited | check | exit 1 · the same error · status unchanged · no file changed |
| N1 | state | a planned mini change, then a Topics row added | check | exit 1 · the same error · status stays planned · no file changed |
| S3 | state | a change whose spec_hash was written by 1.2.1, with no Topics or Terms section | check | no lock error |
| B1 | boundary | a spec-approved change, then spaces added inside a Topics row | check | no lock error |
| B2 | boundary | a change whose spec_hash was written by 1.2.1, then a `## Terms` heading holding only a comment added | check | no lock error |

- N/A validation: the lock hashes the sections as written; their content is checked by REQ-PRP-001 and REQ-LEX-002
- N/A dependency: the lock reads only the change files that check already loads
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-LEX-001 Init creates the lexicon
When the operator initializes a project, sdd.py shall create specs/lexicon.md
holding the lines "# Lexicon", a blank line, "## Terms", "| Term | Meaning |
Source |" and "| --- | --- | --- |" and nothing else, and name it in its
output; init --force shall create it when it is missing and leave an
existing one unchanged. The lexicon is checked before init writes anything.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an empty folder | init --assurance internal | exit 0 · specs/lexicon.md holds exactly those 5 lines · the output names specs/lexicon.md |
| S2 | state | a project initialized by 1.2.1, with no lexicon | init --force | exit 0 · specs/lexicon.md is created · the constitution is unchanged |
| N1 | state | a project whose lexicon holds the term "cart" | init --force | exit 0 · specs/lexicon.md is byte-for-byte unchanged · the output does not say it was created |
| N2 | state | an initialized project with no lexicon | init | exit 1 · error "already initialized (specs/constitution.md exists); use --force to refresh the folders, AGENTS.md/CLAUDE.md and a missing specs/lexicon.md only" · no specs/lexicon.md |
| N3 | dependency | an initialized project where specs/lexicon.md is a folder | init --force | exit 1 · error "specs/lexicon.md is not a file" · no file is written |
| B1 | boundary | a project whose specs/lexicon.md is an empty file | init --force | exit 0 · the file is still empty |

- N/A validation: the lexicon takes no input; init's --assurance is checked as before
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-LEX-002 A change's terms each have a meaning and a source
The check of a change shall read its Terms table from the same file as its
Topics and report an error for a table without the header, a second
`## Terms` section, each row with no term, a placeholder meaning or a
placeholder source, and a term listed twice, named as first written; when
the change has terms and specs/lexicon.md exists but is not a valid lexicon
or can't be read, an error naming the lexicon; and, while the change is
open, a warning for each term whose meaning or source differs from the
lexicon's.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a draft with the term "topic \| one subject the proposal interview covers \| product owner" | check | no term error |
| S2 | happy | a draft with no Terms section | check | no term error |
| N1 | validation | a draft with the term "basket" and an empty meaning | check | exit 1 · error "term basket has no meaning" · no file changed |
| N2 | validation | a draft with the term "basket" and source "TBD" | check | exit 1 · error "term basket has no source" · no file changed |
| N3 | validation | a draft with the terms "Basket" and "basket" | check | exit 1 · error "term Basket is listed twice" · no file changed |
| N4 | validation | a draft with a Terms row whose term cell is empty | check | exit 1 · error "a Terms row has no term" · no file changed |
| N8 | validation | a draft whose Terms table has the header "\| Term \| Definition \| Source \|" | check | exit 1 · error "the Terms table needs the header \| Term \| Meaning \| Source \|" · no file changed |
| N9 | validation | a standard draft with a Terms section in proposal.md and another in spec-delta.md | check | exit 1 · error "the change has two '## Terms' sections" · no file changed |
| N5 | dependency | a draft with a term, and specs/lexicon.md with no Terms table | check | exit 1 · error "specs/lexicon.md is not a valid lexicon: no Terms table" · the lexicon is unchanged |
| N6 | dependency | a draft with a term, and a lexicon row "cart \| a list \| TBD" | check | exit 1 · error "specs/lexicon.md: term cart has no source" · the lexicon is unchanged |
| N10 | dependency | a draft with a term, and a lexicon listing "cart" and "Cart" | check | exit 1 · error "specs/lexicon.md: term cart is listed twice" · the lexicon is unchanged |
| N7 | dependency | a draft with a term, and specs/lexicon.md holding bytes that aren't UTF-8 | check | exit 1 · the error names specs/lexicon.md · no traceback |
| N11 | state | a lexicon row "cart \| a list \| docs/glossary.md", a draft with "cart \| the items a customer will buy \| product owner" | check | exit 0 · warning "term cart changes the lexicon's entry" · no file changed |
| N12 | state | a lexicon row "cart \| a list \| docs/glossary.md", a draft with "cart \| a list \| product owner" | check | exit 0 · warning "term cart changes the lexicon's entry" · no file changed |
| S4 | state | the N11 lexicon, a verified change with that cart row | check --stage verify | no warning about cart |
| S3 | state | a verifying change with the term "basket" and source "TBD" | check --stage verify | exit 1 · error "term basket has no source" · no file changed |
| B1 | boundary | a draft with a term, and no specs/lexicon.md | check | no lexicon error |
| B2 | boundary | a draft with no terms, and specs/lexicon.md with no Terms table | check | no lexicon error |
| B3 | boundary | a lexicon row "cart \| a list \| docs/glossary.md", a draft with "Cart \| a  list \| docs/glossary.md" | check | no warning about cart |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-LEX-003 Archive merges a change's terms into the lexicon
When archive merges a change with terms, sdd.py shall add each term not in
specs/lexicon.md at the end of its Terms table in the change's order,
replace in place the row of a term whose meaning differs, leave a term with
the same meaning as it is, create the lexicon when it is missing, and print
one line "specs/lexicon.md: added <terms>; changed <terms>", the terms of a
part separated by ", " and an empty part left out, naming the terms as the
change writes them; a change with no terms leaves the lexicon as it is, and
never creates one. The invalid lexicon refusal comes from the verify check.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a lexicon with "cart", a verified change with the term "basket" | archive | exit 0 · the lexicon rows are cart, then basket · the output has "specs/lexicon.md: added basket" |
| S2 | happy | a lexicon with the rows "cart \| a list \| docs/glossary.md" then "tax \| a levy \| docs/glossary.md", a verified change with "Cart \| the items a customer will buy \| product owner" | archive | exit 0 · one cart row, holding the change's row at the old row's position, before tax · the output has "specs/lexicon.md: changed Cart" |
| S5 | happy | that lexicon, a verified change with "basket" and the S2 "Cart" row | archive | exit 0 · the output has "specs/lexicon.md: added basket; changed Cart" |
| S3 | happy | a lexicon with "cart", a verified change with the same "cart" row | archive | exit 0 · the lexicon is byte-for-byte unchanged · the output names no term |
| S4 | state | no specs/lexicon.md, a verified change with the term "basket" | archive | exit 0 · specs/lexicon.md holds the 5 lines init writes, then the basket row |
| N1 | dependency | specs/lexicon.md with no Terms table, a verified change with a term | archive | exit 1 · "archive refused: the verify check fails" with "specs/lexicon.md is not a valid lexicon: no Terms table" · the change folder is not moved · specs/capabilities/ and the lexicon are unchanged |
| B1 | boundary | a lexicon with "cart", a verified change with no terms | archive | exit 0 · the lexicon is byte-for-byte unchanged · no lexicon line in the output |
| B2 | boundary | an empty Terms table, a verified change with the terms "a", "b", "c" | archive | exit 0 · the lexicon rows are a, b, c in that order · the output has "specs/lexicon.md: added a, b, c" |
| B3 | boundary | a lexicon row "cart \| a list \| docs/glossary.md", a verified change with "Cart \| a  list \| docs/glossary.md" | archive | exit 0 · the lexicon is byte-for-byte unchanged · the output names no term |
| B4 | boundary | a lexicon with an intro paragraph, the Terms table, then a "## Notes" section, and a verified change with "basket" | archive | exit 0 · basket is the last row of the Terms table · every other line is unchanged |
| B5 | boundary | no specs/lexicon.md, a verified change with no terms | archive | exit 0 · no specs/lexicon.md |

- N/A validation: covered by REQ-LEX-002, which archive's verify check runs first
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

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

### REQ-ORC-004 [MODIFIED] Next lists the steps to the next gate
When the operator runs `sdd.py next`, sdd.py shall print the remaining steps of the active change, or of the one `--change` names, in order, one `<n>. sdd <phase>` line each (the propose step of REQ-ORC-005 adds `: finish the interview (missing: <topics>)`), up to the next operator gate, then a `gate:` line naming it, and exit 0 without changing any file; `sdd clarify` is a step, at draft or clarifying (standard) or draft (mini), while a Critic round is required at the change's size and level and the latest round hasn't audited every requirement, or while any finding, question or clarification marker (the bracketed NEEDS CLARIFICATION tag) is open (at any level); a mini change stops after `sdd verify`, and at verified or verifying with a PASS verdict prints no step and the review gate; a change at verifying with a GAPS or unknown verdict prints no step and a gate for the operator's decision; a pending amendment prints `1. sdd amend` and its gate line while no new Amendments entry is logged, and only its gate line once one is; and a change prints only the first of these that applies, with no gate line unless it is the amendment's: abandoned, a changed constitution, a pending amendment, blocked; a status that is not one of the change's size's statuses is an error with exit 1.

A feature draft in these scenarios covers every core topic unless it says
otherwise.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a clean standard draft at production with requirements, every core topic covered and no Critic round | next | "1. sdd clarify" · "gate: the operator approves the spec (sdd approve spec)" · exit 0 |
| S2 | happy | a standard change at spec-approved | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · "gate: the operator approves the plan (sdd approve plan)" |
| S3 | happy | a clean standard change at designed with tasks | next | "1. sdd analyze" · the plan gate line |
| S4 | happy | a standard change at planned with 2 of 5 tasks ticked | next | "1. sdd implement" · "2. sdd verify" · "gate: the operator approves the results (sdd approve results)" |
| S5 | happy | a standard change at verified | next | "1. sdd archive" · "gate: none" |
| S6 | happy | a mini change at planned | next | "1. sdd implement" · "2. sdd verify" · "gate: the operator reviews the verification, then sdd archive" |
| S7 | happy | a standard change at verifying with no verdict | next | "1. sdd verify" · the results gate line |
| S8 | happy | a standard change at verifying whose latest verdict is PASS | next | no step line · the results gate line |
| S9 | happy | a clean mini draft at production with every core topic covered, tasks and a complete Critic round | next | no step line · the plan gate line |
| S10 | happy | a standard change at clarifying whose round has "?" verdicts | next | "1. sdd clarify" · the spec gate line |
| S11 | happy | a mini change at verified | next | no step line · "gate: the operator reviews the verification, then sdd archive" |
| S12 | happy | a mini change at verifying with a PASS verdict | next | the same as S11 |
| S13 | happy | a standard or mini change at verifying whose latest verdict is GAPS | next | no step line · "gate: the operator decides on the gaps (amend or accept), then sdd verify" |
| N1 | state | a change at status blocked | next | exit 0 · exactly "blocked: resolve the blocker, then sdd status" · no gate line · no file is changed |
| N2 | state | an abandoned change, targeted with --change | next | exit 0 · exactly "nothing to run: the change is abandoned" · no gate line · no file is changed |
| N3 | state | an approved spec edited since approval, with no new Amendments entry | next | exit 0 · "1. sdd amend" · "gate: the operator approves the amendment (sdd approve amend)" · no file is changed |
| N11 | state | the same edit, with its Amendments entry logged | next | exit 0 · exactly "gate: the operator approves the amendment (sdd approve amend)" · no step line · no file is changed |
| N12 | state | a blocked change whose constitution changed since approval | next | exit 0 · exactly the constitution line · no file is changed |
| N13 | state | a blocked change whose approved spec was edited since approval, with no new Amendments entry | next | "1. sdd amend" · the amendment gate line · no file is changed |
| N14 | state | an abandoned change whose constitution changed | next | exit 0 · exactly "nothing to run: the change is abandoned" · no file is changed |
| N15 | validation | a change whose front-matter status is "drafty" | next | exit 1 · the error says it cannot list steps because the status "drafty" is unknown · no file is changed |
| N4 | state | no active change | next | exit 1 · the error says there is no active change · no file is changed |
| N5 | state | a repository without specs/ | next | exit 1 · the error says SDD is not initialized · no file is created |
| N6 | validation | no change 9999-none, or an archived change's ID | next --change 9999-none | exit 1 · the error names the ID · no file is changed |
| N7 | state | a standard draft at production whose latest round audits every requirement, with one unanswered question that no finding waits on | next | "1. sdd clarify" · the spec gate line |
| N8 | state | a change whose constitution changed since approval | next | exit 0 · exactly "the constitution changed since approval: review it, then sdd approve (constitution)" · no step line · no gate line · no file is changed |
| N9 | state | a standard change at planned with a requirement added by an amendment, after a round that predates it | next | "1. sdd implement" and the later steps · no "sdd clarify" line · no file is changed |
| N10 | state | a standard draft at prototype with an open clarification marker | next | "1. sdd clarify" · the spec gate line · no file is changed |
| B1 | boundary | a standard change at implementing with all tasks ticked | next | "1. sdd verify" · the results gate line |
| B2 | boundary | a clean standard draft at prototype with requirements and every core topic covered | next | no "sdd clarify" line · the spec gate line |
| B3 | boundary | a clean standard draft at production, every core topic covered, whose latest Critic round covers every requirement with no open finding or question | next | no "sdd clarify" line · the spec gate line |

- N/A dependency: only local files in the repository are read; no program or service is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-ORC-005 [MODIFIED] Next puts the step that fixes a problem first
While a draft or clarifying change that REQ-PRP-001 checks has an
uncovered core topic (no row, a placeholder answer or source, or an N/A
reason under 3 words), `sdd.py next` shall list "sdd propose: finish the
interview (missing: <topics>)" first, naming each uncovered core topic in
core order, all 9 when the Topics section is missing or lacks its header;
while a draft or clarifying change has no requirements or another spec error
(one that `check --stage spec` reports outside the Clarifications section,
a duplicate topic row or a second Topics section included, the missing
header not), it shall list
`sdd specify` next; while a mini draft or a standard change at designed has no tasks or a plan error (one that only the plan stage adds, other than a REQ-ANL-002 to REQ-ANL-005 error), it shall list `sdd tasks`, and at designed, while check or analyze reports an error from REQ-ANL-002 to REQ-ANL-005, `sdd design` before it; each is followed by the steps a clean change has, and a warning never adds a step.

A feature draft in these scenarios covers every core topic unless it says
otherwise.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a standard draft at production with no requirements | next | "1. sdd specify" · "2. sdd clarify" · the spec gate line |
| S2 | happy | a standard change at designed with no tasks | next | "1. sdd tasks" · "2. sdd analyze" · the plan gate line |
| S3 | happy | a standard change at designed, with tasks and a design-trace error from analyze | next | "1. sdd design" · "2. sdd analyze" · the plan gate line |
| S4 | happy | a mini draft at production with no requirements | next | "1. sdd specify" · "2. sdd tasks" · "3. sdd clarify" · the plan gate line |
| N1 | validation | a standard draft with a missing-coverage check error and a complete round | next | "1. sdd specify" · the spec gate line · no file is changed |
| N2 | validation | a mini draft with requirements, no tasks, a complete round | next | "1. sdd tasks" · the plan gate line · no file is changed |
| N3 | state | a standard change at designed with a design-trace error and no tasks | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · the plan gate line |
| N4 | state | a standard change at planned with a check error | next | "1. sdd implement" and the later steps, with no fixing step · no file is changed |
| N5 | validation | a standard draft whose round has "?" verdicts and no other error | next | "1. sdd clarify" with no "sdd specify" line · the spec gate line · no file is changed |
| N6 | validation | a standard change at designed with tasks and a contract error from REQ-ANL-005 | next | "1. sdd design" · "2. sdd analyze" · the plan gate line · no "sdd tasks" line · no file is changed |
| N7 | validation | a mini draft at production with tasks, a complete round and a "no task plans this scenario" error | next | "1. sdd tasks" · the plan gate line · no "sdd specify" line · no file is changed |
| N8 | state | a standard change at designed whose tasks omit one scenario, so that check --stage plan reports "no task plans this scenario" | next | "1. sdd tasks" · "2. sdd analyze" · the plan gate line · no file is changed |
| B1 | boundary | a standard change at designed with tasks and only warnings | next | "1. sdd analyze" · the plan gate line (no fixing step) |
| B2 | boundary | a standard change at designed with tasks and a failure-mode error from analyze | next | "1. sdd design" · "2. sdd analyze" · the plan gate line |
| S5 | happy | a standard feature draft at production with requirements, no Critic round, and no "why", "outcome" or "stakeholders" row | next | exit 0 · "1. sdd propose: finish the interview (missing: why, outcome, stakeholders)" · "2. sdd clarify" · the spec gate line · no file changed |
| S6 | happy | a mini feature draft with no Topics section, no requirements and no tasks | next | "1. sdd propose: finish the interview (missing: why, outcome, users, today, scope, priority, must-never, unknowns, stakeholders)" · "2. sdd specify" · "3. sdd tasks" · "4. sdd clarify" · the plan gate line |
| N9 | validation | a standard draft whose "users" row answers "TBD" and "priority" row "N/A: later" | next | "1. sdd propose: finish the interview (missing: users, priority)" · no file changed |
| N10 | validation | the S5 draft, also with a requirement missing a required category | next | "1. sdd propose: …" · "2. sdd specify" · no file changed |
| N11 | validation | a draft whose Topics table has the header "\| Topic \| Answer \|" | next | "1. sdd propose: …" naming all 9 core topics · no "sdd specify" line · no file changed |
| N12 | validation | a draft covering every core topic with two "outcome" rows | next | "1. sdd specify" · no propose line · no file changed |
| N13 | state | a defect draft with no Topics section | next | no propose line · the steps as before · no file changed |
| N14 | state | a standard change at spec-approved with no Topics section | next | "1. sdd design" · "2. sdd tasks" · "3. sdd analyze" · no propose line |
| N15 | state | the S5 draft, and a constitution changed since approval | next | exit 0 · exactly the constitution line · no file changed |
| N16 | state | a feature change blocked from draft, with no Topics section | next | exit 0 · exactly "blocked: resolve the blocker, then sdd status" · no file changed |
| B3 | boundary | a draft covering every core topic but "priority" | next | "1. sdd propose: finish the interview (missing: priority)" · no file changed |
| B4 | boundary | a draft whose "why" row has an empty source, every core topic answered, and no other spec error | next | "1. sdd propose: finish the interview (missing: why)" · no "sdd specify" line · no file changed |

- N/A dependency: only local files in the repository are read; no program or service is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- A topic's source is free text: naming stakeholders comes with change 0033 (proposal).
