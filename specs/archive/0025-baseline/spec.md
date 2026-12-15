## Requirements
<!-- Spec Author: one block per requirement. Grammar: method/format.md.
A scenario's "baseline draft" covers every core topic, has an "intent" row and
a findings.md with text, unless it says otherwise. "Has a test" means a test
file names the scenario, as the verify stage finds a scenario's test. -->

### REQ-BSL-001 A project with no archived change gets an initial baseline, numbered 0000
When the operator runs `sdd.py baseline <slug> --title "<title>"`, with zero
or more `--capability <name>=<PREFIX>`, in an initialized project whose
specs/archive/ holds no change, sdd.py shall create an initial baseline
numbered 0000, or, when a folder numbered 0000 already exists, numbered as
`new` would number it, holding the seven files `new` writes for a standard
change and a findings report `findings.md` holding only a `# Findings`
heading and an HTML comment, with the front matter `type: feature`,
`size: standard`, `baseline_from: none` (the line that marks a change as a
baseline), the project's assurance level and status `draft`, make it
the active change, print
`created specs/changes/<id>/ (<the eight files>) (initial baseline, size: standard, assurance: <level>)`,
and print, for each other change in specs/changes/ that is neither archived
nor abandoned and adds a requirement,
`note: <change> is still '<status>' and adds requirements; abandon it (sdd.py advance abandoned) if the baseline records them`;
it shall refuse, creating no folder and leaving specs/.sdd/active unchanged,
what `new` refuses (an uninitialized project, a bad slug, a capability or
prefix already used otherwise) and a project holding another baseline that is
neither archived nor abandoned.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project at production with no change folder in specs/changes/ or specs/archive/ | baseline app-baseline --title "App baseline" --capability sessions=SES | exit 0 · specs/changes/0000-app-baseline/ holds exactly proposal.md, spec.md, clarifications.md, design.md, tasks.md, verification.md, execution-log.md and findings.md · findings.md holds only "# Findings" and one HTML comment · the front matter has "type: feature", "size: standard", "baseline_from: none", "assurance: production", "status: draft" and "capabilities: sessions=SES" · specs/.sdd/active reads 0000-app-baseline · the output has "(initial baseline, size: standard, assurance: production)" |
| S2 | happy | the S1 project after 0000-app-baseline was approved and archived | new fix --title "Fix" --capability sessions=SES | exit 0 · the change is 0001-fix |
| S3 | happy | an initialized project with no change folder | new fix --title "Fix" --capability parser=PAR | exit 0 · the change is 0001-fix (new still starts at 0001) · no folder starting "0000-" is created |
| S4 | happy | specs/archive/ empty, specs/changes/ holding a spec-approved feature change 0001-app-spec that adds REQ-SES-001 and a draft feature change 0002-export that adds REQ-EXP-001 | baseline app --title "App" | exit 0 · the change is 0000-app, an initial baseline · the output has "note: 0001-app-spec is still 'spec-approved' and adds requirements; abandon it (sdd.py advance abandoned) if the baseline records them" and the same note for 0002-export at 'draft' · 0001-app-spec and 0002-export are byte-for-byte unchanged |
| N1 | validation | an initialized project with no change folder | baseline "Bad Slug" --title "x" | exit 1 · the slug error `new` gives · no change folder is created · specs/.sdd/active unchanged |
| N3 | state | a folder with no specs/constitution.md | baseline app --title "App" | exit 1 · error "this repository is not initialized: run `sdd init` first" · no specs/changes/ folder is created |
| N4 | state | the S1 project with 0000-app-baseline at draft | baseline again --title "Again" | exit 1 · error "baseline 0000-app-baseline is still open (draft): approve or abandon it first" · no new change folder · specs/.sdd/active still reads 0000-app-baseline |
| B1 | boundary | an initialized project whose only change folder is an abandoned 0000-app-baseline, specs/archive/ empty | baseline second --title "Second" | exit 0 · the change is 0001-second, an initial baseline with "baseline_from: none" · the output has "(initial baseline" · 0000-app-baseline is byte-for-byte unchanged |
| B2 | boundary | an initialized project with no change folder | baseline app --title "App" with no --capability | exit 0 · 0000-app is created · its front matter has an empty "capabilities:" line, filled in as the analysis finds capabilities |
| B3 | boundary | specs/archive/ empty, specs/changes/ holding a draft 0002-docs with no requirement | baseline app --title "App" | exit 0 · the change is 0000-app · no "note:" line names 0002-docs |

