<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

### REQ-CHG-001 Every new change gets the same seven files
When the operator creates a change with `sdd.py new`, at any size and type,
sdd.py shall create in the change's folder the uniform files `proposal.md`
(the front matter, Intent, Defect for a defect, Scope, Topics, Open
questions, Amendments and Approvals), `spec.md` (Requirements and Known
gaps, with no front matter), `clarifications.md`, `design.md`, `tasks.md`,
`verification.md` and `execution-log.md`, and no other file, and name the
seven files in that order in its `created` line.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project with no change | new fix --title "Fix" --capability parser=PAR --size mini | exit 0 · specs/changes/0001-fix/ holds exactly proposal.md, spec.md, clarifications.md, design.md, tasks.md, verification.md and execution-log.md · proposal.md's front matter has "size: mini" · spec.md has "## Requirements" and "## Known gaps" and no front matter · the created line names the 7 files in that order |
| S2 | happy | an initialized project with no change | new parser --title "Parser" --capability parser=PAR --size standard | exit 0 · specs/changes/0001-parser/ holds exactly the same 7 file names · no spec-delta.md · proposal.md's front matter has "size: standard" |
| S3 | happy | an initialized project with no change | new crash --title "Crash" --capability parser=PAR --type defect --size mini | exit 0 · the same 7 files · proposal.md has the "## Defect" section · spec.md has no "## Defect" section |
| N1 | validation | an initialized project | new fix --title "Fix" --capability parser=PAR --size full | exit 1 · error "size 'full' is not available yet (available: mini, standard)" · no change folder is created · specs/.sdd/active unchanged |
| N2 | validation | an initialized project | new "Bad Slug" --title "x" --capability parser=PAR | exit 1 · the slug error as today · no change folder · no file created |
| N3 | state | a folder with no specs/constitution.md | new fix --title "Fix" --capability parser=PAR | exit 1 · error "this repository is not initialized: run `sdd init` first" · no specs/changes/ folder is created |
| S4 | state | an initialized project whose active change 0009-x is a draft in the earlier mini layout (spec.md alone) | new fix --title "Fix" --capability parser=PAR | exit 0 · 0010-fix holds the 7 uniform files · the output has the note "0009-x is still 'draft'" · 0009-x's files are byte-for-byte unchanged |
| B1 | boundary | an initialized project | new fix --title "Fix" --capability parser=PAR, with no --size | exit 0 · the change is mini · its folder holds the same 7 file names |
| B2 | boundary | an initialized project | new a --title "A" --capability parser=PAR --size mini, then new b --title "B" --capability parser=PAR --size standard | both exit 0 · 0001-a and 0002-b list the same 7 file names |

- N/A dependency: new writes only the new change's local files and calls nothing else; a failed write behaves as before this change (Known gaps)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-CHG-002 A mini change labels the files whose content differs
When sdd.py writes the uniform files of a mini change (with `new` or
`migrate`), it shall begin `design.md` with the visible label line
`> Mini change: short design notes, with no failure modes or contracts.`
followed by a `## Design notes` section, and put in `proposal.md`, right
after the title line, or after the front matter's closing line when there
is no title line, the visible label line
`> Mini change: one gate, where the plan approval covers the spec and the plan.`;
the other files of a mini change, and every file of a standard change, carry
no label, and check shall not read the labels.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project | new fix --title "Fix" --capability parser=PAR --size mini | exit 0 · design.md's first line is "> Mini change: short design notes, with no failure modes or contracts." · design.md has "## Design notes" with the lines "- Test command:", "- Test one:", "- Test component:" and "- Test report:" · design.md has no "## Failure modes" and no "## Contracts" |
| S2 | happy | an initialized project | new fix --title "Fix" --capability parser=PAR --size mini | exit 0 · the line after proposal.md's "# 0001-fix — Fix" title is "> Mini change: one gate, where the plan approval covers the spec and the plan." · the label is outside any comment |
| S3 | happy | an initialized project | new parser --title "Parser" --capability parser=PAR --size standard | exit 0 · no file of the change has a line starting "> Mini change:" |
| S4 | happy | a change 0009-x in the earlier mini layout | migrate | exit 0 · 0009-x's design.md and proposal.md carry the two labels as in S1 and S2 · spec.md, clarifications.md, tasks.md and verification.md carry none |
| S5 | happy | a change 0009-x in the earlier mini layout whose spec.md has no "# " title line, its first section following the front matter | migrate | exit 0 · the line after the closing "---" of proposal.md's front matter is "> Mini change: one gate, where the plan approval covers the spec and the plan." |
| N1 | validation | a mini draft in the uniform files whose design.md label was deleted and whose proposal.md label was reworded to "> small change" | check --stage spec | no error or warning mentions a label · the result is the same as with both labels |
| N2 | state | a planned mini change in the uniform files, then the label line deleted from proposal.md and design.md | check | no "the spec changed since it was approved" error · status stays planned · no file changed |

