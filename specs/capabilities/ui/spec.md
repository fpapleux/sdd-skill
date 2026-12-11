---
capability: ui
prefix: UIK
---

# Capability: ui

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- The content of the standard (components, layout layer, templates, rules, lint configuration, catalog, gallery) is design work checked by review, not by sdd.py requirements. (0012-ui-standard)
- The gallery is not checked by sdd.py: the design approval does not prove the operator saw it. (0012-ui-standard)
- A design approval row is plain text: a forged row is not detected. (0012-ui-standard)
- A project that already has a UI but no UI record and no design approval row is not detected or upgraded; change 0018 covers it. (0012-ui-standard)
- Whether a change adds or changes a screen is judged by the agent from the method text (`method/ui.md`, propose step 5, init); sdd.py does not detect screens, and no gate, lint or report checks that a screen is built from the UI standard (operator, 2026-12-04: "Keep the default only"). (0041-ui-standard-by-default)
- The default itself (set up the UI standard first, build every screen from its catalog, ask before an opt-out, never decide on one alone) is method text, verified by review and a dogfood run, not by sdd.py requirements (project rule 1). (0041-ui-standard-by-default)
- The must-never "setup changes the approved theme or components without a design approval" rests on REQ-UIK-001 N4 ("this project already has a UI") and REQ-UIK-004, unchanged by this change. (0041-ui-standard-by-default)
- The opt-out is project-wide: a single change or screen cannot opt out on its own. (0041-ui-standard-by-default)
- The opt-out records no reason: the UI section holds only "declined". (0041-ui-standard-by-default)
- A constitution that declines the UI standard while a UI is set up is not reported as a contradiction; both lines show and the design checks apply as before. (0041-ui-standard-by-default)
- A "declined" not yet approved already shows in status; in an approved constitution the gates refuse until it is re-approved (REQ-APR-002), while a never-approved constitution blocks no gate (REQ-APR-002 S4) and status shows "constitution not approved" beside the declined line. (0041-ui-standard-by-default)
- Each composition still needs a detailed interaction contract and gallery (0045-bundled-ui-blocks)

## Change history
- 0012-ui-standard — Ship a UI standard that every SDD user interface is built from (2026-12-01): added REQ-UIK-001, added REQ-UIK-002, added REQ-UIK-003, added REQ-UIK-004, added REQ-UIK-005, added REQ-UIK-006
- 0041-ui-standard-by-default — The shadcn UI standard is the default for every screen (2026-12-04): added REQ-UIK-007, added REQ-UIK-008
- 0045-bundled-ui-blocks — Bundled UI blocks and their index (2026-12-10): added REQ-UIK-009, added REQ-UIK-010
- 0046-ui-theme-editor — Single project theme and theme editor (2026-12-11): added REQ-UIK-011, added REQ-UIK-012, added REQ-UIK-013, added REQ-UIK-014, added REQ-UIK-015, added REQ-UIK-016

## Requirements

