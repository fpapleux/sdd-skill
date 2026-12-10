<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Get the next free ID with
`sdd.py next-req <PREFIX>`. Locked at the spec gate (mini: the plan gate). -->

## Requirements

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

## Known gaps

- Each composition still needs a detailed interaction contract and gallery
  review during its implementation batch.
