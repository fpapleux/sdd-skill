<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

<!-- In the scenarios, "the S1 draft" is a standard feature change
0050-guest-checkout at draft, with covered topics (sources "product owner"),
an Intent and a Scope with text, no clarification marker and no "intent"
row. "A return from finance" is a return file holding the line
"Change: 0050-guest-checkout", the line "Stakeholder: finance" and the point
lines it lists ("- P1 <text>", "- P2 <text>", ...), in the layout of
REQ-STK-003. "Nothing stored" means no file written under
stakeholders/returns/ and every file of the change byte-for-byte unchanged.
The wording of the interview instructions and the reconciliation dialogue
are method text (project rule 1). -->

### REQ-STK-001 Write the stakeholder interview file
When the product owner runs `stakeholders interview` on an open feature or
hardening change (draft or clarifying) that holds no "intent" row, whose
stakeholder round is not closed (REQ-STK-007), whose Intent and Scope hold text, whose topics check passes (REQ-PRP-001) and
whose text holds no private detail (REQ-STK-002), sdd.py shall write the file `stakeholders/interview.md` in the change's
folder, holding the change's ID and title, the shipped stakeholder interview
instructions under the heading "## Interview instructions" (one generic
interview for every stakeholder, ending with the return file's layout of
REQ-STK-003 and its line "Change: <id>"), and the change's Intent, Scope,
Topics and Terms with comments removed and open clarification markers kept
as written, the Topics as topic and answer only, without the "stakeholders"
row, and the Terms as term and meaning only, then print "<id>: wrote
specs/changes/<id>/stakeholders/interview.md: send it to each stakeholder";
a second run writes the file again from the current text; it checks, in
this order, the status, the "intent" row, the type and the close of the round
("the stakeholder round is closed: the interview file is not written again"),
each refusing with its own error and printing nothing else, then the Intent, the Scope, the topics
and the private details, printing the topic lines and the private-detail
lines of every one of these four that fails and the error of the first.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft with a Terms row "hold" meaning "a booking kept for 15 minutes" | stakeholders interview | exit 0 · stakeholders/interview.md exists in the change folder · it holds "0050-guest-checkout", the title, the heading "## Interview instructions" followed later by the line "Change: 0050-guest-checkout", the Intent text, the Scope text, each topic with its answer and the term "hold" with its meaning · the output is "0050-guest-checkout: wrote specs/changes/0050-guest-checkout/stakeholders/interview.md: send it to each stakeholder" · proposal.md is byte-for-byte unchanged |
| N9 | validation | the S1 draft without its must-never row whose Scope holds "logs under /Users/ana/app/logs" | stakeholders interview | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" and a line naming Scope and "/Users/ana/app/logs" · error "interview file not written: the interview is not covered" · no error "interview file not written: remove the private details first" · no stakeholders folder created |
| N10 | state | a standard defect change at spec-approved with no "intent" row | stakeholders interview | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" (the status comes before the type) · no stakeholders folder created · status stays spec-approved |
| S2 | happy | a mini hardening draft with covered topics, an Intent and a Scope | stakeholders interview | exit 0 · stakeholders/interview.md exists in the change folder with the Intent and Scope of spec.md · spec.md is byte-for-byte unchanged |
| N1 | validation | the S1 draft whose Intent holds only the template comment | stakeholders interview | exit 1 · error "interview file not written: the Intent section is empty" · no stakeholders folder created |
| N2 | validation | the S1 draft whose Scope holds only the template comment | stakeholders interview | exit 1 · error "interview file not written: the Scope section is empty" · no stakeholders folder created |
| N7 | validation | the S1 draft without its must-never row | stakeholders interview | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" · error "interview file not written: the interview is not covered" · no stakeholders folder created |
| N8 | validation | the S1 draft with no Topics section | stakeholders interview | exit 1 · the output has "missing '## Topics' section: record the proposal interview" · error "interview file not written: the interview is not covered" · no stakeholders folder created |
| N3 | state | the S1 draft after `approve intent` | stakeholders interview | exit 1 · error "the intent is already approved: a stakeholder round comes before the intent approval" · no stakeholders folder created · still one "intent" row |
| N4 | state | a standard feature change at spec-approved with no "intent" row | stakeholders interview | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" · no stakeholders folder created · status stays spec-approved |
| N5 | state | a standard defect draft with its Defect section filled in | stakeholders interview | exit 1 · error "a stakeholder round is for feature and hardening changes" · no stakeholders folder created |
| N11 | state | the S1 draft after `stakeholders interview` and `stakeholders close` | stakeholders interview | exit 1 · error "the stakeholder round is closed: the interview file is not written again" · interview.md byte-for-byte unchanged · proposal.md byte-for-byte unchanged |
| N6 | dependency | the S1 draft whose change folder is read-only | stakeholders interview | exit 1 · error "cannot write specs/changes/0050-guest-checkout/stakeholders/interview.md" · no interview file · proposal.md is byte-for-byte unchanged |
| S3 | state | the S1 draft after a first `stakeholders interview`, then one Scope line edited | stakeholders interview | exit 0 · interview.md holds the edited Scope line and not the old one · nothing else in the change folder changed |
| S4 | state | the S1 draft at clarifying | stakeholders interview | exit 0 · interview.md written · status stays clarifying |
| B1 | boundary | the S1 draft whose "stakeholders" topic answers "finance and support", whose "why" source is "ana@example.com" and whose "users" source is "Jo Rivera" | stakeholders interview | exit 0 · interview.md holds neither "finance and support" nor "ana@example.com" nor "Jo Rivera" |
| B2 | boundary | the S1 draft with no Terms section, an Open questions entry and an Approvals table | stakeholders interview | exit 0 · interview.md has no Terms part · it holds neither the Open questions entry nor the Approvals table nor the front matter |
| B3 | boundary | the S1 draft whose Intent holds an HTML comment "internal note" | stakeholders interview | exit 0 · interview.md does not hold "internal note" |
| B4 | boundary | the S1 draft whose Scope holds one open clarification marker (the question "guests too?") | stakeholders interview | exit 0 · interview.md holds the question "guests too?" · proposal.md is byte-for-byte unchanged |

- N/A access: sdd.py runs locally with no users or roles; sending the file is the product owner's, outside sdd.py

### REQ-STK-002 The interview file never carries private details
If the text the interview file would take from the change holds an absolute
or home-folder path (a word, once leading quotes, brackets and backticks are
removed, that starts with "/" and has at least two path segments, such as
"/Users/ana/app" or "/etc/hosts", starts with "~/", such as "~/notes", or
starts with a drive letter and ":\", such as "C:\work"), an email address (a
word holding local@domain with a dot in the domain), or a fenced code block,
then `stakeholders interview` shall print one line per finding naming its
section and the text found (for a fenced code block, the words "fenced code
block" and the block's first line of content), print, when no refusal of
REQ-STK-001 comes first, the error "interview file not written: remove the
private details first", and write no file, leaving an interview
file written earlier unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | validation | the S1 draft whose Scope holds "logs under /Users/ana/app/logs" | stakeholders interview | exit 1 · a line naming Scope and "/Users/ana/app/logs" · error "interview file not written: remove the private details first" · no stakeholders folder created |
| N2 | validation | the S1 draft whose Intent holds "see ~/notes/checkout.txt" | stakeholders interview | exit 1 · a line naming Intent and "~/notes/checkout.txt" · the same error · no stakeholders folder created |
| N3 | validation | the S1 draft whose "today" answer holds "C:\work\orders.xlsx" | stakeholders interview | exit 1 · a line naming Topics and "C:\work\orders.xlsx" · the same error · no stakeholders folder created |
| N4 | validation | the S1 draft whose "users" answer holds "ask ana@example.com" | stakeholders interview | exit 1 · a line naming Topics and "ana@example.com" · the same error · no stakeholders folder created |
| N5 | validation | the S1 draft whose Intent holds a fenced code block whose first line of content is "SELECT * FROM orders" | stakeholders interview | exit 1 · a line naming Intent, "fenced code block" and "SELECT * FROM orders" · the same error · no stakeholders folder created |
| N7 | validation | the S1 draft whose Scope holds "edit /etc/hosts" | stakeholders interview | exit 1 · a line naming Scope and "/etc/hosts" · the same error · no stakeholders folder created |
| N8 | validation | the S1 draft whose Scope holds "logs in `/Users/ana/app`" | stakeholders interview | exit 1 · a line naming Scope and "/Users/ana/app" · the same error · no stakeholders folder created |
| N6 | state | the S1 draft after a first `stakeholders interview`, then "/Users/ana/app" added to its Scope | stakeholders interview | exit 1 · the same error · interview.md is byte-for-byte as the first run wrote it |
| B1 | boundary | the S1 draft whose Scope holds "and/or", "specs/changes" in backticks and the link "https://example.com/help" | stakeholders interview | exit 0 · interview.md written (none of these is a private detail) |
| B2 | boundary | the S1 draft whose Scope holds both "/Users/ana/app" and "bo@example.com" | stakeholders interview | exit 1 · two finding lines, one for each · the same error · no stakeholders folder created |
| B4 | boundary | the S1 draft whose Scope holds "the /api/orders endpoint" | stakeholders interview | exit 1 · a line naming Scope and "/api/orders" · the same error · no stakeholders folder created (a product route of two segments is refused like a path) |
| B3 | boundary | the S1 draft whose Scope holds "the /sdd propose command", "the /checkout page" and "open 24/7" | stakeholders interview | exit 0 · interview.md written (a path of one segment and a word not starting with "/" are not private details) |

### REQ-STK-003 Take in a stakeholder's return file
When the product owner runs `stakeholders return <file>` on an open feature or
hardening change (draft or clarifying) that has an interview file and whose
stakeholder round is not closed (REQ-STK-007), and the file is text (UTF-8 with no NUL byte)
whose first line starting "Change:" names that change, whose first line
starting "Stakeholder:" names a label of 1 to 40 lowercase letters, digits
and hyphens, and which holds at least one point line (a line starting "- P",
one or more digits and a space) with point IDs that are unique, sdd.py shall
copy it byte-for-byte to `stakeholders/returns/<label>.md` in the change's
folder, record the label and a fingerprint of the file under
`stakeholder_returns` in the change's front matter, and print "<id>: stored
the return of <label> (<n> points)", recording the source file's path
nowhere and taking nothing else from the file; the same file given again is
reported as "<id>: the return of <label> is already stored, unchanged", with
no file changed; once the round is closed it refuses every file, the one
already stored included, storing nothing and reading no file ("the
stakeholder round is closed: no return is taken after the product owner's
cut-off; its input can start a new draft change (sdd new)", checked after the
interview file); it refuses, storing nothing, a return holding a line that,
leading spaces removed, starts with "-" or "*", a space, "P" or "p" and a
digit but is not a point line ("line <number> looks like a point but is not
written '- P<n> <text>'", the line counted from 1), a label whose
`stakeholders/returns/<label>.md` exists but is not recorded
("stakeholders/returns/<label>.md exists but is not a recorded return", the
file never overwritten), and a copy or front matter that cannot be written
("cannot write <path>", a copy made before a failed front matter write
removed).

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft after `stakeholders interview`, and a return from finance with P1 and P2 in a download folder | stakeholders return <that file> | exit 0 · stakeholders/returns/finance.md is byte-for-byte the given file · front matter `stakeholder_returns` names finance with the file's fingerprint · the output is "0050-guest-checkout: stored the return of finance (2 points)" · the source file's folder appears in no file of the change · the source file is unchanged |
| S2 | happy | the S1 change, then a return from support with P1 | stakeholders return <that file> | exit 0 · returns/finance.md and returns/support.md both stored · `stakeholder_returns` names finance and support · finance.md unchanged |
| N1 | validation | the S1 draft after `stakeholders interview` | stakeholders return missing.md (no such file) | exit 1 · error "cannot read missing.md" · nothing stored · no returns folder created |
| N2 | validation | a return naming change 0049-other with P1 | stakeholders return <that file> | exit 1 · error "the return file is for change 0049-other, not 0050-guest-checkout" · nothing stored |
| N13 | validation | a return with the line "Stakeholder: finance" and P1 and no line starting "Change:" | stakeholders return <that file> | exit 1 · error "the return file names no change" · nothing stored |
| N3 | validation | a return with the line "Change: 0050-guest-checkout" and P1 and no line starting "Stakeholder:" | stakeholders return <that file> | exit 1 · error "the return file names no stakeholder" · nothing stored |
| N4 | validation | a return labelled "Finance Team" with P1 | stakeholders return <that file> | exit 1 · error "stakeholder label 'Finance Team': use 1 to 40 lowercase letters, digits and hyphens" · nothing stored |
| N5 | validation | a return from finance with no point line | stakeholders return <that file> | exit 1 · error "the return file holds no input point" · nothing stored |
| N6 | validation | a return from finance with two point lines "- P1 …" | stakeholders return <that file> | exit 1 · error "point P1 is listed twice in the return file" · nothing stored |
| N7 | validation | a binary file (a PNG image) | stakeholders return <that file> | exit 1 · error "the return file is not text" · nothing stored |
| N14 | validation | a return from finance with P1 whose text holds the byte 0xE9 (Latin-1 "é", not UTF-8) | stakeholders return <that file> | exit 1 · error "the return file is not text" · nothing stored |
| N15 | validation | a return from finance whose line 3 is "- P1 guests pay online" and line 4 is "- P2: guests pay by card" | stakeholders return <that file> | exit 1 · error "line 4 looks like a point but is not written '- P<n> <text>'" · nothing stored |
| N16 | validation | a return from finance whose line 3 is "- P1 guests pay online" and line 4 is "  * p2 guests pay by card" | stakeholders return <that file> | exit 1 · error "line 4 looks like a point but is not written '- P<n> <text>'" · nothing stored |
| N8 | state | the S1 change, then a second, different return from finance | stakeholders return <that file> | exit 1 · error "a return from finance is already stored: a corrected return needs its own label" · returns/finance.md byte-for-byte unchanged · front matter unchanged |
| N9 | state | the S1 draft with no interview file | stakeholders return <a return from finance> | exit 1 · error "no stakeholder round: write the interview file first (sdd stakeholders interview)" · nothing stored |
| N11 | state | a standard feature change at spec-approved with an interview file | stakeholders return <a return from finance> | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" · nothing stored |
| N20 | state | the S1 change, then `stakeholders close`, then a return from support with P1 | stakeholders return <that file> | exit 1 · error "the stakeholder round is closed: no return is taken after the product owner's cut-off; its input can start a new draft change (sdd new)" · no returns/support.md · `stakeholder_returns` names finance only · proposal.md byte-for-byte unchanged |
| N21 | state | the N20 change, then the finance file given again, byte-for-byte identical | stakeholders return <that file> | exit 1 · the same closed error (not "already stored, unchanged") · no file of the change changed |
| N17 | state | the S1 draft after `stakeholders interview`, a file put by hand at stakeholders/returns/finance.md, no return recorded | stakeholders return <a return from finance> | exit 1 · error "stakeholders/returns/finance.md exists but is not a recorded return" · the hand-put file byte-for-byte unchanged · front matter unchanged |
| N18 | dependency | the S1 draft after `stakeholders interview`, its stakeholders folder read-only | stakeholders return <a return from finance> | exit 1 · error "cannot write specs/changes/0050-guest-checkout/stakeholders/returns/finance.md" · nothing stored · front matter unchanged |
| N19 | dependency | the S1 draft after `stakeholders interview`, its proposal.md read-only | stakeholders return <a return from finance> | exit 1 · error "cannot write specs/changes/0050-guest-checkout/proposal.md" · no stakeholders/returns/finance.md left behind · proposal.md byte-for-byte unchanged |
| N12 | dependency | the given path is a folder | stakeholders return <that folder> | exit 1 · error "cannot read <that folder>" · nothing stored |
| B1 | boundary | a return labelled with 40 characters "a" | stakeholders return <that file> | exit 0 · stored under that label |
| B2 | boundary | a return labelled with 41 characters "a" | stakeholders return <that file> | exit 1 · the label error · nothing stored |
| B3 | boundary | a return from finance with exactly one point P1 | stakeholders return <that file> | exit 0 · "(1 points)" in the output · stored |
| B4 | boundary | the S1 change, then the same finance file given again, byte-for-byte identical | stakeholders return <that file> | exit 0 · the output is "0050-guest-checkout: the return of finance is already stored, unchanged" · no file of the change changed |

- N/A access: sdd.py runs locally with no users or roles; receiving the email is the product owner's, outside sdd.py

### REQ-STK-004 Check reconciles every stored stakeholder point
While a change's front matter records stored returns (REQ-STK-003), `check`,
and so every gate that runs it, shall report an error for a recorded return
whose file is missing from `stakeholders/returns/` or no longer matches its
recorded fingerprint, and shall read the `## Stakeholder input` table
(`| Point | Input | Disposition |`) in the change's main file and report an
error for a stored point with no row (`<label>.P<n>`, compared with the case
ignored), a point with two rows, a row naming no stored point, a row with an
empty Input cell, a disposition other than `merged`, `conflict`,
`decided: <the product owner's decision>` or `drift: <change id>`, a
`conflict` row (open until the product owner decides it), a `decided:` row
with no decision text, a `drift:` row naming the change itself or no change
in specs/changes/ or specs/archive/, a missing section and a table without
the header; two points may name the same drift change, and a change with no
recorded return is not checked.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft with returns from finance (P1, P2) and support (P1), its table holding finance.P1 "merged", finance.P2 "decided: guests pay by card only" and support.P1 "drift: 0051-gift-cards", each with its input text, change 0051-gift-cards existing | check | no stakeholder error |
| N1 | validation | the S1 table without the support.P1 row | check | exit 1 · error "stakeholder point support.P1 has no row in ## Stakeholder input: no point may be dropped" · no file changed |
| N2 | validation | the S1 table with finance.P2 "conflict" | check | exit 1 · error "stakeholder point finance.P2 is an open conflict: the product owner decides it (decided: <decision>)" · no file changed |
| N3 | validation | the S1 table with support.P1 "drift: 0099-nothing" and no such change | check | exit 1 · error "stakeholder point support.P1: drift change 0099-nothing does not exist" · no file changed |
| N13 | validation | the S1 table with support.P1 "drift: 0050-guest-checkout" | check | exit 1 · error "stakeholder point support.P1: drift must name another change" · no file changed |
| N4 | validation | the S1 table with an extra row finance.P9 | check | exit 1 · error "row finance.P9 names no point of a stored return" · no file changed |
| N5 | validation | the S1 table with two finance.P1 rows | check | exit 1 · error "stakeholder point finance.P1 has two rows" · no file changed |
| N14 | validation | the S1 table with the row "\| finance.P1 \| \| merged \|" | check | exit 1 · error "stakeholder point finance.P1 has no input text" · no file changed |
| N6 | validation | the S1 table with finance.P1 "maybe" | check | exit 1 · error "stakeholder point finance.P1: unknown disposition 'maybe' (merged, conflict, decided: …, drift: …)" · no file changed |
| N7 | validation | the S1 table with finance.P2 "decided:" and nothing after it | check | exit 1 · error "stakeholder point finance.P2: 'decided:' needs the product owner's decision" · no file changed |
| N8 | validation | the S1 change with no ## Stakeholder input section | check | exit 1 · error "missing '## Stakeholder input' section: reconcile the stakeholder returns" · no file changed |
| N9 | validation | the S1 table with the header "\| Point \| Disposition \|" | check | exit 1 · error "the Stakeholder input table needs the header \| Point \| Input \| Disposition \|" · no file changed |
| N11 | state | the S1 change with returns/support.md deleted and its support.P1 row deleted | check | exit 1 · error "the return of support is missing: a stored return is preserved with the change" · no file changed |
| N12 | state | the S1 change with the P2 line deleted from returns/finance.md and the finance.P2 row deleted | check | exit 1 · error "the return of finance changed since it was stored: a stored return is kept as given" · no file changed |
| N10 | state | the S1 change at spec-approved (its round closed before the intent approval), then its support.P1 row deleted | check | exit 1 · the "has no row" error for support.P1 · the spec lock error (REQ-PRP-002) · no file changed |
| S2 | state | the S1 table with support.P1 "drift: 0051-gift-cards", that change archived to specs/archive/ | check | no stakeholder error |
| B1 | boundary | the S1 draft with no stakeholders folder and no ## Stakeholder input section | check | no stakeholder error (unchanged behavior) |
| B2 | boundary | the S1 draft after `stakeholders interview`, no return stored, no ## Stakeholder input section | check | no stakeholder error (the product owner may move on without any return) |
| B3 | boundary | the S1 table with its rows in another order and the point written "Finance.p1" | check | no stakeholder error (point IDs compare case-insensitively) |
| B4 | boundary | the S1 table with finance.P1 and support.P1 both "drift: 0051-gift-cards" | check | no stakeholder error (one draft change may record an item two stakeholders raised) |

- N/A dependency: it reads only the change's own files and the names of the change folders, which check already loads
- N/A access: sdd.py runs locally with no users or roles; that the decisions are the product owner's is governed by the agent rules

### REQ-STK-005 The intent approval waits for the close and the reconciliation
If a change that has had a stakeholder round (an interview file in its
stakeholders folder, or a return recorded in its front matter) holds no
"returns closed" row (REQ-STK-007), or its front matter records stored returns
and the check of REQ-STK-004 reports any error, then `approve intent` shall,
when no refusal of REQ-APR-008 comes first, refuse it with, for an open round,
the error "intent approval refused: the stakeholder round is still open: when
the product owner says every return is in, close it (sdd stakeholders close)",
the reconciliation not checked, and otherwise the errors of REQ-STK-004 and
the error "intent approval refused: the stakeholder input is not reconciled",
and change no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | state | the REQ-STK-004.N2 change (finance.P2 an open conflict), its round closed | approve intent --evidence "ok (operator)" | exit 1 · the output has the open-conflict error · error "intent approval refused: the stakeholder input is not reconciled" · no "intent" row · proposal.md is byte-for-byte unchanged |
| N2 | state | the REQ-STK-004.N1 change (support.P1 has no row), its round closed | approve intent --evidence "ok (operator)" | exit 1 · the output has the "has no row" error · the same refusal · no "intent" row · proposal.md is byte-for-byte unchanged |
| N3 | state | the REQ-STK-004.N8 change (no ## Stakeholder input section), its round closed | approve intent --evidence "ok (operator)" | exit 1 · the missing-section error · the same refusal · no "intent" row · proposal.md is byte-for-byte unchanged |
| N4 | state | the REQ-STK-004.N11 change (the return of support missing), its round closed | approve intent --evidence "ok (operator)" | exit 1 · the output has "the return of support is missing: a stored return is preserved with the change" · the same refusal · no "intent" row · proposal.md is byte-for-byte unchanged |
| N5 | state | the REQ-STK-004.N2 change without its must-never row, its round closed | approve intent --evidence "ok (operator)" | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" and the open-conflict error · error "intent approval refused: the interview is not covered" (the REQ-APR-008 refusal comes first) · no "intent" row · proposal.md is byte-for-byte unchanged |
| B1 | boundary | the REQ-STK-004.S1 change, its round closed | approve intent --evidence "Approve intent (operator, chat)" | exit 0 · one "intent" row · the intent is locked as REQ-APR-009 says, the Stakeholder input table with it · returns/finance.md and returns/support.md byte-for-byte unchanged |
| B2 | boundary | the S1 draft after `stakeholders interview` and `stakeholders close`, no return stored | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row |
| N6 | state | the S1 draft after `stakeholders interview`, no return stored, its round not closed | approve intent --evidence "ok (operator)" | exit 1 · error "intent approval refused: the stakeholder round is still open: when the product owner says every return is in, close it (sdd stakeholders close)" · no "intent" row · proposal.md byte-for-byte unchanged |
| N7 | state | the REQ-STK-004.N2 change (finance.P2 an open conflict), its round not closed | approve intent --evidence "ok (operator)" | exit 1 · the open-round error · the output has no stakeholder point line (the reconciliation is not checked while the round is open) · no "intent" row · proposal.md byte-for-byte unchanged |
| N8 | state | the N6 draft without its must-never row | approve intent --evidence "ok (operator)" | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" · error "intent approval refused: the interview is not covered" (the REQ-APR-008 refusal comes first) · no "intent" row · proposal.md byte-for-byte unchanged |
| B3 | boundary | the S1 draft with no stakeholders folder | approve intent --evidence "ok (operator)" | exit 0 · one "intent" row (unchanged behavior) |

### REQ-STK-006 A stakeholder round needs the intent approval before the spec
If a change that has had a stakeholder round (an interview file in its
stakeholders folder, or a return recorded in its front matter) holds no
"intent" row, then `approve spec`, and `approve plan` for a mini change,
shall refuse it with the error "<gate> approval refused: the stakeholder
round needs the product owner's intent approval first (sdd approve intent)",
checked after the status and ultra checks and before the change's check, and
change no file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | state | the REQ-STK-001.S1 draft after `stakeholders interview`, otherwise ready for the spec gate, no "intent" row | approve spec --evidence "ok (operator)" | exit 1 · error "spec approval refused: the stakeholder round needs the product owner's intent approval first (sdd approve intent)" · status stays draft · no "spec" row · proposal.md is byte-for-byte unchanged |
| N2 | state | the REQ-STK-001.S2 mini draft after `stakeholders interview`, otherwise ready for the plan gate, no "intent" row | approve plan --evidence "ok (operator)" | exit 1 · error "plan approval refused: the stakeholder round needs the product owner's intent approval first (sdd approve intent)" · status stays draft · no "plan" row · spec.md is byte-for-byte unchanged |
| N3 | state | the N1 draft with a return from finance recorded and reconciled, then stakeholders/interview.md deleted | approve spec --evidence "ok (operator)" | exit 1 · the same spec refusal · status stays draft · no "spec" row · proposal.md is byte-for-byte unchanged |
| N4 | state | the N1 draft | approve spec --ultra --evidence "ok (operator)" | exit 1 · error "an ultra approval needs the operator's intent approval first (sdd.py approve intent)" (the ultra check comes first) · no "spec" row · proposal.md is byte-for-byte unchanged |
| S1 | happy | the N1 draft after `stakeholders close` and `approve intent` | approve spec --evidence "ok (operator)" | exit 0 · status spec-approved · Approvals hold "intent", then "spec" |
| B1 | boundary | a standard feature draft with no stakeholders folder and no "intent" row, ready for the spec gate | approve spec --evidence "ok (operator)" | exit 0 · status spec-approved (unchanged behavior) |

### REQ-STK-007 The product owner closes the stakeholder round
When the product owner says every return is in and `stakeholders close
--evidence "<their words, where and when>"` runs on an open feature or
hardening change (draft or clarifying) that has an interview file, sdd.py
shall record a row with the gate "returns closed" and that evidence in the
change's `## Approvals`, leave the status, the stored returns and the front
matter unchanged, and print "<id>: stakeholder round closed (<n> returns
stored): no further return is taken"; from then on the round is closed
(REQ-STK-001, REQ-STK-003, REQ-STK-005); a second close is reported as "<id>:
the stakeholder round is already closed, unchanged" with no file changed; it
checks, in this order, the evidence (empty or spaces only: "closing the
stakeholder round needs --evidence: the product owner's words and where they
were given"), the status and the type (the errors of REQ-STK-001) and the
interview file (the error of REQ-STK-003.N9), each refusing with no file
changed.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft after `stakeholders interview` and a return from finance stored | stakeholders close --evidence "All returns are in, start the reconciliation (product owner, chat, 2026-12-04)" | exit 0 · one "returns closed" row in ## Approvals with that evidence · the output is "0050-guest-checkout: stakeholder round closed (1 returns stored): no further return is taken" · status stays draft · no "intent" row · front matter and returns/finance.md byte-for-byte unchanged |
| N1 | validation | the S1 draft after `stakeholders interview` | stakeholders close --evidence "" | exit 1 · error "closing the stakeholder round needs --evidence: the product owner's words and where they were given" · no "returns closed" row · proposal.md byte-for-byte unchanged |
| N2 | state | the S1 draft with no interview file | stakeholders close --evidence "ok (product owner)" | exit 1 · error "no stakeholder round: write the interview file first (sdd stakeholders interview)" · no "returns closed" row · proposal.md byte-for-byte unchanged |
| N3 | state | a standard feature change at spec-approved with an interview file | stakeholders close --evidence "ok (product owner)" | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" · no "returns closed" row · status stays spec-approved · proposal.md byte-for-byte unchanged |
| S2 | state | the S1 change, then the same command with the evidence "again (product owner)" | stakeholders close --evidence "again (product owner)" | exit 0 · the output is "0050-guest-checkout: the stakeholder round is already closed, unchanged" · still one "returns closed" row, with the first evidence · proposal.md byte-for-byte unchanged |
| B1 | boundary | the S1 draft after `stakeholders interview`, no return stored | stakeholders close --evidence "Nobody replied, go ahead (product owner, chat)" | exit 0 · one "returns closed" row · the output is "0050-guest-checkout: stakeholder round closed (0 returns stored): no further return is taken" |

- N/A dependency: it writes only the change's main file, as the approvals do
- N/A access: sdd.py runs locally with no users or roles; that the words are the product owner's is governed by the agent rules

### REQ-APR-008 [MODIFIED] The operator approves the documented intent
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

### REQ-APR-009 [MODIFIED] The approved intent is locked until an amendment is approved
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

### REQ-PRP-002 [MODIFIED] Topics, terms and stakeholder input are locked with the spec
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

## Known gaps
- The private-details check finds absolute paths of two or more segments, home-folder and drive paths, email addresses and fenced code blocks only, and a product route of two or more segments such as "/api/orders" is refused like a path (the product owner rewords it before writing the file again): a one-segment path such as "/checkout", personal names, relative paths, inline code and other private text are not detected; the agent shows the file to the product owner before it is sent (stakeholders).
- sdd.py does not know who was sent the interview file: the list of stakeholders who did not reply is written in the final intent by the agent, from the product owner's word, and is not checked (stakeholders).
- A corrected return from a stakeholder whose return is already stored needs its own label, such as "finance-2"; the first return stays as it is (stakeholders).
- sdd.py does not check that a return file is the reply to the interview file currently written: a return to an earlier version of the file is taken in like any other (stakeholders).
- sdd.py does not check that a "merged" point was really merged into the intent, nor that a point marked "merged" was not in conflict; that is the reconciliation dialogue's, governed by the agent rules (stakeholders).
- A file put in stakeholders/returns/ by hand, not through `stakeholders return`, is not recorded, read or checked; a return given later under its label is refused, never overwriting it (stakeholders).
- sdd.py checks only that a drift change exists and is another change, not that it was created for that point; the agent creates it with `sdd new` during the reconciliation (stakeholders).