- N/A dependency: the labels are fixed text that new and migrate write; nothing else is called
- N/A boundary: each label is one fixed line in a fixed place (S2, S5); there is no count or limit to vary
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-CHG-003 A change in the uniform files is read the same way at every size
While a change's folder holds `proposal.md` and `spec.md` and no
`spec-delta.md`, sdd.py shall read the change, whatever its size, as one
document made of proposal.md, then spec.md, clarifications.md, design.md,
tasks.md and verification.md (a missing one read as empty), take its size,
and with it the gates and steps, from the front matter's `size` only, take
its front matter, Topics, Terms and Stakeholder input from proposal.md,
write its status, locks and approvals to proposal.md and its Critic rounds
to clarifications.md, read a mini change's design from the
`## Design notes` section of design.md, and count the size cap on the
change read as one document, as a standard change is counted today.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a mini feature draft in the uniform files: proposal.md with the front matter and 9 core topics, spec.md with REQ-PAR-001 holding S1 and N1 | status | the change line reports 1 requirements · scenarios: 1 happy, 1 negative, 0 boundary · no file changed |
| S2 | happy | a standard feature draft in the uniform files with the same proposal.md topics and spec.md | status | the same counts as S1 · no file changed |
| S3 | happy | the S1 mini draft, its requirements covered and no round yet | round | exit 0 · "added Round 1" naming clarifications.md · clarifications.md holds Round 1 listing REQ-PAR-001 · status stays draft · proposal.md and spec.md are byte-for-byte unchanged |
| S4 | happy | the S1 mini draft, ready for the plan gate | approve plan --evidence "ok (operator)" | exit 0 · proposal.md has the "plan" row, status planned and spec_hash · spec.md, design.md and tasks.md are byte-for-byte unchanged |
| S5 | happy | a planned mini change in the uniform files whose design.md has "- Test one: `python3 -m unittest {name}`" under "## Design notes" and T1 with test "tests/test_x.py::tests.test_x.T.test_REQ_PAR_001_S1" | test T1 | the first line is "test T1: python3 -m unittest tests.test_x.T.test_REQ_PAR_001_S1" |
| N1 | validation | the S1 mini draft with spec.md deleted | check --stage spec | exit 1 · error "no requirements yet: add at least one '### REQ-<PREFIX>-<NNN> Title' block" · no file is created or changed |
| N2 | state | a planned mini change in the uniform files, then the statement of REQ-PAR-001 in spec.md edited | check | exit 1 · error "the spec changed since it was approved" · status stays planned · no file changed |
| N3 | state | a planned mini change in the uniform files, then a line added to design.md's Design notes and a task added to tasks.md | check | no "the spec changed since it was approved" error · status stays planned · no file changed |
| N4 | state | the S1 mini draft, otherwise ready for the plan gate | approve spec --evidence "ok (operator)" | exit 1 · error "mini changes have a single gate: sdd.py approve plan" · status stays draft · no spec row · proposal.md is byte-for-byte unchanged |
| B1 | boundary | a mini draft in the uniform files with 200 counted lines in the change read as one document | check | no "size cap" warning |
| B2 | boundary | the B1 draft with one more counted line in spec.md (201 in the change read as one document) | check | warning "size cap: 201 lines > 200 for mini; trim, or split into smaller changes" · no file changed |