- N/A dependency: baseline writes only the new change's local files and calls nothing else; a failed write behaves as it does for `new` (Known gaps)
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-002 A project with an archived change gets a catch-up baseline that lists what changed since
When the operator runs `sdd.py baseline` in a project whose specs/archive/
holds a change, sdd.py shall create a catch-up baseline as REQ-BSL-001 does
(the same files, notes and refusals), numbered as `new` would number it,
record in its front matter `baseline_from: <id>`, the archived change with
the highest number, and `baseline_commit: <hash>`, the full hash of the most
recent commit that added a file under specs/archive/<id>/, print
`catch-up baseline: covers what changed since <id> (commit <first 12 characters of the hash>)`,
then `changed since <id>: <n> file(s)` and each file outside specs/ that was
added, changed or deleted between that commit and the working tree
(untracked files included, git-ignored files excluded) on its own line,
indented by two spaces, in sorted order; when there is no such commit (no
git repository, no git program, or the folder was never committed), it
shall record `baseline_commit: none`, list no file, and print
`no git history for <id>: the agent compares the whole code with the living spec`,
creating the baseline all the same.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a git repository whose specs/archive/ holds 0001-a and 0046-ui-theme-editor, the latter's files added by commit C, specs/changes/ holding a draft 0047-x, and since C src/app.py edited and src/new.py added, untracked | baseline catch-up --title "Catch-up" | exit 0 · the change is 0048-catch-up · its front matter has "type: feature", "baseline_from: 0046-ui-theme-editor" and "baseline_commit: " followed by C's full hash · the output has "catch-up baseline: covers what changed since 0046-ui-theme-editor (commit <first 12 characters of C>)", "changed since 0046-ui-theme-editor: 2 file(s)", "  src/app.py" then "  src/new.py" · 0047-x is byte-for-byte unchanged |
| B1 | boundary | a git repository whose specs/archive/ holds only the initial baseline 0000-app-baseline, committed | baseline catch-up --title "Catch-up" | exit 0 · the change is 0001-catch-up · "baseline_from: 0000-app-baseline" · the output has "catch-up baseline: covers what changed since 0000-app-baseline" |
| B2 | boundary | the S1 repository whose specs/changes/ highest change is a draft 0050-y | baseline catch-up --title "Catch-up" | exit 0 · the change is 0051-catch-up · "baseline_from: 0046-ui-theme-editor" (the open 0050-y is not a recorded change) |
| B3 | boundary | the S1 repository with no file outside specs/ changed since C, and specs/capabilities/x/spec.md edited | baseline catch-up --title "Catch-up" | exit 0 · the output has "changed since 0046-ui-theme-editor: 0 file(s)" and no indented file line · no path under specs/ is listed |
| B4 | boundary | the S1 repository where, since C, src/old.py was deleted and build/out.js, git-ignored, was written | baseline catch-up --title "Catch-up" | exit 0 · "  src/old.py" is listed · build/out.js is not listed |
| N1 | state | an open catch-up baseline 0048-catch-up at clarifying | baseline again --title "Again" | exit 1 · error "baseline 0048-catch-up is still open (clarifying): approve or abandon it first" · no new change folder · no file changed |
| N2 | dependency | the S1 project in a folder that is not a git repository | baseline catch-up --title "Catch-up" | exit 0 · the change is 0048-catch-up with "baseline_from: 0046-ui-theme-editor" and "baseline_commit: none" · the output has "no git history for 0046-ui-theme-editor: the agent compares the whole code with the living spec" · no "changed since" line |
| N3 | dependency | the S1 repository where 0046-ui-theme-editor was archived but its folder never committed | baseline catch-up --title "Catch-up" | exit 0 · "baseline_commit: none" · the same "no git history for 0046-ui-theme-editor" line · no file is listed |
| N4 | dependency | the S1 repository, with no git program on the PATH | baseline catch-up --title "Catch-up" | exit 0 · "baseline_commit: none" · the same "no git history" line · no file is listed · no file is written but the new change's |

- N/A validation: covered by REQ-BSL-001, whose arguments and refusals the catch-up baseline shares
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-003 A baseline has no size cap
While a change is a baseline (its front matter holds `baseline_from`),
`sdd.py check` shall give no size cap warning at any line count, and
`sdd.py status` shall show its size as `<n> lines (baseline: no size cap)`.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a baseline draft of 2,800 counted lines | check --stage spec | no "size cap" warning |
| S2 | happy | the S1 baseline, active | status | the change line has "2800 lines (baseline: no size cap)" · no file changed |
| B1 | boundary | a standard feature draft of 401 counted lines | check | warning "size cap: 401 lines > 400 for standard; trim, or split into smaller changes" (unchanged) |

- N/A validation: `baseline` writes the baseline_from line, and any value marks a baseline (Known gaps)
- N/A state: check reads the front matter the same way at every status
- N/A dependency: only the change's own files are read; nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-004 A baseline documents its findings and its gaps
While a baseline is open (draft or clarifying), `sdd.py check` shall report
the error `a baseline needs its findings report: write findings.md for the developers`
when the change folder has no findings.md, or one with no text outside
comments and its `# Findings` heading, the error `cannot read findings.md`
when it is not a readable UTF-8 file, and the error
`a baseline lists its gaps: add them under ## Known gaps, or "- None"`
when its Known gaps section holds no bullet.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a baseline draft whose findings.md holds "# Findings" and "- F1 every user sees every saved session", and whose Known gaps hold "- F1 every user sees every saved session (REQ-SES-002)" | check --stage spec | no findings report error · no gaps error |
| S2 | happy | a baseline draft whose findings.md has text and whose Known gaps hold "- None" | check --stage spec | no gaps error |
| N1 | validation | the S1 baseline with findings.md deleted | check --stage spec | exit 1 · error "a baseline needs its findings report: write findings.md for the developers" · no file is created or changed |
| N2 | validation | the S1 baseline whose findings.md is as `baseline` wrote it ("# Findings" and an HTML comment) | check --stage spec | exit 1 · the same findings report error · no file changed |
| N3 | validation | the S1 baseline whose Known gaps hold only the template comment | check --stage spec | exit 1 · error "a baseline lists its gaps: add them under ## Known gaps, or \"- None\"" · no file changed |
| N4 | state | the N1 baseline at clarifying, otherwise ready for its spec approval | approve spec --evidence "ok (operator)" --tests proceed | exit 1 · the findings report error is printed · error "spec approval refused: fix the check errors first" · status stays clarifying · no spec row · specs/capabilities/ and specs/archive/ unchanged |
| N5 | dependency | the S1 baseline whose findings.md is a folder | check --stage spec | exit 1 · error "cannot read findings.md" · no traceback · no file changed |
| N6 | dependency | the S1 baseline whose findings.md holds bytes that are not UTF-8 | check --stage spec | exit 1 · error "cannot read findings.md" · no traceback · no file changed |
| B1 | boundary | a standard feature draft with no baseline_from line, no findings.md and an empty Known gaps section | check --stage spec | neither error (other changes are unchanged) |
| B2 | boundary | the S1 baseline whose findings.md holds "# Findings" and the single line "x" | check --stage spec | no findings report error |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-010 A link record ties a recorded scenario to its existing test
While a baseline is open, when its folder holds `test-links.md`,
`sdd.py check` shall read its table `| Scenario | Test |`, one row per link,
where Scenario is a scenario of the baseline written
`REQ-<PREFIX>-<NNN>.<scenario ID>` and Test is `<path>::<name>`, the path of
a test file of the project (relative to the project root, outside specs/,
a test file as the verify stage defines it) and a name its text contains,
and report an error `test-links.md row <n>: <problem>` for a row with
another cell count or a Test cell without `::`, a scenario the baseline
does not hold, a scenario linked twice, a path that is not one of the
project's test files the verify stage reads (`<path> is not a test file of the project`),
and an empty name or one the file does not contain, and the error
`test-links.md: the table needs the header | Scenario | Test |` for a file
without it; a valid row counts its scenario as having a test
(REQ-BSL-011, REQ-BSL-009), and sdd.py writes, renames or changes no test
file for a link.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a baseline draft with REQ-SES-001 (S1, N1), tests/test_ses.py containing "def test_resume_lands_on_step3", and test-links.md with the row "\| REQ-SES-001.S1 \| tests/test_ses.py::test_resume_lands_on_step3 \|" | check --stage spec | no test-links error · status shows "1 by link" (REQ-BSL-011) · tests/test_ses.py is byte-for-byte unchanged |
| S2 | happy | the S1 baseline, ready for its spec approval | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · specs/archive/<id>/test-links.md holds the S1 row · tests/test_ses.py is byte-for-byte unchanged |
| N1 | validation | the S1 baseline whose test-links.md row names REQ-SES-009.S1 | check --stage spec | exit 1 · error "test-links.md row 1: REQ-SES-009.S1 is not a scenario of this baseline" · no file changed |
| N2 | validation | the S1 baseline whose test-links.md has the S1 row twice | check --stage spec | exit 1 · error "test-links.md row 2: REQ-SES-001.S1 is linked twice" · no file changed |
| N4 | validation | the S1 baseline whose row links docs/notes.md::resume | check --stage spec | exit 1 · error "test-links.md row 1: docs/notes.md is not a test file of the project" · no file changed |
| N5 | validation | the S1 baseline whose row links tests/test_ses.py::test_resume_twice, a name the file does not contain | check --stage spec | exit 1 · error "test-links.md row 1: test_resume_twice is not in tests/test_ses.py" · no file changed |
| N6 | validation | the S1 baseline whose row's Test cell is "tests/test_ses.py" | check --stage spec | exit 1 · error "test-links.md row 1: the Test cell needs <path>::<name>" · no file changed |
| N7 | validation | the S1 baseline whose test-links.md has the header "\| Scenario \| Test name \|" | check --stage spec | exit 1 · error "test-links.md: the table needs the header \| Scenario \| Test \|" · no file changed |
| N9 | state | the N1 baseline at clarifying, otherwise ready for its spec approval | approve spec --evidence "ok (operator)" --tests proceed | exit 1 · the N1 error · error "spec approval refused: fix the check errors first" · no spec row · specs/capabilities/ and specs/archive/ unchanged |
| N11 | dependency | the S1 baseline whose test-links.md is a folder | check --stage spec | exit 1 · error "cannot read test-links.md" · no traceback · no file changed |
| B1 | boundary | the S1 baseline whose row links "src/ui/Step1.test.tsx::hides saved sessions while loading", which that file contains | check --stage spec | no test-links error · the scenario counts as having a test |
| B2 | boundary | the S1 baseline whose test-links.md holds the header and no row | check --stage spec | no test-links error · status shows "0 by link" |
| B3 | boundary | the S1 baseline with no test-links.md | check --stage spec | no test-links error · status shows "0 by link" |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-011 A baseline reports how many of its scenarios have a test
The sdd.py count of a baseline's tested scenarios shall be `<n> of <m>`,
`m` being the scenarios of its requirements and `n`
those that have a test or a valid link in its test-links.md (REQ-BSL-010),
of which `k` have a link and no test; while a baseline is open, `status`
shall print `  tests: <n> of <m> scenarios have a test (<k> by link)` under
its change line.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an open baseline with REQ-SES-001 (S1, N1) and REQ-SES-002 (S1), tests/test_ses.py naming test_REQ_SES_001_S1, and a valid link for REQ-SES-002.S1 | status | the line "  tests: 2 of 3 scenarios have a test (1 by link)" · no file changed |
| S2 | state | an open standard feature change that is not a baseline | status | no "tests:" line · no file changed |
| N1 | validation | the S1 baseline whose link for REQ-SES-002.S1 names a test its file does not contain | status | the line "  tests: 1 of 3 scenarios have a test (0 by link)" · no file changed |
| N2 | validation | the N1 baseline where only README.md names REQ-SES-001.N1 | status | "1 of 3" is unchanged by the README mention · no file changed |
| B1 | boundary | an open baseline with no requirement yet | status | the line "  tests: 0 of 0 scenarios have a test (0 by link)" · no file changed |
| B2 | boundary | the S1 baseline whose tests also name test_REQ_SES_002_S1 and test_REQ_SES_001_N1 | status | the line "  tests: 3 of 3 scenarios have a test (0 by link)" (a scenario with a test and a link is counted once, not by link) |

- N/A dependency: reads the project's text files as the verify stage does and the change's test-links.md (REQ-BSL-010); nothing else is called
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-005 The spec approval of a baseline records the test decision and writes the living spec
When the operator approves the spec of a baseline with
`approve spec --evidence "<their words>" --tests hold|proceed`, sdd.py shall
check, after the ultra refusal of REQ-APR-005 and the status check, the
`--tests` value, then every check of a standard spec approval, then that
specs/archive/<id> does not exist and, for `hold`, that specs/holds.md is a
valid record (REQ-BSL-013); build in memory every capability text, the
lexicon and the hold record; then write the capability specs as `archive`
merges a verified change, with the change history line
`- <id> — <title> (<date>, baseline: recorded as observed): <actions>` and,
in each touched capability where fewer than all its scenarios have a test,
the known gap
`- <m-n> of <m> scenarios have no test naming them; the operator chose to <hold|proceed> (<id>)`
counted as REQ-BSL-011 counts that capability's scenarios, then the
lexicon, then for `hold` an open hold for the baseline in specs/holds.md,
then proposal.md last (a row with the gate "spec" and the evidence followed
by ` · tests: <hold|proceed>`, the spec lock and status archived), then move
the folder, findings.md and test-links.md included, to specs/archive/ and
clear the active change; and print the lines `archive` prints, then
`tests: <n> of <m> scenarios have a test (<k> by link)` (REQ-BSL-011), then
`<id>: spec approved → archived (baseline; tests: <hold|proceed>)`; it shall
refuse, changing no file, a baseline's spec approval with no `--tests` or
another value, and `--tests` on any other gate or change.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | baseline 0000-app-baseline at clarifying with a complete Critic round, REQ-SES-001 (S1, N1) and REQ-SES-002 (S1), tests naming test_REQ_SES_001_S1 and test_REQ_SES_002_S1, a valid link for REQ-SES-001.N1, the gap "- F1 every user sees every saved session (REQ-SES-002)", the Terms row "SA Owner" and findings.md | approve spec --evidence "Approve the baseline (operator, chat)" --tests proceed | exit 0 · the spec row's evidence is "Approve the baseline (operator, chat) · tests: proceed" · specs/capabilities/sessions/spec.md holds REQ-SES-001, REQ-SES-002, the gap line ending "(0000-app-baseline)", no "scenarios have no test naming them" line, and the history line "- 0000-app-baseline — App baseline (2026-12-14, baseline: recorded as observed): added REQ-SES-001, added REQ-SES-002" · specs/lexicon.md has "SA Owner" · specs/archive/0000-app-baseline/ holds the 8 files and test-links.md, with status archived and a spec_hash · no specs/changes/0000-app-baseline/ · specs/.sdd/active is empty · no specs/holds.md · the output has "tests: 3 of 3 scenarios have a test (1 by link)" then "0000-app-baseline: spec approved → archived (baseline; tests: proceed)" |
| S2 | happy | the S1 baseline | approve spec --evidence "Approve the baseline (operator, chat)" --tests hold | exit 0 · the living spec and specs/archive/ as in S1 · the spec row's evidence ends " · tests: hold" · specs/holds.md holds one open row for 0000-app-baseline since 2026-12-14 with that evidence (REQ-BSL-013) · the output ends "(baseline; tests: hold)" |
| S3 | happy | catch-up baseline 0048-catch-up from 0046-x, holding REQ-SES-002 [MODIFIED], REQ-SES-003 and REQ-SES-001 [REMOVED], every scenario with a test, ready for its spec approval | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · the sessions spec holds the restated REQ-SES-002 and REQ-SES-003 and no REQ-SES-001 · its history line ends "(2026-12-14, baseline: recorded as observed): modified REQ-SES-002, added REQ-SES-003, removed REQ-SES-001" |
| S4 | happy | the S1 baseline with no test and no link for REQ-SES-001.N1 and REQ-SES-002.S1 | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · the output has "tests: 1 of 3 scenarios have a test (0 by link)" · the sessions spec's Known gaps have "- 2 of 3 scenarios have no test naming them; the operator chose to proceed (0000-app-baseline)" |
| N1 | validation | the S1 baseline with one unanswered Critic question | approve spec --evidence "ok (operator)" with no --tests | exit 1 · error "a baseline's spec approval needs the operator's test decision: --tests hold or --tests proceed" (not the open-question error) · status stays clarifying · no spec row · specs/capabilities/, specs/lexicon.md, specs/archive/ and specs/holds.md unchanged |
| N2 | validation | the S1 baseline | approve spec --evidence "ok (operator)" --tests later | exit 1 · error "--tests takes hold or proceed, not 'later'" · status stays clarifying · no spec row · no file changed |
| N3 | validation | a standard feature draft that is not a baseline, ready for its spec approval | approve spec --evidence "ok (operator)" --tests hold | exit 1 · error "--tests applies only to the spec approval of a baseline" · status stays draft · no spec row · no specs/holds.md |
| N4 | state | the S1 baseline with one unanswered Critic question | approve spec --evidence "ok (operator)" --tests proceed | exit 1 · error "spec approval refused: 1 open question(s) must be answered first" · status stays clarifying · no spec row · specs/capabilities/ and specs/archive/ unchanged |
| N5 | dependency | the S1 baseline, with a folder specs/archive/0000-app-baseline/ already there | approve spec --evidence "ok (operator)" --tests hold | exit 1 · error "specs/archive/0000-app-baseline already exists; nothing was changed" · status stays clarifying · no spec row · specs/capabilities/, specs/lexicon.md and specs/holds.md unchanged |
| N7 | dependency | the S1 baseline, with specs/holds.md holding a row whose status is "maybe" | approve spec --evidence "ok (operator)" --tests hold | exit 1 · error "specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)" · status stays clarifying · no spec row · specs/capabilities/, specs/lexicon.md, specs/archive/ and specs/holds.md unchanged |
| N8 | dependency | the S1 baseline, with a specs/lexicon.md that has no Terms table | approve spec --evidence "ok (operator)" --tests proceed | exit 1 · the check error "specs/lexicon.md is not a valid lexicon: no Terms table" · error "spec approval refused: fix the check errors first" · no spec row · specs/capabilities/, specs/lexicon.md and specs/archive/ unchanged |
| N10 | dependency | the S1 baseline, with specs/capabilities/sessions/spec.md read-only | approve spec --evidence "ok (operator)" --tests proceed | exit 1 · error "cannot write specs/capabilities/sessions/spec.md" · proposal.md is byte-for-byte unchanged: no spec row, no spec_hash, status stays clarifying · the folder stays in specs/changes/ · no specs/archive/0000-app-baseline/ |
| B1 | boundary | the S1 baseline whose Known gaps hold "- None" | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · the sessions spec's Known gaps hold no line ending "(0000-app-baseline)" |
| B2 | boundary | the S1 baseline declaring sessions=SES and export=EXP with REQ-SES-001 (S1, with a test) and REQ-EXP-001 (S1 with a test, N1 without) | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · each capability spec holds its requirement and one history line for 0000-app-baseline · only the export spec has "- 1 of 2 scenarios have no test naming them; the operator chose to proceed (0000-app-baseline)" |
| B3 | boundary | the S4 baseline, with specs/holds.md holding a row whose status is "maybe" | approve spec --evidence "ok (operator)" --tests proceed | exit 0 · specs/holds.md is byte-for-byte unchanged (not read for proceed) |
| B4 | boundary | the S4 baseline | approve spec --evidence "ok (operator)" --tests hold | exit 0 · the sessions spec's Known gaps have "- 2 of 3 scenarios have no test naming them; the operator chose to hold (0000-app-baseline)" · specs/holds.md holds the open row |

- N/A access: sdd.py runs locally with no users or roles; that the evidence and the test decision are the operator's own words is governed by the agent rules (REQ-APR-005 refuses them in ultra)

### REQ-BSL-013 The hold record is a table only sdd.py writes
sdd.py shall keep the holds in specs/holds.md as a `# Holds` heading and the
table `| Baseline | Status | Since | Evidence | Lifted | Lift evidence |`, one
row per hold, Status `open` or `lifted`, Lifted and Lift evidence empty
while it is open, a `|` in a cell written `\|`; and when it reads the
record it shall report `specs/holds.md: <problem>` for a missing header, a
row with another number of cells than 6 or an unknown status, and
`cannot read specs/holds.md` when the file
cannot be read as text; with no specs/holds.md there is no hold.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | no specs/holds.md, then REQ-BSL-005.S2 run | cat specs/holds.md | "# Holds" · the header row · "\| 0000-app-baseline \| open \| 2026-12-14 \| Approve the baseline (operator, chat) \|  \|  \|" |
| S2 | happy | the S1 record, then REQ-BSL-008.S1 run on 2026-12-20 | cat specs/holds.md | the row reads "\| 0000-app-baseline \| lifted \| 2026-12-14 \| Approve the baseline (operator, chat) \| 2026-12-20 \| Lift the hold (operator, chat 2026-12-20) \|" |
| N1 | validation | specs/holds.md with no header row | status | a line "holds: specs/holds.md: the table needs the header \| Baseline \| Status \| Since \| Evidence \| Lifted \| Lift evidence \|" · no file changed |
| N2 | validation | specs/holds.md with a row of 5 cells | status | a line "holds: specs/holds.md: row 1 has 5 cells, not 6" · no file changed |
| N3 | validation | specs/holds.md with a row whose status is "maybe" | status | a line "holds: specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)" · no file changed |
| N5 | dependency | specs/holds.md is a folder | status | exit 0 · a line "holds: cannot read specs/holds.md" · no traceback · no file changed |
| B1 | boundary | a baseline approved with --tests hold and the evidence "ok \| as discussed (operator)" | status --json | the hold's evidence is read back as "ok \| as discussed (operator)" with its pipe · the record still has 6 cells in that row · no file changed |
| B2 | boundary | no specs/holds.md | status --json | "holds": [] · no file is created |

- N/A state: two open rows for one baseline come only from a hand edit of the record (Known gaps)
- N/A access: sdd.py runs locally with no users or roles; that only sdd.py writes the record is governed by the agent rules (Known gaps)

### REQ-BSL-006 While a hold is open, the plan gate refuses feature changes
While specs/holds.md holds an open hold that REQ-BSL-009 does not close,
when the operator approves the plan of a feature change, sdd.py shall
refuse it after the gate's size and status checks and the intent check of
REQ-APR-005, printing
`plan approval refused: new work is on hold until the tests catch up with baseline <id>[, <id>…] (sdd.py hold lift <id> lifts it)`,
record no approval and leave the status unchanged, and refuse it the same
way with the REQ-BSL-013 error when the record is invalid or cannot be read;
the plan gate of a defect or hardening change shall not read the hold record.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | no specs/holds.md, a designed standard feature change with a clean analysis | approve plan --evidence "ok (operator)" | exit 0 · status planned (unchanged behavior) |
| S2 | happy | specs/holds.md whose only row, 0000-app-baseline, is lifted, and the S1 change | approve plan --evidence "ok (operator)" | exit 0 · status planned |
| N1 | state | specs/holds.md with an open hold for 0000-app-baseline whose scenarios do not all have a test, and the S1 change | approve plan --evidence "ok (operator)" | exit 1 · error "plan approval refused: new work is on hold until the tests catch up with baseline 0000-app-baseline (sdd.py hold lift 0000-app-baseline lifts it)" · no plan row · status stays designed |
| N2 | state | the N1 hold, and a mini feature draft ready for its plan approval | approve plan --evidence "ok (operator)" | exit 1 · the same error · no plan row · status stays draft · no spec_hash in front matter |
| N3 | state | the N1 hold, and the S1 change with an "intent" row | approve plan --ultra --evidence "/sdd ultra" | exit 1 · the same error · no "plan (ultra)" row · status stays designed |
| N4 | validation | specs/holds.md with a row whose status is "maybe", and the S1 change | approve plan --evidence "ok (operator)" | exit 1 · error "specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)" · no plan row · status stays designed · specs/holds.md unchanged |
| N5 | dependency | specs/holds.md is a folder, and the S1 change | approve plan --evidence "ok (operator)" | exit 1 · error "cannot read specs/holds.md" · no plan row · status stays designed |
| B2 | boundary | the N1 hold, and a mini defect draft ready for its plan approval | approve plan --evidence "ok (operator)" | exit 0 · status planned |
| B3 | boundary | open holds for 0000-app-baseline and 0048-catch-up, neither closed, and the S1 change | approve plan --evidence "ok (operator)" | exit 1 · the error names "baseline 0000-app-baseline, 0048-catch-up" · no plan row · status stays designed |
| B4 | boundary | specs/holds.md with a row whose status is "maybe", and a mini hardening draft ready for its plan approval | approve plan --evidence "ok (operator)" | exit 0 · status planned · specs/holds.md unchanged (not read) |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-BSL-007 Status reports each open hold and its progress
While specs/holds.md holds an open hold, `sdd.py status` shall print, whether
or not a change is active, one line per open hold that REQ-BSL-009 does not
close,
`hold: new work waits for the tests to catch up with baseline <id> (since <date>; <n> of <m> scenarios have a test)`,
counted as REQ-BSL-009 counts, the closed line of REQ-BSL-009 for each one
it closes, and a line `holds: <error>` when the record is invalid or cannot
be read (REQ-BSL-013); `status --json` shall list each open hold under
"holds" as `{"baseline", "since", "closed", "tested", "scenarios"}`, and an
empty list when there is none.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | specs/holds.md with an open hold for 0000-app-baseline since 2026-12-14, 2 of its 5 scenarios with a test, and an active change | status | a line "hold: new work waits for the tests to catch up with baseline 0000-app-baseline (since 2026-12-14; 2 of 5 scenarios have a test)" · no file changed |
| S2 | happy | the S1 project | status --json | "holds": [{"baseline": "0000-app-baseline", "since": "2026-12-14", "closed": false, "tested": 2, "scenarios": 5}] · no file changed |
| S3 | state | the S1 hold and no active change | status | the same hold line · "active change: none" · no file changed |
| B1 | boundary | specs/holds.md with an open hold for 0048-catch-up and a lifted one for 0000-app-baseline | status --json | "holds" lists only 0048-catch-up · no file changed |
| B3 | boundary | the S1 hold with all 5 scenarios having a test | status --json | its entry has "closed": true, "tested": 5, "scenarios": 5 · no "new work waits" line in status |

- N/A validation: covered by REQ-BSL-013, whose errors status prints as a holds line
- N/A dependency: covered by REQ-BSL-013, whose unreadable record status reports as a holds line
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-BSL-008 The operator lifts a hold
When the operator runs `sdd.py hold lift <baseline-id> --evidence "<their words>"`,
sdd.py shall mark that baseline's open hold in specs/holds.md as lifted,
with today's date under Lifted and the evidence under Lift evidence, change
no other row, and print `hold on <baseline-id> lifted: new work may pass the plan gate`;
it shall refuse, changing no file, empty evidence, a baseline with no open
hold, and an invalid or unreadable record, with its REQ-BSL-013 error.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | specs/holds.md with an open hold for 0000-app-baseline, on 2026-12-20 | hold lift 0000-app-baseline --evidence "Lift the hold (operator, chat 2026-12-20)" | exit 0 · the row reads as REQ-BSL-013.S2 shows · the output is "hold on 0000-app-baseline lifted: new work may pass the plan gate" · a later plan approval of a feature change is not refused for it |
| N1 | validation | the S1 hold | hold lift 0000-app-baseline --evidence "" | exit 1 · error "hold lift needs --evidence: the operator's words and where they were given" · specs/holds.md byte-for-byte unchanged |
| N2 | validation | the S1 hold | hold lift 0099-none --evidence "ok (operator)" | exit 1 · error "no open hold for 0099-none" · specs/holds.md byte-for-byte unchanged |
| N6 | validation | specs/holds.md with an open hold for 0000-app-baseline and a row whose status is "maybe" | hold lift 0000-app-baseline --evidence "ok (operator)" | exit 1 · error "specs/holds.md: row 2 has an unknown status 'maybe' (open, lifted)" · specs/holds.md byte-for-byte unchanged |
| N3 | state | the S1 hold after S1's lift | hold lift 0000-app-baseline --evidence "again (operator)" | exit 1 · error "no open hold for 0000-app-baseline" · specs/holds.md byte-for-byte unchanged |
| N4 | state | no specs/holds.md | hold lift 0000-app-baseline --evidence "ok (operator)" | exit 1 · error "no open hold for 0000-app-baseline" · no specs/holds.md is created |
| N5 | dependency | the S1 hold, with specs/holds.md read-only | hold lift 0000-app-baseline --evidence "ok (operator)" | exit 1 · error "cannot write specs/holds.md" · specs/holds.md byte-for-byte unchanged |
| B1 | boundary | open holds for 0000-app-baseline and 0048-catch-up | hold lift 0000-app-baseline --evidence "ok (operator)" | exit 0 · only the 0000-app-baseline row changes · the plan gate still refuses a feature change, naming 0048-catch-up |

- N/A access: sdd.py runs locally with no users or roles; that the evidence is the operator's own words is governed by the agent rules

