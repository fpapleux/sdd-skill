---
capability: proposal
prefix: PRP
---

# Capability: proposal

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- A topic's source is free text: naming stakeholders comes with change 0033. (0032-propose-interview)

## Change history
- 0032-propose-interview — A formal proposal interview with a full topic set (2026-12-02): added REQ-PRP-001, added REQ-PRP-002
- 0033-stakeholder-input — Stakeholders contribute to a change's intent through one interview file (2026-12-06): modified REQ-PRP-002
- 0043-uniform-change-files — Every change has the same files with the same names, whatever its size (2026-12-09): modified REQ-PRP-001

## Requirements

### REQ-PRP-001 The proposal covers every core topic
While a feature or hardening change is open, check shall read its Topics
table from the change's main file, proposal.md, or spec.md for a mini change
in the earlier mini layout, and report an error for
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
| S5 | happy | a mini feature draft in the uniform files whose proposal.md answers the 9 core topics | check | no topic error |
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
| N15 | validation | a mini draft in the uniform files with the 9 core topics in proposal.md and a second `## Topics` section in spec.md | check | exit 1 · error "the change has two '## Topics' sections" · no file changed |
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

### REQ-PRP-002 Topics, terms and stakeholder input are locked with the spec
When a standard change is spec-approved or a mini change is planned, sdd.py
shall lock its Topics, Terms and Stakeholder input sections with Intent,
Defect, Scope, Requirements and Known gaps, so an edit to any of them is
reported as a spec change since approval; a missing Topics, Terms or
Stakeholder input section adds nothing to the fingerprint (a section with no
text once comments are removed counts as missing), so a change with none of
them keeps the fingerprint it had before this version.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a spec-approved standard change, then its "priority" answer edited | check | exit 1 · error "the spec changed since it was approved" naming Topics and Terms among the locked sections · status unchanged · no file changed |
| S2 | happy | a spec-approved standard change, then the meaning of its term "lexicon" edited | check | exit 1 · the same error · status unchanged · no file changed |
| S4 | happy | a spec-approved standard change with a reconciled Stakeholder input table (its round closed before the intent approval), then its finance.P2 decision edited | check | exit 1 · error "the spec changed since it was approved" naming Stakeholder input among the locked sections · status unchanged · no file changed |
| N1 | state | a planned mini change, then a Topics row added | check | exit 1 · the same error · status stays planned · no file changed |
| N2 | state | a planned mini change with a reconciled Stakeholder input table (its round closed before the intent approval), then one of its rows deleted | check | exit 1 · the same error · status stays planned · no file changed |
| S3 | state | a change whose spec_hash was written by 1.2.1, with no Topics or Terms section | check | no lock error |
| B1 | boundary | a spec-approved change, then spaces added inside a Topics row | check | no lock error |
| B2 | boundary | a change whose spec_hash was written by 1.2.1, then a `## Terms` heading holding only a comment added | check | no lock error |
| B3 | boundary | a spec-approved change whose spec_hash was written by 1.6.0, with no Stakeholder input section | check | no lock error |

- N/A validation: the lock hashes the sections as written; their content is checked by REQ-PRP-001, REQ-LEX-002 and REQ-STK-004
- N/A dependency: the lock reads only the change files that check already loads
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules
