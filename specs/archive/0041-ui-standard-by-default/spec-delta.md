<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Locked at the spec gate. -->

## Requirements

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

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
- Whether a change adds or changes a screen is judged by the agent from the method text (`method/ui.md`, propose step 5, init); sdd.py does not detect screens, and no gate, lint or report checks that a screen is built from the UI standard (operator, 2026-12-04: "Keep the default only"). (ui)
- The default itself (set up the UI standard first, build every screen from its catalog, ask before an opt-out, never decide on one alone) is method text, verified by review and a dogfood run, not by sdd.py requirements (project rule 1). (ui)
- The must-never "setup changes the approved theme or components without a design approval" rests on REQ-UIK-001 N4 ("this project already has a UI") and REQ-UIK-004, unchanged by this change. (ui)
- The opt-out is project-wide: a single change or screen cannot opt out on its own. (ui)
- The opt-out records no reason: the UI section holds only "declined". (ui)
- A constitution that declines the UI standard while a UI is set up is not reported as a contradiction; both lines show and the design checks apply as before. (ui)
- A "declined" not yet approved already shows in status; in an approved constitution the gates refuse until it is re-approved (REQ-APR-002), while a never-approved constitution blocks no gate (REQ-APR-002 S4) and status shows "constitution not approved" beside the declined line. (ui)
