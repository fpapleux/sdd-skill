---
capability: changes
prefix: CHG
---

# Capability: changes

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- status and check don't point out a change still in an earlier layout; the operator runs `sdd.py migrate` after upgrading. (0043-uniform-change-files)
- Migrate moves every change in specs/changes/ at once; one change can't be moved alone. (0043-uniform-change-files)
- A migrate run killed in the middle of a change can leave its folder with proposal.md beside the old spec.md; migrate doesn't repair it. (0043-uniform-change-files)
- Archive moves a change still in an earlier layout as it is, without moving it to the uniform files first. (0043-uniform-change-files)
- The mini labels are guidance for readers: check doesn't require them or read their wording. (0043-uniform-change-files)
- A file that can't be read or written stops `new` or a read with the system's error, as before this change, and a failed `new` can leave a partial folder. (0043-uniform-change-files)
- A section heading that appears twice in a change other than Topics and Terms (for example Requirements in both proposal.md and spec.md) isn't reported; the later one is read. (0043-uniform-change-files)
- An sdd.py of version 1.7.0 or earlier reading a change in the uniform files finds no front matter in spec.md, so it reports the wrong status and check errors and `round` writes into spec.md; the release must be installed everywhere before migrate runs. (0043-uniform-change-files)
- Migrate assumes no other sdd.py run edits the changes while it runs. (0043-uniform-change-files)
- A git merge between a branch in the earlier layouts and a migrated branch can conflict or bring old sections back; this happens outside sdd.py and isn't detected. (0043-uniform-change-files)

## Change history
- 0043-uniform-change-files — Every change has the same files with the same names, whatever its size (2026-12-09): added REQ-CHG-001, added REQ-CHG-002, added REQ-CHG-003, added REQ-CHG-004, added REQ-CHG-005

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
| N7 | validation | 0009-x in the earlier mini layout and 0013-s in the earlier mini layout whose Requirements section has a line "" after it, followed by the Design notes and Tasks sections | migrate | exit 1 · error "0013-s: spec.md has an unclosed comment or code fence, so it can't be moved: close it, then run migrate again" · nothing was moved: every file under specs/changes/ is byte-for-byte unchanged and no new file is created |
| N8 | dependency | 0008-t in the earlier mini layout and 0009-x in the earlier mini layout whose folder also holds a dangling symlink named verification.md, so migrate writes 0009-x's proposal.md, clarifications.md, design.md and tasks.md before it fails | migrate | exit 1 · error "cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was" · 0008-t is moved · the four files written for 0009-x are removed: its folder holds only spec.md, byte-for-byte as before, and the symlink, with no temp file · no "moved <n> change(s)" line |
| B1 | boundary | an initialized project with no change in specs/changes/ | migrate | exit 0 · "nothing to move: every change in specs/changes/ has the uniform files" · no file created |
| B2 | boundary | a mini draft 0009-x in the earlier mini layout with no Clarifications, Mutations or Verification section | migrate | exit 0 · clarifications.md and verification.md are written as new writes them for a mini change · tasks.md holds the old Tasks section only · every line of the old spec.md is in exactly one new file |
| B3 | boundary | a mini draft 0009-x in the earlier mini layout whose Requirements section holds an HTML comment with a line "## Tasks" and a fenced block with a line "## Verification", and which has a section "## Notes" after Verification | migrate | exit 0 · both inner lines stay in spec.md inside the Requirements section · "## Notes" and its text are in proposal.md · every line of the old spec.md is in exactly one new file |
| B4 | boundary | a mini draft 0009-x in the earlier mini layout whose spec.md has CRLF line endings | migrate | exit 0 · each moved line keeps its CRLF ending byte for byte |
| B5 | boundary | an abandoned mini change 0008-t in the earlier mini layout | migrate | exit 0 · 0008-t holds the 7 uniform files · status stays abandoned |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules
