<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Get the next free ID with
`sdd.py next-req <PREFIX>`. Locked at the spec gate (mini: the plan gate). -->

## Requirements

### REQ-STK-001 [MODIFIED] Write the stakeholder interview file
When the product owner runs `stakeholders interview` on an open feature or
hardening change (draft or clarifying) that holds no "intent" row, whose
stakeholder round is not closed (REQ-STK-007), whose Intent and Scope hold text, whose topics check passes (REQ-PRP-001) and
whose text holds no private detail (REQ-STK-002), sdd.py shall write the file `stakeholders/interview.md` in the change's
folder, holding the change's ID and title, the shipped stakeholder interview
instructions under the heading "## Interview instructions" (one generic
interview for every stakeholder, REQ-STK-008 to REQ-STK-010, ending with the return file's layout of
REQ-STK-003 and its line "Change: <id>"), the change's Intent, Scope,
Topics and Terms with comments removed and open clarification markers kept
as written, the Topics as topic and answer only, without the "stakeholders"
row, and the Terms as term and meaning only, then the app's context taken
from the specs: the constitution's Vision under the heading "## Vision", with
comments removed, unless it is then empty or reads "declined" as the
constitution's checks read it (any case, spaces folded, one final period
allowed), and, for each
capability named in the change's front matter, in that order, whose living
spec `specs/capabilities/<name>/spec.md` holds at least one requirement, a
part "## Current behavior (<name>)" with one line "- <title>" per
requirement, its title without its ID, in the living spec's order, then
print "<id>: wrote specs/changes/<id>/stakeholders/interview.md: send it to
each stakeholder"; a second run writes the file again from the current text;
it checks, in this order, the status, the "intent" row, the type and the
close of the round ("the stakeholder round is closed: the interview file is
not written again"), each refusing with its own error and printing nothing
else, then the change's capabilities line and the reading of the
constitution and of each named living spec that exists ("interview file not
written: cannot read <path>"), refusing on the first that fails with its own
error and printing nothing else, then the Intent, the Scope, the topics and
the private details, printing the topic lines and the private-detail lines
of every one of these four that fails and the error of the first.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft with a Terms row "hold" meaning "a booking kept for 15 minutes" | stakeholders interview | exit 0 · stakeholders/interview.md exists in the change folder · it holds "0050-guest-checkout", the title, the heading "## Interview instructions" followed later by the line "Change: 0050-guest-checkout", the Intent text, the Scope text, each topic with its answer and the term "hold" with its meaning · the output is "0050-guest-checkout: wrote specs/changes/0050-guest-checkout/stakeholders/interview.md: send it to each stakeholder" · proposal.md is byte-for-byte unchanged |
| S5 | happy | the S1 draft naming checkout=CHK, in a project whose constitution's Vision reads "A booking service for small venues and their customers." and whose living spec checkout holds REQ-CHK-001 "Pay by card" then REQ-CHK-002 "Refund a guest order" | stakeholders interview | exit 0 · interview.md holds, after the Terms, the heading "## Vision" followed by "A booking service for small venues and their customers.", then the heading "## Current behavior (checkout)" followed by the lines "- Pay by card" and "- Refund a guest order" in that order · it holds neither "REQ-CHK-001" nor "REQ-CHK-002" · the output is the line of S1 · the constitution and the living spec are byte-for-byte unchanged |
| S6 | happy | the S5 project with a second living spec accounts holding REQ-ACC-001 "Sign in", and the S1 draft naming checkout=CHK, accounts=ACC | stakeholders interview | exit 0 · interview.md holds "## Current behavior (checkout)" with its two lines, then "## Current behavior (accounts)" with the line "- Sign in" |
| N9 | validation | the S1 draft without its must-never row whose Scope holds "logs under /Users/ana/app/logs" | stakeholders interview | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" and a line naming Scope and "/Users/ana/app/logs" · error "interview file not written: the interview is not covered" · no error "interview file not written: remove the private details first" · no stakeholders folder created |
| N10 | state | a standard defect change at spec-approved with no "intent" row | stakeholders interview | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" (the status comes before the type) · no stakeholders folder created · status stays spec-approved |
| S2 | happy | a mini hardening draft with covered topics, an Intent and a Scope | stakeholders interview | exit 0 · stakeholders/interview.md exists in the change folder with the Intent and Scope of spec.md · spec.md is byte-for-byte unchanged |
| N1 | validation | the S1 draft whose Intent holds only the template comment | stakeholders interview | exit 1 · error "interview file not written: the Intent section is empty" · no stakeholders folder created |
| N2 | validation | the S1 draft whose Scope holds only the template comment | stakeholders interview | exit 1 · error "interview file not written: the Scope section is empty" · no stakeholders folder created |
| N7 | validation | the S1 draft without its must-never row | stakeholders interview | exit 1 · the output has "topic must-never is not covered: answer it or write N/A: <reason>" · error "interview file not written: the interview is not covered" · no stakeholders folder created |
| N8 | validation | the S1 draft with no Topics section | stakeholders interview | exit 1 · the output has "missing '## Topics' section: record the proposal interview" · error "interview file not written: the interview is not covered" · no stakeholders folder created |
| N12 | validation | the S1 draft whose front matter reads "capabilities: Check Out=CHK" | stakeholders interview | exit 1 · error "capability name 'Check Out' must use lowercase letters, digits and hyphens" · no stakeholders folder created · proposal.md is byte-for-byte unchanged |
| N3 | state | the S1 draft after `approve intent` | stakeholders interview | exit 1 · error "the intent is already approved: a stakeholder round comes before the intent approval" · no stakeholders folder created · still one "intent" row |
| N4 | state | a standard feature change at spec-approved with no "intent" row | stakeholders interview | exit 1 · error "change is 'spec-approved': a stakeholder round applies to an open change (draft or clarifying)" · no stakeholders folder created · status stays spec-approved |
| N5 | state | a standard defect draft with its Defect section filled in | stakeholders interview | exit 1 · error "a stakeholder round is for feature and hardening changes" · no stakeholders folder created |
| N11 | state | the S1 draft after `stakeholders interview` and `stakeholders close` | stakeholders interview | exit 1 · error "the stakeholder round is closed: the interview file is not written again" · interview.md byte-for-byte unchanged · proposal.md byte-for-byte unchanged |
| N6 | dependency | the S1 draft whose change folder is read-only | stakeholders interview | exit 1 · error "cannot write specs/changes/0050-guest-checkout/stakeholders/interview.md" · no interview file · proposal.md is byte-for-byte unchanged |
| N13 | dependency | the S5 draft after a first `stakeholders interview`, then its living spec checkout made unreadable | stakeholders interview | exit 1 · error "interview file not written: cannot read specs/capabilities/checkout/spec.md" · interview.md is byte-for-byte as the first run wrote it · proposal.md is byte-for-byte unchanged |
| N14 | dependency | the S1 draft in a project whose constitution is unreadable | stakeholders interview | exit 1 · error "interview file not written: cannot read specs/constitution.md" · no stakeholders folder created |
| N15 | dependency | the S5 draft whose Intent holds only the template comment and whose living spec checkout is unreadable | stakeholders interview | exit 1 · error "interview file not written: cannot read specs/capabilities/checkout/spec.md" · no line about the Intent · no stakeholders folder created |
| S3 | state | the S1 draft after a first `stakeholders interview`, then one Scope line edited | stakeholders interview | exit 0 · interview.md holds the edited Scope line and not the old one · nothing else in the change folder changed |
| S7 | state | the S5 draft after a first `stakeholders interview`, then REQ-CHK-003 "Pay by voucher" added to the living spec checkout | stakeholders interview | exit 0 · interview.md holds the line "- Pay by voucher" after "- Refund a guest order" |
| S4 | state | the S1 draft at clarifying | stakeholders interview | exit 0 · interview.md written · status stays clarifying |
| B1 | boundary | the S1 draft whose "stakeholders" topic answers "finance and support", whose "why" source is "ana@example.com" and whose "users" source is "Jo Rivera" | stakeholders interview | exit 0 · interview.md holds neither "finance and support" nor "ana@example.com" nor "Jo Rivera" |
| B2 | boundary | the S1 draft with no Terms section, an Open questions entry and an Approvals table | stakeholders interview | exit 0 · interview.md has no Terms part · it holds neither the Open questions entry nor the Approvals table nor the front matter |
| B3 | boundary | the S1 draft whose Intent holds an HTML comment "internal note" | stakeholders interview | exit 0 · interview.md does not hold "internal note" |
| B4 | boundary | the S1 draft whose Scope holds one open clarification marker (the question "guests too?") | stakeholders interview | exit 0 · interview.md holds the question "guests too?" · proposal.md is byte-for-byte unchanged |
| B5 | boundary | the S5 draft in a project whose constitution's Vision reads "Declined." | stakeholders interview | exit 0 · interview.md has no "## Vision" heading and does not hold "Declined." · it holds "## Current behavior (checkout)" |
| B6 | boundary | the S5 draft in a project whose constitution's Vision holds only a comment "fill in at init" | stakeholders interview | exit 0 · interview.md has no "## Vision" heading and does not hold "fill in at init" |
| B7 | boundary | the S5 draft whose constitution's Vision holds "A booking service." and a comment "draft wording" | stakeholders interview | exit 0 · interview.md holds "A booking service." under "## Vision" and does not hold "draft wording" |
| B8 | boundary | the S5 draft in a project whose constitution has no Vision heading | stakeholders interview | exit 0 · interview.md has no "## Vision" heading · it holds "## Current behavior (checkout)" |
| B9 | boundary | the S1 draft naming gift-cards=GFT, with no folder specs/capabilities/gift-cards | stakeholders interview | exit 0 · interview.md has no "## Current behavior (gift-cards)" heading · no folder specs/capabilities/gift-cards created |
| B11 | boundary | the S5 project and a draft whose front matter has an empty capabilities line ("capabilities:") | stakeholders interview | exit 0 · interview.md holds the "## Vision" part · it has no "## Current behavior" part · no error printed |
| B10 | boundary | the S5 draft whose living spec checkout holds no requirement heading outside a comment, and one "### REQ-CHK-009 Old rule" inside a comment | stakeholders interview | exit 0 · interview.md has no "## Current behavior (checkout)" heading and does not hold "Old rule" |

- N/A access: sdd.py runs locally with no users or roles; sending the file is the product owner's, outside sdd.py

### REQ-STK-002 [MODIFIED] The interview file never carries private details
If the text the interview file would take from the change or from the
project's specs (the title, Intent, Scope, Topics, Terms, Vision and
requirement titles of REQ-STK-001) holds an absolute
or home-folder path (a word, once leading quotes, brackets and backticks are
removed, that starts with "/" and has at least two path segments, such as
"/Users/ana/app" or "/etc/hosts", starts with "~/", such as "~/notes", or
starts with a drive letter and ":\", such as "C:\work"), an email address (a
word holding local@domain with a dot in the domain), or a fenced code block,
then `stakeholders interview` shall print one line per finding naming its
section (Title, Intent, Scope, Topics, Terms, Vision or "Current behavior
(<name>)", in that order) and the text found (for a fenced code block, the words "fenced code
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
| N9 | validation | the S1 draft in a project whose constitution's Vision holds "notes in /Users/ana/vision" | stakeholders interview | exit 1 · the line "private detail in Vision: /Users/ana/vision" · the same error · no stakeholders folder created · the constitution is byte-for-byte unchanged |
| N10 | validation | the S5 draft whose living spec checkout holds the requirement title "Export to ~/reports" | stakeholders interview | exit 1 · the line "private detail in Current behavior (checkout): ~/reports" · the same error · no stakeholders folder created · the living spec is byte-for-byte unchanged |
| N11 | validation | the S1 draft in a project whose constitution's Vision holds a fenced code block whose first line of content is "make deploy" | stakeholders interview | exit 1 · a line naming Vision, "fenced code block" and "make deploy" · the same error · no stakeholders folder created |
| N6 | state | the S1 draft after a first `stakeholders interview`, then "/Users/ana/app" added to its Scope | stakeholders interview | exit 1 · the same error · interview.md is byte-for-byte as the first run wrote it |
| N12 | state | the S5 draft after a first `stakeholders interview`, then "ops@example.com" added to its constitution's Vision | stakeholders interview | exit 1 · a line naming Vision and "ops@example.com" · the same error · interview.md is byte-for-byte as the first run wrote it |
| B1 | boundary | the S1 draft whose Scope holds "and/or", "specs/changes" in backticks and the link "https://example.com/help" | stakeholders interview | exit 0 · interview.md written (none of these is a private detail) |
| B2 | boundary | the S1 draft whose Scope holds both "/Users/ana/app" and "bo@example.com" | stakeholders interview | exit 1 · two finding lines, one for each · the same error · no stakeholders folder created |
| B4 | boundary | the S1 draft whose Scope holds "the /api/orders endpoint" | stakeholders interview | exit 1 · a line naming Scope and "/api/orders" · the same error · no stakeholders folder created (a product route of two segments is refused like a path) |
| B3 | boundary | the S1 draft whose Scope holds "the /sdd propose command", "the /checkout page" and "open 24/7" | stakeholders interview | exit 0 · interview.md written (a path of one segment and a word not starting with "/" are not private details) |
| B5 | boundary | the S5 draft whose constitution's Vision holds "open 24/7 for venues" and whose living spec checkout holds the title "Pay by card and/or voucher" | stakeholders interview | exit 0 · interview.md written with both texts (neither is a private detail) |
| B6 | boundary | the S5 draft whose Scope holds "/Users/ana/app" and whose living spec checkout holds the title "Export to ~/reports" | stakeholders interview | exit 1 · two finding lines, the Scope line first, then the "Current behavior (checkout)" line · the same error · no stakeholders folder created |

### REQ-STK-008 The interview file recommends the model and effort
The interview instructions that `stakeholders interview` writes shall open,
before their first step, with a recommendation of the model and effort to run
the interview on, naming no model version: the most capable model the chat
offers, with extended thinking or the highest reasoning effort, never a small
or fast model.

Each scenario of REQ-STK-008 to REQ-STK-010 names, in quotes, the phrases its
test finds in the instructions (case ignored); the wording around them is
free and is checked by review and the next pilot (constitution rule 1).

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft | stakeholders interview | exit 0 · in interview.md, between the heading "## Interview instructions" and its first "### " heading, the text holds "most capable model", "extended thinking", "reasoning effort" and "small or fast" |

- N/A validation: the recommendation is fixed shipped text and takes no input
- N/A state: the same text is written on every run, as REQ-STK-001.S3 shows
- N/A dependency: the file is written as REQ-STK-001 says, a failed write is REQ-STK-001.N6
- N/A boundary: one fixed recommendation, with nothing to count or limit
- N/A access: sdd.py runs locally with no users or roles

### REQ-STK-009 The interview asks about behaviors in the app's own context
The interview instructions that `stakeholders interview` writes shall steer
the interview to behaviors in the app's own context: they name the Vision and
current behavior parts as what the chat knows about the app, and as a partial
list, open with behavior questions, keep the eight question areas as the
chat's checklist, draw every use-case example in a question and every
situation the chat makes up from the context in the file, have a point that
matches a listed behavior checked against it and a point that matches none
recorded as given, never telling the stakeholder the app lacks a behavior,
and welcome behaviors as examples of intent while keeping fields, screens and
exact values out.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions in interview.md hold "from the project's specs" and "what the app already does" |
| S2 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "what it must never do" and "a recent situation", before the first mention of "checklist" |
| S3 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "checklist" and "near the end" · they name the eight areas: "matters most", "missing", "change", "never happen", "success", "constraints", "open question" and "anything else" |
| S4 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "never a random use case" · they hold none of the six example sentences of the earlier interview: "Faster checkout means fewer calls to us about lost carts", "Refunds for guest orders are not mentioned", "Guests should not be able to pay on delivery", "A guest's card is charged twice", "Support gets no more calls than today", "The payment provider's contract ends in March" · the label suggestions ("finance", "support", "store-ops") and the privacy rewordings ("the finance lead") stay |
| S5 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "react to" and "in their own words" |
| S6 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "already covered by" and "changed to" |
| S8 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "partial", "recorded as given" and "never say the app lacks" |
| S7 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "when X happens, the app should Y" and "exact values" · they do not hold "Don't ask for rules" |
| B1 | boundary | the S1 draft naming gift-cards=GFT with no living spec, in a project whose constitution's Vision reads "declined" | stakeholders interview | exit 0 · interview.md has neither a "## Vision" nor a "## Current behavior" part · the instructions hold "from the Intent and the Scope" |

- N/A validation: the instructions are fixed shipped text and take no input
- N/A state: the same text is written on every run, as REQ-STK-001.S3 shows
- N/A dependency: the file is written as REQ-STK-001 says, a failed write is REQ-STK-001.N6
- N/A access: sdd.py runs locally with no users or roles

### REQ-STK-010 The interview follows up at the stakeholder's chosen depth
The interview instructions that `stakeholders interview` writes shall have
the chat, after each answer, offer a follow-up on a topic or area the answer
opens that is not covered, one or two per answer unless the stakeholder wants
more, keep a topic beyond that limit on its checklist and raise it later in
the interview, leave whether and how deep to go to the stakeholder, record a
topic left aside or not taken up before the read-back as an open point,
clear an ambiguous answer with the stakeholder before recording it, and see
every checklist area covered, skipped or left open before the points are
read back.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "follow-up" and "how deep" |
| S2 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "one or two follow-ups" and "later in the interview" |
| S3 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "left open" and "never drop" |
| S4 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "read two ways" |
| S5 | happy | the S1 draft | stakeholders interview | exit 0 · the instructions hold "covered, skipped or left open", before "read the list back" |
| B1 | boundary | the S1 draft after `stakeholders interview`, and a return from finance holding "- P1 Refunds for guest orders work like member refunds" and "- P2 Left open: refunds of gift card orders" | stakeholders return <that file> | exit 0 · the output is "0050-guest-checkout: stored the return of finance (2 points)" · returns/finance.md is byte-for-byte the given file (an open point uses the unchanged return layout) |

- N/A validation: the instructions are fixed shipped text and take no input
- N/A state: the same text is written on every run, as REQ-STK-001.S3 shows
- N/A dependency: the file is written as REQ-STK-001 says, a failed write is REQ-STK-001.N6
- N/A access: sdd.py runs locally with no users or roles

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- sdd.py writes the interview instructions but cannot check that a stakeholder's chat follows them (examples from the app, follow-ups, depth rules, behavior questions): the product owner sees the outcome in the return. (stakeholders)
- The recommended model and effort are advice in the file: sdd.py cannot see or enforce the model a stakeholder's chat runs on. (stakeholders)
- The app's context is the Vision and the requirement titles of the capabilities the change names: requirement statements, scenarios, known gaps and other capabilities are not carried, so the chat matches a point to current behavior from a title alone, and the instructions call the list partial. (stakeholders)
- A requirement title in a living spec holding a private detail blocks the interview file until a change rewords it; the living spec is never edited by hand. (stakeholders)
- A capability the change names with no living spec, or with no requirement, adds no part to the file and prints no note. (stakeholders)
- The behavior restatement during the reconciliation ("when X, the app should Y") is a method rule for the agent: nothing stores or checks it. (stakeholders)