- N/A dependency: the change is read from its own local files only and nothing else is called; an unreadable file behaves as before this change (Known gaps)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-CHG-004 Changes in the earlier layouts are still read
Where a change's folder is in an earlier layout, either the earlier mini
layout (a `spec.md` that carries the front matter and no `proposal.md`) or
the earlier standard layout (`proposal.md` and `spec-delta.md` with no
`spec.md`), in specs/changes/ or specs/archive/, sdd.py shall read and
write it as it did before this change, `spec.md` being a mini change's main
file and `spec-delta.md` the place of a standard change's Requirements and
Known gaps, and shall create, change or delete no file in specs/archive/
other than the folder that `archive` adds.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the active change is an open mini draft 0009-x in the earlier mini layout, its spec.md holding 2 requirements | status | the change line reports 2 requirements · no file is created or changed in 0009-x |
| S2 | happy | the active change is an open standard draft 0010-y in the earlier standard layout, its spec-delta.md holding 3 requirements | status | the change line reports 3 requirements · no spec.md is created · no file changed |
| S3 | happy | the S1 draft, its requirements covered | round --change 0009-x | exit 0 · Round 1 is appended to 0009-x's spec.md · no clarifications.md is created |
| S4 | happy | a verified mini change 0043-z in the uniform files, and specs/archive/ holding 0001-a (spec.md alone) and 0002-b (proposal.md and spec-delta.md) | archive | exit 0 · specs/archive/0043-z/ holds the 7 uniform files · every file of 0001-a and 0002-b is byte-for-byte unchanged |
| S5 | state | a standard change 0010-y in the earlier standard layout, spec-approved before this version | check --change 0010-y | no "the spec changed since it was approved" error · no file changed |
| N1 | validation | a draft 0011-w whose folder holds proposal.md, spec.md and spec-delta.md | check --change 0011-w | exit 1 · error "the change has both spec.md and spec-delta.md: keep one" · no file changed |
| N2 | state | a planned mini change 0009-x in the earlier mini layout, then a requirement statement in its spec.md edited | check --change 0009-x | exit 1 · error "the spec changed since it was approved" · status stays planned · no file changed |
| B1 | boundary | specs/changes/ whose highest change is 0038-q and specs/archive/ whose highest is 0041-r, in the earlier standard layout | new fix --title "Fix" --capability parser=PAR | exit 0 · the new change is 0042-fix · 0041-r is byte-for-byte unchanged |
| B2 | boundary | a verified standard change 0010-y in the earlier standard layout | archive --change 0010-y | exit 0 · specs/archive/0010-y/ holds the files it had, spec-delta.md included, byte-for-byte except the status line · no spec.md is created |

