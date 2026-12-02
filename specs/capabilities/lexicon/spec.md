---
capability: lexicon
prefix: LEX
---

# Capability: lexicon

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->

## Change history
- 0032-propose-interview — A formal proposal interview with a full topic set (2026-12-02): added REQ-LEX-001, added REQ-LEX-002, added REQ-LEX-003

## Requirements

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