### REQ-UIK-001 Set up a UI in a project
When the operator sets up a UI in a folder of an initialized project, sdd.py
shall write a Next.js app holding every shipped file, a design profile and a
UI record naming the folder, the SDD version and each shipped file's base
(its manifest fingerprint, which the written file must match), and print the files written and the command that installs the
app's packages; it shall not install them. Set-up is all or nothing: if it
stops part way, the project is unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project with no UI, SDD 1.2.0 installed | a UI is set up in folder "web" | exit 0 · "web" holds every file on the manifest · the UI record names "web" and version 1.2.0 · the output lists the files written and the install command |
| S2 | happy | an initialized project with no UI | a UI is set up in folder "web" | no package folder is created in "web" · no install command is run |
| N1 | validation | an initialized project with no UI | a UI is set up with no folder named | exit 1 · error "a folder is required" · no file written |
| N2 | validation | an initialized project with no UI | a UI is set up in "../web" or in an absolute path | exit 1 · error "folder must be inside the project" · no file written |
| N3 | validation | an initialized project with no UI and a folder "web" holding "notes.txt" | a UI is set up in folder "web" | exit 1 · error "web is not empty" · "web" holds only "notes.txt" · no UI record |
| N7 | validation | an initialized project with no UI and a file named "web" | a UI is set up in folder "web" | exit 1 · error "web is not a folder" · the file is unchanged · no UI record |
| N8 | validation | an initialized project with no UI | a UI is set up in folder "specs/web" | exit 1 · error "folder must be outside specs/" · no file written |
| N4 | state | a project with a UI already set up in "web" | a UI is set up in folder "app" | exit 1 · error "this project already has a UI" · no folder "app" · the UI record is unchanged |
| N5 | state | a folder with no specs/ | a UI is set up in folder "web" | exit 1 · error "not initialized" · no file written |
| N6 | dependency | an installed SDD whose manifest lists a file it doesn't ship | a UI is set up in folder "web" | exit 1 · error naming the missing shipped file · no folder "web" · no UI record |
| N9 | dependency | an installed SDD whose shipped button doesn't match its manifest fingerprint | a UI is set up in folder "web" | exit 1 · error naming the button's file as not matching the manifest · no folder "web" · no UI record |
| N10 | dependency | writing the 5th shipped file fails during set-up in "web" | set-up stops, then is run again | the first run exits 1 naming the file · no folder "web" · no UI record · the second run exits 0 |
| B1 | boundary | an initialized project with an empty folder "web" | a UI is set up in folder "web" | exit 0 · "web" holds every file on the manifest |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-UIK-002 Approve the design
When the operator approves the design, sdd.py shall record a design approval
row with the operator's evidence and the design fingerprint, write to the
design profile the record of every shipped file that differs from its base,
and clear the list of files to review.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a UI set up, its theme's primary color changed and the stock button edited | the design is approved with evidence "operator: approved" | exit 0 · a design row holds the evidence and a 12-hex-digit fingerprint · the record lists the stock button only · status shows no drift |
| S2 | happy | an approved design whose theme radius was then changed | the design is approved again | exit 0 · a "design (re-approval)" row with a new fingerprint · status shows no drift |
| N1 | validation | a UI with drift | the design is approved with no evidence | exit 1 · error "approval needs --evidence" · no row · the design profile is unchanged |
| N2 | state | an approved design with no change since | the design is approved | exit 1 · error "nothing changed since approval" · no new row · the design profile is unchanged |
| N3 | state | an initialized project with no UI | the design is approved | exit 1 · error "no UI is set up" · no file written |
| N4 | dependency | a UI whose design profile was deleted | the design is approved | exit 1 · error naming the missing design profile · no row written |
| N5 | dependency | design approval rows, the UI record deleted | the design is approved | exit 1 · the error says the UI record is missing · no row written · no file written |
| B1 | boundary | a UI just set up, nothing edited | the design is approved | exit 0 · a design row with a fingerprint · the record lists no shipped file |
| B2 | boundary | a UI with 3 edited stock components | the design is approved | exit 0 · the record lists those 3 components |

- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-UIK-003 Report design drift
The design fingerprint is the first 12 hex digits of a SHA-256 over the exact
bytes and paths of the UI record, the theme, the project's own components
and every shipped file that differs from its base. A project component is any
other file in the UI folder (kept removed-upstream and clash files included)
except page files, build output, the package lock, installed packages and OS
or editor junk (.DS_Store, swap and backup files); those never count. The design has drift when its fingerprint differs from the
last design approval, or none exists. While it has drift, status shall report
it and exit 0, and check shall report it as an error and exit 1; both shall
name each drifted item: the theme, a project component added, changed or
removed, a shipped file changed or removed, or the UI record. While design
approval rows exist and the UI record is missing, or either file can't be
read, both shall report it as drift naming that file, without crashing. With
drift, next shall print only "the design has unapproved changes: review the
gallery, then sdd approve design", as it does for a changed constitution and
after it.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved design, then the theme's primary color changed | status | the output says the design has unapproved changes and names the theme · status --json has design_drift true · exit 0 |
| S2 | happy | that drift and an active change | check | exit 1 · the error names the theme |
| N1 | state | an approved design, then the project component "ProductCard" added | status | the output names "ProductCard" as added · exit 0 · nothing is rewritten |
| N5 | state | an approved design with "ProductCard", then its file edited | status | the output names "ProductCard" as changed · exit 0 · nothing is rewritten |
| N6 | state | an approved design with "ProductCard", then its file deleted | status | the output names "ProductCard" as removed · exit 0 · nothing is rewritten |
| N2 | state | an approved design, then the stock dialog's file edited | check | exit 1 · the error names the dialog's file as changed |
| N3 | state | an approved design, then the stock table's file deleted | check | exit 1 · the error names the table's file as removed |
| S3 | state | the S1 drift, then the theme restored to its approved content | status | no drift note · exit 0 |
| N4 | dependency | an approved design whose design profile was deleted, the UI record kept | check | exit 1 · the error says the design profile is missing |
| N7 | state | an approved design, then the stock button edited and its base in the UI record rewritten to match | check | exit 1 · the error names the UI record and the button's file |
| N8 | dependency | an approved design, then the UI record deleted, the approval rows kept | check | exit 1 · the error says the UI record is missing |
| N9 | state | an approved design, then "web/components/cart/cart-line.tsx" added | check | exit 1 · the error names that file as an added project component |
| N10 | dependency | an approved design, then specs/ui.json replaced by "{not json" | status | the output names the UI record as unreadable drift · exit 0 · no traceback · nothing is rewritten |
| N11 | dependency | an approved design, then the design approvals file replaced by bytes that aren't UTF-8 | check | exit 1 · the error names the approvals file · no traceback |
| S4 | state | the S1 drift and an active change | next | exit 0 · exactly the design line · no file is changed |
| B3 | boundary | an approved design, then "web/.DS_Store", "web/components/x.tsx~" and "web/components/.x.tsx.swp" added | status | no drift note · exit 0 |
| B1 | boundary | an approved design, then one character added to the stock button's file | check | exit 1 · the error names the button's file |
| B2 | boundary | an approved design, then the package lock changed, a package folder and build output added, and a page edited | status | no drift note · exit 0 |

- N/A validation: drift has no input besides the files it compares, covered by the state scenarios
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-UIK-004 Unapproved design drift refuses every gate
While a project's design has drift, sdd.py shall refuse approve spec, plan,
results and amend, advance verified and archive with an error saying the
design has unapproved changes, and change nothing; approve design, approve
constitution and new are not blocked. A UI set up but never approved has
drift, and so does a project with design approval rows but no UI record. When
the constitution has also changed since approval, the error gives both reasons.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved design with no drift and a mini draft ready for plan approval | approve plan | exit 0 · the change is planned |
| N1 | state | design drift and a mini draft ready for plan approval | approve plan | exit 1 · the error says the design has unapproved changes · the change stays draft · no plan row · spec.md is unchanged |
| N2 | state | design drift and a standard change in verifying with "Verdict: PASS" | approve results | exit 1 · the same error · status stays verifying · no results row |
| N3 | state | design drift and a verified change | archive | exit 1 · the same error · the change folder is not moved · specs/capabilities/ is unchanged |
| S2 | state | design drift, then the design approved | approve plan | exit 0 · the change is planned |
| N4 | dependency | an approved design whose design profile was deleted, the UI record kept, and a mini draft ready for plan approval | approve plan | exit 1 · the error says the design profile is missing · the change stays draft |
| B1 | boundary | design drift and an active draft | new demo | exit 0 · the change is created |
| N6 | dependency | design approval rows, the UI record deleted, and a mini draft ready for plan approval | approve plan | exit 1 · the error says the UI record is missing · the change stays draft · no plan row |
| N8 | dependency | an approved design, then specs/ui.json replaced by "{not json", and a mini draft ready for plan approval | approve plan | exit 1 · the error names the UI record · no traceback · the change stays draft · no plan row |
| N7 | state | design drift, a constitution changed since approval, and a mini draft ready for plan approval | approve plan | exit 1 · the error says both the design and the constitution have unapproved changes · the change stays draft · no plan row |
| B2 | boundary | design drift and an edited constitution | approve constitution | exit 0 · a constitution row is recorded |
| N5 | state | a UI just set up, design never approved, and a mini draft ready for plan approval | approve plan | exit 1 · the error says the design has unapproved changes · the change stays draft · no plan row |
| S3 | state | that never-approved UI | the design is approved, then approve plan | both exit 0 · the change is planned |