- N/A dependency: the change is read from its own local files only and nothing else is called; an unreadable file behaves as before this change (Known gaps)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-CHG-005 Migrate moves the open changes to the uniform files without losing text
When the operator runs `sdd.py migrate`, sdd.py shall move every change in
specs/changes/ that is in an earlier layout, whatever its status, in ID
order, to the uniform files: for the earlier mini layout, the front matter, the text
before the first section and every section not named below go to
proposal.md, Requirements and Known gaps to spec.md, Clarifications to
clarifications.md, Design notes to design.md, Tasks and Mutations to
tasks.md and Verification to verification.md, where a section is a line
starting `## ` outside comments and fenced code up to the next one, each
line keeping its bytes and its order, the labels of REQ-CHG-002 being
added and the old spec.md being replaced; for the earlier standard layout,
spec-delta.md becomes spec.md byte for byte; a file of the set the change
lacks is created as `new` writes it for that size, and every other file of
the folder, the changes already in the uniform files, specs/archive/ and the
active change stay as they were; sdd.py shall print one line
`moved <id> to the uniform files` per moved change, then
`moved <n> change(s); specs/archive/ unchanged`; it shall refuse the whole
run before any write when a folder holds both spec.md and spec-delta.md,
when a spec.md with no proposal.md has no front matter, or when an earlier
mini folder already holds clarifications.md, design.md, tasks.md or
verification.md, or when an earlier mini spec.md opens an HTML comment or a
fenced code block that it doesn't close; and it shall write each change as a whole or put it back
as it was, stopping at the first change that can't be written with exit 1
and that error, the changes moved before it staying moved, and no
`moved <n> change(s)` line printed.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a mini draft 0009-x in the earlier mini layout with every section of the mini template filled and no execution-log.md | migrate | exit 0 · 0009-x holds the 7 uniform files · every line of the old spec.md is in exactly one new file, byte for byte and in its order · proposal.md starts with the old front matter · spec.md holds only Requirements and Known gaps · execution-log.md holds the header and no entry · the output has "moved 0009-x to the uniform files" and "moved 1 change(s); specs/archive/ unchanged" |
| S2 | happy | a standard draft 0010-y in the earlier standard layout with execution-log.md | migrate | exit 0 · 0010-y's spec.md holds the bytes its spec-delta.md held · no spec-delta.md · proposal.md, clarifications.md, design.md, tasks.md, verification.md and execution-log.md are byte-for-byte unchanged |
| S3 | happy | specs/changes/ holding 0009-x (earlier mini), 0010-y (earlier standard) and 0043-z (uniform files), specs/archive/ holding 0001-a and 0002-b in the earlier layouts, active change 0010-y | migrate | exit 0 · "moved 2 change(s); specs/archive/ unchanged" · 0043-z and every file under specs/archive/ are byte-for-byte unchanged · specs/.sdd/active still reads 0010-y |
| S4 | state | a planned mini change 0009-x in the earlier mini layout with spec_hash and intent_hash | migrate, then check --change 0009-x | migrate exit 0 · check reports no "the spec changed since it was approved" error · the front matter is byte-for-byte the old one · status stays planned |
| S5 | state | an earlier-layout mini draft 0042-v whose folder also holds solution.md and stakeholders/returns/finance.md recorded in its front matter | migrate, then check --change 0042-v | migrate exit 0 · solution.md and stakeholders/ are byte-for-byte unchanged · check reports no stakeholder return as missing or changed |
| S6 | happy | a standard draft 0010-y in the earlier standard layout with no execution-log.md and no verification.md | migrate | exit 0 · 0010-y's spec.md holds the bytes its spec-delta.md held · no spec-delta.md · verification.md is written as new writes it for a standard change · execution-log.md holds the header and no entry · proposal.md, clarifications.md, design.md and tasks.md are byte-for-byte unchanged |
| N1 | validation | 0009-x in the earlier mini layout and 0011-w whose folder holds proposal.md, spec.md and spec-delta.md | migrate | exit 1 · error "0011-w has both spec.md and spec-delta.md: keep one, then run migrate again" · nothing was moved: every file under specs/changes/ is byte-for-byte unchanged |
| N2 | validation | 0009-x in the earlier mini layout and 0012-u whose only file is a spec.md with no front matter | migrate | exit 1 · error "0012-u: spec.md has no front matter, so it can't be moved" · nothing was moved: every file under specs/changes/ is byte-for-byte unchanged |
| N3 | state | the project right after S1's migrate | migrate | exit 0 · "nothing to move: every change in specs/changes/ has the uniform files" · no file is created or changed |
| N4 | state | a folder with no specs/constitution.md | migrate | exit 1 · error "this repository is not initialized: run `sdd init` first" · no file is created or changed |
| N5 | dependency | 0009-x and 0010-y in the earlier layouts, 0010-y's folder read-only | migrate | exit 1 · error "cannot write specs/changes/0010-y/<file>: 0010-y is left as it was" · 0009-x is moved · every file of 0010-y is byte-for-byte as before and no new file is in its folder · no "moved <n> change(s)" line |
| N6 | validation | 0009-x in the earlier mini layout whose folder also holds design.md | migrate | exit 1 · error "0009-x: design.md already exists, so it can't be moved" · nothing was moved: every file under specs/changes/ is byte-for-byte unchanged |
| N7 | validation | 0009-x in the earlier mini layout and 0013-s in the earlier mini layout whose Requirements section has a line "<!--" with no closing "-->" after it, followed by the Design notes and Tasks sections | migrate | exit 1 · error "0013-s: spec.md has an unclosed comment or code fence, so it can't be moved: close it, then run migrate again" · nothing was moved: every file under specs/changes/ is byte-for-byte unchanged and no new file is created |
| N8 | dependency | 0008-t in the earlier mini layout and 0009-x in the earlier mini layout whose folder also holds a dangling symlink named verification.md, so migrate writes 0009-x's proposal.md, clarifications.md, design.md and tasks.md before it fails | migrate | exit 1 · error "cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was" · 0008-t is moved · the four files written for 0009-x are removed: its folder holds only spec.md, byte-for-byte as before, and the symlink, with no temp file · no "moved <n> change(s)" line |
| B1 | boundary | an initialized project with no change in specs/changes/ | migrate | exit 0 · "nothing to move: every change in specs/changes/ has the uniform files" · no file created |
| B2 | boundary | a mini draft 0009-x in the earlier mini layout with no Clarifications, Mutations or Verification section | migrate | exit 0 · clarifications.md and verification.md are written as new writes them for a mini change · tasks.md holds the old Tasks section only · every line of the old spec.md is in exactly one new file |
| B3 | boundary | a mini draft 0009-x in the earlier mini layout whose Requirements section holds an HTML comment with a line "## Tasks" and a fenced block with a line "## Verification", and which has a section "## Notes" after Verification | migrate | exit 0 · both inner lines stay in spec.md inside the Requirements section · "## Notes" and its text are in proposal.md · every line of the old spec.md is in exactly one new file |
| B4 | boundary | a mini draft 0009-x in the earlier mini layout whose spec.md has CRLF line endings | migrate | exit 0 · each moved line keeps its CRLF ending byte for byte |
| B5 | boundary | an abandoned mini change 0008-t in the earlier mini layout | migrate | exit 0 · 0008-t holds the 7 uniform files · status stays abandoned |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-PRP-001 [MODIFIED] The proposal covers every core topic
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