### REQ-BSL-009 A hold closes once the tests catch up with the baseline
While a hold is open, sdd.py shall treat it as closed whenever every
scenario, as the living spec holds it now, of each requirement its baseline
added or modified (as specs/archive/<id>/spec.md lists them) that is still
in the living spec has a test, or a row in specs/archive/<id>/test-links.md
whose file still contains the linked name; this is computed at each read and
never written, so the hold opens again when a test or link goes; while it
is closed, the plan gate shall not refuse for it and status shall print
`hold: closed for baseline <id>: every scenario has a test (sdd.py hold lift <id> records it)`
in place of its hold line; the operator can still lift it at any time
(REQ-BSL-008).

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an open hold for 0000-app-baseline, whose archived spec added REQ-SES-001 (S1, N1), now in the living spec, and tests/test_ses.py naming test_REQ_SES_001_S1 and test_REQ_SES_001_N1 | approve plan --evidence "ok (operator)" for a designed feature change with a clean analysis | exit 0 · status planned · specs/holds.md byte-for-byte unchanged |
| S2 | happy | the S1 project | status | a line "hold: closed for baseline 0000-app-baseline: every scenario has a test (sdd.py hold lift 0000-app-baseline records it)" · no "hold: new work waits" line · no file changed |
| S3 | happy | the S1 project without the test of REQ-SES-001.N1, and specs/archive/0000-app-baseline/test-links.md linking REQ-SES-001.N1 to tests/test_ses.py::test_resume_twice, which that file contains | approve plan --evidence "ok (operator)" for the same change | exit 0 · status planned |
| N1 | state | the S1 project without the test of REQ-SES-001.N1 and with no link | approve plan --evidence "ok (operator)" for the same change | exit 1 · the REQ-BSL-006 refusal naming 0000-app-baseline · no plan row · status stays designed |
| N3 | state | the S1 project after S1, then tests/test_ses.py deleted | approve plan --evidence "ok (operator)" for another designed feature change | exit 1 · the REQ-BSL-006 refusal naming 0000-app-baseline · no plan row · specs/holds.md byte-for-byte unchanged |
| B1 | boundary | the S1 project where a later change removed REQ-SES-002, which the baseline also added and which has no test | approve plan --evidence "ok (operator)" for the same change | exit 0 · status planned (a removed requirement no longer counts) |
| B3 | boundary | the S1 project where a later defect change modified REQ-SES-001, adding N2, which has no test | approve plan --evidence "ok (operator)" for the same change | exit 1 · the REQ-BSL-006 refusal · no plan row (the living spec's current scenarios count) |
| N2 | dependency | the S1 project with specs/archive/0000-app-baseline/ missing | approve plan --evidence "ok (operator)" for the same change | exit 1 · the REQ-BSL-006 refusal · no plan row · status stays designed (a hold whose baseline can't be read stays open) |

- N/A validation: takes no input of its own; it reads the hold record, the archived baseline, its links and the test files
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-APR-005 [MODIFIED] Spec and plan approvals can be marked ultra, except a baseline's spec approval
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

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- sdd.py cannot tell whether code, tests or data were changed while a baseline was drafted; that the baseline touches nothing is an agent rule (the baseline phase file). (baseline)
- sdd.py does not check that doubtful behavior is written as a known gap rather than as intended, or that every finding has a known gap; the Critic round and the operator's review check it. (baseline)
- sdd.py reads findings.md only for text; the material for the operator's decisions (how many tests exist, how many recorded scenarios the analysis found an existing test for, the rough effort of linking them, the test coverage gap) is the agent's, in findings.md, beside the count sdd.py prints (REQ-BSL-011). (baseline)
- A link names a test by text its file contains; sdd.py neither runs the test nor checks that it proves the scenario. (baseline)
- A write that fails part way through a baseline's spec approval can leave some capability specs, the lexicon or specs/holds.md written while the baseline stays open (proposal.md is written last); recover by restoring specs/capabilities/, specs/lexicon.md and specs/holds.md from git, then run the approval again. A failure after proposal.md is written leaves the archived folder in specs/changes/, to be moved to specs/archive/ by hand. (baseline)
- A file that cannot be written stops `baseline` with the system's error and can leave a partial change folder, as for `new`. (baseline)
- A hold is checked at the plan gate only: a feature change planned before the hold was recorded goes on to implementation. (baseline)
- specs/holds.md is a plain-text record: a hand-edited row that is still well formed is not detected, as for approval rows. (baseline)
- The verify stage's test-name check never runs on a baseline, which has no verification; its test count is reported (REQ-BSL-011), not enforced. (baseline)
- A catch-up baseline lists the files changed since the commit that archived the last recorded change; behavior changed outside SDD before that commit is not listed, and a renamed file shows as one deleted and one added. (baseline)
- An open change that adds a requirement the baseline also records makes the baseline's spec approval refuse ("also added by in-flight change"); `baseline` only notes such changes, and the operator abandons them. (baseline)
- A baseline is known by its `baseline_from` front-matter line; sdd.py does not check its value. (baseline)
- An sdd.py older than this release treats a baseline as a feature change and ignores specs/holds.md and test-links.md; the release must be installed before a baseline is started. (baseline)
- `next` and `status` show the plain spec gate for a baseline and the plain plan gate for a feature change on hold; the approval's own error names --tests or the hold. (baseline)
- A baseline whose status is edited by hand to spec-approved can be advanced into design. (baseline)