- N/A validation: the gates' own inputs are covered by their existing requirements
- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-UIK-005 Update a project's UI to a new shipped standard
When the operator updates a project's UI to the standard of the installed SDD
version, sdd.py shall replace each shipped file whose content still matches
its base with the new content, add new shipped files, keep and flag for
review each shipped file that differs from its base, each project file at a
new shipped file's path, and each file the new version no longer ships (listed
as removed upstream), and record the new version in the UI record, with each
shipped file's base set to the new manifest fingerprint; kept removed-upstream
and clash files then count as the project's own components. Status shall list
the files to review until the next design approval. The drift check runs
first: with drift, the update refuses even when the version is current. A
shipped file whose deletion was approved is not re-added and is flagged. The
UI is up to date only when version and manifest both match. An update is all
or nothing: if it stops part way, the project is unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved UI from 1.2.0 with the stock button changed, SDD 1.3.0 installed with new dialog and button content | the UI is updated | exit 0 · the dialog holds the 1.3.0 content · the button is unchanged and flagged · the UI record holds 1.3.0 · status lists the button to review · status reports drift naming the UI record |
| S2 | state | the S1 update, then the design approved | status | no file listed to review · no drift note |
| S3 | happy | an approved UI from 1.2.0 with the stock carousel, SDD 1.3.0 installed without a carousel | the UI is updated | exit 0 · the carousel's file is kept unchanged · it is listed as removed upstream · status lists it to review |
| S4 | happy | an approved UI from 1.2.0 with a project file "web/components/ui/rating.tsx", SDD 1.3.0 shipping a file at that path | the UI is updated | exit 0 · the project's file is unchanged · it is flagged as a clash · the other shipped files are updated |
| N1 | state | a UI from 1.3.0, SDD 1.3.0 installed | the UI is updated | exit 0 · "already up to date" · no file written |
| B5 | boundary | an approved UI from 1.3.0, SDD 1.3.0 installed with new dialog content | the UI is updated | exit 0 · the dialog holds the new content · the UI record holds its new base |
| S5 | happy | an approved UI from 1.2.0 whose stock table was deleted and the deletion approved, SDD 1.3.0 installed | the UI is updated | exit 0 · no table file · the table is flagged for review |
| N7 | dependency | an approved UI from 1.2.0, SDD 1.3.0 installed, writing the 3rd file fails | the update stops, then is run again | the first run exits 1 naming the file · every file and the UI record are as before · the second run exits 0 |
| N2 | validation | a UI from 1.3.0, SDD 1.2.0 installed | the UI is updated | exit 1 · error "installed standard 1.2.0 is older than 1.3.0" · no file written |
| N3 | state | an initialized project with no UI | the UI is updated | exit 1 · error "no UI is set up" · no file written |
| N5 | state | a UI from 1.2.0 whose stock dialog was edited after the last approval, SDD 1.3.0 installed | the UI is updated | exit 1 · the error says the design has unapproved changes · no file written · the UI record holds 1.2.0 |
| N6 | dependency | an approved UI from 1.2.0 whose design profile was deleted, the UI record kept, SDD 1.3.0 installed | the UI is updated | exit 1 · the error says the design profile is missing · no file written · the UI record holds 1.2.0 |
| B3 | boundary | a UI from 1.3.0 with unapproved drift, SDD 1.3.0 installed | the UI is updated | exit 1 · the error says the design has unapproved changes · no file written |
| B4 | boundary | the S3 update approved, then the kept carousel's file edited | status | the output names the carousel as a changed project component · exit 0 |
| N4 | dependency | an approved UI from 1.2.0, SDD 1.3.0 installed whose manifest lists a file it doesn't ship | the UI is updated | exit 1 · error naming the missing shipped file · no file written · the UI record holds 1.2.0 |
| B1 | boundary | an approved UI from 1.2.0 with no shipped file changed, SDD 1.3.0 installed | the UI is updated | exit 0 · every shipped file holds the 1.3.0 content · no file flagged |
| B2 | boundary | an approved UI from 1.2.0 with every stock component changed, SDD 1.3.0 installed | the UI is updated | exit 0 · no stock component rewritten · every one flagged |

- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-UIK-006 Projects without a UI behave as before
Where a project has no UI record and no design approval row, status and
check shall report nothing about a design, and no gate shall refuse for one.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project with no UI and a mini draft ready for plan approval | approve plan | exit 0 · the change is planned |
| S2 | happy | an initialized project with no UI | status --json | no design line · design_drift absent or false · exit 0 |
| N1 | state | an initialized project with no UI and an active mini draft with no errors | check | exit 0 · no line mentions a design |
| B1 | boundary | a project with no UI record, a folder "web" holding a hand-made Next.js app, and an active mini draft with no errors | check | exit 0 · no design finding |