### REQ-EVD-002 [MODIFIED] The change lists its planned mutations
sdd.py shall read a `## Mutations` section, in tasks.md (in spec.md for a
mini change in the earlier mini layout) and not counted toward the size cap, in which
each entry is a line `- M<n> <scenario> <file>` followed by `  - find:` and
`  - replace:` lines whose text is everything between the line's first and
last backtick, and check shall report as an error an entry with a missing
field, a duplicate ID, a scenario that isn't one of this change's, a file path
that is absolute or leads outside the project, or a replace text equal to its
find text.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a Mutations entry "- M1 REQ-DUR-001.N1 src/dur.py" with "  - find: `return 0`" and "  - replace: `return 1`" | check | exit 0 · no mutation error |
| N1 | validation | entry M1 without a replace line | check | exit 1 · the error names M1 and "replace" · no file is changed |
| N2 | validation | entry M1 naming the scenario REQ-DUR-001.N9, which isn't a scenario of this change | check | exit 1 · the error names M1 and REQ-DUR-001.N9 · no file is changed |
| N3 | validation | entry M1 without a file | check | exit 1 · the error names M1 and "file" · no file is changed |
| N4 | state | two entries with the ID M1 | check | exit 1 · the error says M1 is a duplicate · no file is changed |
| N5 | validation | entry M1 with the file "../x.py" | check | exit 1 · the error names M1 and "../x.py" · no file is changed |
| N6 | validation | entry M1 with the absolute file "/src/dur.py" | check | exit 1 · the error names M1 and "/src/dur.py" · no file is changed |
| N7 | validation | entry M1 with "  - find: return 0", without backticks | check | exit 1 · the error names M1 and "find" · no file is changed |
| B1 | boundary | a change with no Mutations section | check | exit 0 · no mutation error |
| B2 | boundary | entry M1 whose replace text equals its find text | check | exit 1 · the error says M1 changes nothing · no file is changed |
| B3 | boundary | entry M1 with "  - replace: ``", an empty replace | check | exit 0 · no mutation error (the find text is deleted) |
| B4 | boundary | a standard change with a 30-line Mutations section in tasks.md | status | the spec line count is the same as without the section · no file is changed |
| B5 | boundary | a mini change in the uniform files with a 30-line Mutations section in tasks.md holding M1 | check | no mutation error · the spec line count is the same as without the section · no file is changed |

- N/A dependency: only the change's own files are read; whether the named file exists is checked by mutate (REQ-EVD-003)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- status and check don't point out a change still in an earlier layout; the operator runs `sdd.py migrate` after upgrading (changes).
- Migrate moves every change in specs/changes/ at once; one change can't be moved alone (changes).
- A migrate run killed in the middle of a change can leave its folder with proposal.md beside the old spec.md; migrate doesn't repair it (changes).
- Archive moves a change still in an earlier layout as it is, without moving it to the uniform files first (changes).
- The mini labels are guidance for readers: check doesn't require them or read their wording (changes).
- A file that can't be read or written stops `new` or a read with the system's error, as before this change, and a failed `new` can leave a partial folder (changes).
- A section heading that appears twice in a change other than Topics and Terms (for example Requirements in both proposal.md and spec.md) isn't reported; the later one is read (changes).
- An sdd.py of version 1.7.0 or earlier reading a change in the uniform files finds no front matter in spec.md, so it reports the wrong status and check errors and `round` writes into spec.md; the release must be installed everywhere before migrate runs (changes).
- Migrate assumes no other sdd.py run edits the changes while it runs (changes).
- A git merge between a branch in the earlier layouts and a migrated branch can conflict or bring old sections back; this happens outside sdd.py and isn't detected (changes).