- N/A validation: no design input is read when no UI is set up
- N/A dependency: no design file is read when no UI is set up
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-UIK-007 The constitution records the UI choice
The constitution init writes shall hold a `## UI` section with no text, and
approve constitution shall refuse, changing nothing, while a UI section holds
text other than "declined", compared with comments and fenced code removed,
spacing collapsed, case ignored and a final period allowed; an empty UI
section (the default: every screen is built from the UI standard) and a
"declined" one (the operator's opt-out) pass. The UI section is checked after
the Vision and the Domain, and only when its heading is present, so a
constitution without it is approved as before.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an empty folder | init --assurance internal | specs/constitution.md has the heading "## UI" after "## Domain" · the UI section holds no text outside comments · approved: no |
| S2 | happy | a constitution with a Vision, a Domain Source line and a UI section holding only its template comment | approve constitution --evidence "ok" | exit 0 · a constitution row with a fingerprint |
| S3 | happy | a constitution with a Vision, a Domain Source line and a UI section reading "declined" | approve constitution --evidence "ok" | exit 0 · a constitution row with a fingerprint |
| N1 | validation | the S2 constitution, but its UI section reads "we use our own components" | approve constitution --evidence "ok" | exit 1 · error "the constitution's UI section must be empty or 'declined'" · no row · the front matter is unchanged |
| N2 | validation | the S2 constitution, but its UI section reads "declined: we use our own components" | approve constitution --evidence "ok" | exit 1 · the same error · no row · the front matter is unchanged |
| S4 | state | a constitution approved by 1.5.0 with no UI heading, then a rule edited | approve constitution --evidence "ok" | exit 0 · a "constitution (re-approval)" row |
| N3 | state | an approved constitution whose empty UI section is then changed to "declined" | approve plan on a mini draft ready for plan approval | exit 1 · error "the constitution changed since approval" · the change stays draft · no plan row |
| B1 | boundary | the S2 constitution, but its UI section reads "Declined." under the template comment | approve constitution --evidence "ok" | exit 0 · a constitution row |
| B2 | boundary | the S2 constitution, but its UI section holds a blank line and a comment only | approve constitution --evidence "ok" | exit 0 · a constitution row |

- N/A dependency: only the constitution is read; a missing one is the existing "not initialized" refusal
- N/A access: sdd.py runs locally with no users or roles; who may approve is governed by the agent rules

### REQ-UIK-008 Status reports the operator's UI opt-out
While the constitution's UI section reads "declined", status shall print the
line "ui: declined in the constitution (screens are not built from the UI
standard)" and exit as before; while the UI heading is missing or its section
is empty, status and check shall print nothing about the UI choice. Whatever
the UI section holds, approve spec, approve plan, approve results, ui setup,
check and status shall not refuse or warn because of it (the approve
constitution check of REQ-UIK-007 and the existing "the constitution changed
since approval" refusal aside). Check never reports the UI choice, status
--json is unchanged, and the design lines and checks of REQ-UIK-003 to
REQ-UIK-006 are unchanged; the declined line is not a design line under
REQ-UIK-006.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved constitution whose UI section reads "declined", no UI set up | status | exit 0 · the line "ui: declined in the constitution (screens are not built from the UI standard)" · no file changed |
| S2 | happy | an approved constitution with an empty UI section, no UI set up, and an active mini draft with no errors | check | exit 0 · no line mentions the UI choice · no warning added |
| S3 | state | an approved constitution with no UI heading, no UI set up | status | exit 0 · no "ui:" line · no note about the UI · no file changed |
| S4 | state | a project just initialized, no UI set up | status | exit 0 · no "ui:" line · no note about the UI |
| S5 | state | an approved constitution whose UI section reads "declined", and an active mini draft with no errors | check | exit 0 · no line mentions the UI choice · no warning added |
| N1 | state | an approved constitution whose UI section reads "declined", no UI set up | status --json | exit 0 · the same JSON as with an empty UI section (no ui key, the same notes) · no file changed |
| B1 | boundary | an approved constitution whose UI section reads "declined", and a UI set up in "web" with an approved design | status | exit 0 · the design line "design: web · standard … · approved" · the declined line · no file changed |
| B2 | boundary | an approved constitution whose UI section reads "declined", no UI set up | ui setup web | exit 0 · "web" holds every file on the manifest · the UI record names "web" |
| B3 | boundary | an approved constitution with an empty UI section, no UI set up, and a mini draft ready for plan approval | approve plan | exit 0 · the change is planned |
| B4 | boundary | an approved constitution whose UI section reads "declined", no UI set up, and a mini draft ready for plan approval | approve plan | exit 0 · the change is planned |
| B5 | boundary | an approved constitution whose UI section reads "declined", a UI set up in "web" with an approved design, and no active change | check | exit 0 · "check design (no active change)" · no line mentions the UI choice · no warning added · result: OK |

- N/A validation: the section's text is validated at approval, covered by REQ-UIK-007
- N/A dependency: only the constitution is read; a missing one is the existing "not initialized" refusal
- N/A access: sdd.py runs locally with no users or roles; who may run it is governed by the agent rules

### REQ-UIK-009 Deliver the admin catalog and blocks with UI setup

When the operator runs UI setup with an installed standard that includes the
admin catalog, SDD shall write the screen catalog, block index, composition
and block files, and gallery with the shipped app, recording those files in
the UI record under the existing manifest contract.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project with no UI and an installed standard with all nine admin sections | UI setup writes to web | exit 0 · the installed catalog, block index, every indexed composition and block file, and gallery match their shipped files and are recorded in the UI record |
| N1 | dependency | the installed manifest lists a Product List Table block file that is missing from the installed bundle | UI setup writes to web | exit 1 · the error names the missing file · no web folder or UI record is written |
| B1 | boundary | an initialized project with an empty web folder and an installed standard with the admin catalog | UI setup writes to web | exit 0 · the catalog and its composition files are present in web and recorded in the UI record |

- N/A validation: setup input validation follows REQ-UIK-001.
- N/A state: setup refusal for an existing UI or uninitialized project follows REQ-UIK-001.
- N/A access: the CLI runs locally without application user roles.

### REQ-UIK-010 Deliver the admin catalog and blocks through UI update

When an approved UI from before the admin catalog is updated with a standard
that includes it, SDD shall apply the catalog, block index, composition and
block files, and gallery through the existing file update contract.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved UI using a pre-catalog standard and an installed standard with the admin catalog | the operator runs UI update | exit 0 · catalog, block, composition, and gallery files are added or updated according to the manifest · the UI record reflects the installed standard · SDD status reports design drift |
| S2 | state | the same UI with an approved project file at a new shipped block path | the operator runs UI update | exit 0 · the project file's bytes are unchanged · the path is flagged as a clash for review in the UI record |
| N1 | dependency | the installed manifest lists a Product List Table block file that is missing from the installed bundle | the operator runs UI update | exit 1 · the error names the missing file · the app and UI record remain unchanged |
| B1 | boundary | an approved UI at the installed catalog version with the same manifest | the operator runs UI update | exit 0 · the output reports already up to date · no app file or UI record is written |

- N/A validation: update version validation follows REQ-UIK-005.
- N/A access: the CLI runs locally without application user roles.

### REQ-UIK-011 Install the default theme and editor

When SDD sets up the UI standard, it shall install one active theme file initialized from the bundled defaults and include the single-page theme editor with the UI standard.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project and an installed standard with the theme editor | the operator sets up the UI in `web` | setup exits 0 · `web/design/theme.css` holds the bundled default values in both display modes · the editor is installed in `web` |
| N1 | dependency | the packaged default theme file is missing | the operator sets up the UI in `web` | setup exits 1 and names the missing file · no UI files or UI record are written |
| B1 | boundary | the `web` folder exists and is empty | the operator sets up the UI in `web` | setup exits 0 · the theme file and editor are present |

- N/A validation: setup folder validation follows REQ-UIK-001.
- N/A state: setup refusal for an existing UI or uninitialized project follows REQ-UIK-001.
- N/A access: the existing local setup command runs with the operator's filesystem permissions.

### REQ-UIK-012 Adopt the new theme standard in an existing project

When an approved project updates to the theme-aware standard, SDD shall retain the settings in its active theme file, add the shipped defaults for missing theme keys, and deliver the editor through the existing UI update process.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved earlier UI with a custom light primary of `#FF6600`, a custom dark primary of `#A3E635`, and Georgia as the body font | the operator updates the UI | both colors and Georgia are retained in the active theme file · the new keys have shipped defaults · the editor is installed · status reports design drift |
| S2 | happy | an older theme with light `oklch(0.65 0.18 45)`, dark `rgb(163 230 53 / 90%)`, `--font-heading: var(--font-sans)`, an existing custom shadow, and an approved app font provider | the operator updates and opens the upgraded theme | existing values keep their scopes and render in the upgraded UI and editor · new defaults fill missing keys · the approved font provider is retained |
| S3 | happy | an earlier approved design whose customized stock button and project block use local `#0066FF` backgrounds | the operator updates and runs the theme compliance check | update succeeds and retains both customized files byte for byte · the existing approval remains and review reports design drift · the compliance check fails and names both files and overrides |
| N1 | dependency | the active theme becomes unreadable during update | the operator updates the UI | the update names the theme file in an error · the theme, app files, and UI record remain as they were before the update |
| N2 | validation | an approved earlier theme with an `@import` directive | the operator updates the UI | the update identifies the incompatible declaration · the theme, app files, and UI record remain as they were before the update |
| B1 | boundary | an approved UI already at the installed theme-aware standard with the same manifest and no missing keys | the operator runs UI update again | the CLI reports the UI is up to date · the theme, app files, and UI record retain their existing bytes |

- N/A state: missing UI and unapproved design refusal follow REQ-UIK-005.
- N/A access: the existing local update command runs with the operator's filesystem permissions.

For upgrade, retain valid declarations in the existing light, dark and shared scopes, including project-defined keys in the theme format below. Apply defaults only to absent required declarations. Previously configured font providers may continue to supply font resources. Theme values alone select the font family and appearance. Verify that retained values render after upgrade.

### REQ-UIK-013 Open the editor for the current project

When the operator runs `sdd ui theme`, SDD shall provide the local editor URL for the active theme in the configured UI folder after validating that file and binding the session to it.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a project with an SDD UI in `client` and a custom 16 px corner radius | the operator opens the editor through SDD | the CLI prints the editor URL · it opens one editor page with controls and sample showing the saved values from `client/design/theme.css`, including the 16 px radius |
| N1 | state | an initialized project with no configured UI | the operator opens the editor through SDD | exit 1 · SDD reports the missing UI setup · no editor URL · no theme file is created or edited |
| N2 | dependency | a configured UI whose theme file is missing or unreadable | the operator opens the editor through SDD | exit 1 · the error identifies the missing or unreadable file · no editor URL · the project is unchanged |
| N3 | access | an editor session for one project and a write request targeting a sibling project's theme | the request reaches the editor's theme operation | the request is refused · neither theme is changed |
| N4 | validation | a readable active theme whose light primary is `#FG6600` | the operator runs `sdd ui theme` | exit 1 · SDD names the file and invalid key · no editor URL or editable session · the file retains its bytes |
| B1 | boundary | a project with the default theme and zero customizations | the operator opens the editor through SDD | the editor displays the values in the active theme file · the theme bytes are unchanged |

### REQ-UIK-014 Save each theme edit automatically

When the operator completes a valid theme edit, SDD shall automatically save the change in the active theme file and report the save outcome.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an open editor and a dark primary color of `#111111` | the operator edits only the dark primary to `#FF6600` | the preview updates · the editor reports a successful save · the file holds the new dark primary and its previous light primary · reopening reads `#FF6600` |
| N1 | validation | an open editor with a saved name for the body font and a saved primary color | the operator enters `#FG6600` as the primary color | the editor identifies the invalid color · the active theme and sample retain the last valid color · no write is attempted |
| N2 | dependency | a theme file that becomes unwritable after the session starts | the operator completes a change from 16 px to 20 px | the editor shows the valid 20 px draft with a save error and unsaved status · the file retains its previous bytes |
| N3 | state | the editor loaded a theme and another process changed the file afterward | the editor attempts to save from its stale view | it reports a conflict and marks the draft unsaved · the intervening file bytes remain intact · further writes are refused until reload · reload shows the intervening file values |
| N4 | access | a write request outside the authorized editor session | the request tries to change the active primary value | the request is refused · no theme file changes |
| B1 | boundary | a saved primary of `#111111` | the operator rapidly completes edits to `#222222`, `#333333`, then `#444444` | the file and sample settle on `#444444` · any completion for an earlier revision leaves that value intact |
| S2 | state | an approved design | the operator saves a different primary color | the editor confirms the save · the design approval record retains its bytes · status names theme drift and check and SDD gates still apply REQ-UIK-003 and REQ-UIK-004 |

### REQ-UIK-015 Download the complete theme

When the operator downloads the theme, SDD shall provide an import-compatible file for the complete valid theme then shown in the sample, including unsaved edits.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an active theme with distinct light and dark palettes, font settings, a custom radius, and two customized component states | the operator selects Download | the single downloaded file contains each customized and default value in both modes · the active theme file is unchanged |
| N1 | state | the editor did not load a theme | the operator attempts to download | the editor reports the missing theme · no file is offered or written |
| S2 | state | a valid 20 px radius draft is shown while the write is pending, has failed, or has encountered a stale-file conflict | the operator selects Download | the file contains the shown 20 px radius and the rest of that complete valid revision · Download leaves the pending or unsaved indicator and repo file untouched |
| B1 | boundary | a default-only active theme | the operator selects Download | a complete theme file is downloaded and can be imported without adding missing values |

- N/A validation: the download action takes no user-entered filename or theme value.
- N/A dependency: the editor exports the current valid revision locally and the browser handles saving the downloaded file.
- N/A access: the editor can export only the values loaded for its project under REQ-UIK-013.

### REQ-UIK-016 Import a theme into the active file

When the operator uploads a complete compatible theme file, SDD shall save its values as the active theme automatically and show those values in the editor.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | one project's exported theme and another project using the same theme schema | the operator uploads the file to the second project's editor | the target retains all exported declarations, including light/dark colors, shared defaults, a custom length key, and a font-family alias · its reopened editor and UI render them · the source theme is unchanged |
| N1 | validation | a file missing dark `--primary`, containing `#FG6600`, a duplicate declaration, a broken alias, or an `@import` | the operator uploads it | the editor identifies the offending key or rule · the file, current draft and sample are unchanged |
| N2 | dependency | an uploaded file cannot be read, or writing to the active theme fails | the upload is attempted | the editor reports the failure · the file, previous draft and sample remain intact |
| N3 | state | the active file has been changed by another process since the editor loaded it | the operator uploads a compatible theme | the editor reports a conflict · the intervening file, prior draft and sample remain intact · further writes require reload |
| N4 | access | a theme write outside the authorized editor session | the request tries to upload a compatible file | the request is refused · no theme file changes |
| B1 | boundary | the downloaded theme matches the active theme | the operator uploads it | the editor reports that the values already match · the file retains its bytes |
| S2 | state | an approved design and a compatible file with a different value | the operator imports it | the editor confirms the save · the design approval record retains its bytes · status names theme drift and check and SDD gates still apply REQ-UIK-003 and REQ-UIK-004 |
| S3 | state | a completed edit to light primary `#FF6600` is saving | the operator imports a valid theme with light primary `#0066FF` | the operations settle in submission order · the file and sample finish at `#0066FF` · the earlier edit completion cannot change the imported values or status |

#### Theme file contract

- Setup, update, open, edit, import and download share the shipped starter's key definitions, scopes and value types. The active CSS file contains the project values. A complete file has every required light, dark and shared declaration in its starter-defined scope. Upgrade may fill missing required declarations. Open and import report them as errors.
- Accept declarations and comments in the starter's `:root`, `.dark` and shared `@theme` scopes. Each key occurs once per applicable scope. Values must be valid for their key type, including native CSS colors, font stacks, typed lengths and numbers, alignments, and shadows. Allow references to defined theme keys that resolve to the right type in every applicable mode, including `--font-heading: var(--font-sans)`. Reject missing or cyclic references, unrecognized rules, external loading directives and resource URLs.
- A project may add custom properties with declared, supported theme value types in the theme file. Export and import carry those definitions, their values and references. The editor uses the declared value type for these controls. Required key definitions come from the starter.
- Completed valid edits and uploads save in order of submission. Draft edits update the sample immediately. An import replaces the shown theme when its save succeeds. Status follows the newest shown revision. Download captures that revision without waiting for the repo write. After a conflict the valid draft stays available for download until reload reads the current active file and starts a fresh session.
