<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the spec gate (standard changes at internal
and above; any size at production and above). -->

## Clarifications

### Round 1 — 2026-11-30 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-001 | issues | F1, F2, F3, F4 |
| REQ-UIK-002 | issues | F5, F6, F7 |
| REQ-UIK-003 | issues | F8, F9 |
| REQ-UIK-004 | issues | F10 |
| REQ-UIK-005 | issues | F11, F12, F13, F14 |
| REQ-UIK-006 | issues | F15 |

- F1 [ambiguity] REQ-UIK-001: no command or arguments are named for setting up a UI, approving the design (REQ-UIK-002) or updating the UI (REQ-UIK-005), and no path is given for the design profile; a test can't invoke the behavior or check "the design profile records version 1.2.0" → fixed: working command names stated in the terms comment, marked as renameable by design; profile, UI record and approval-row locations go to design.md contracts
- F2 [ambiguity] REQ-UIK-001: "every shipped file" and N6 "a shipped standard that lacks a file" need a defined list of shipped files (a manifest) to compare against; the spec doesn't say what defines the set or how a missing file is detected → fixed: shipped files are defined by a manifest of paths and fingerprints; N6 is a manifest entry with no file
- F3 [coverage] REQ-UIK-001: no scenario for a target "web" that is an existing file rather than a folder, or a target inside specs/ → fixed: REQ-UIK-001.N7 (target is a file) and N8 (target inside specs/) added
- F4 [contradiction] REQ-UIK-001: nothing says what records that a project has a UI; if it is the design profile's existence, deleting the profile means "no UI" (REQ-UIK-006, no design reported, no gate refused), contradicting REQ-UIK-002.N4, REQ-UIK-003.N4 and REQ-UIK-004.N4, which report the profile as missing → fixed: per Q1, set-up writes a UI record separate from the profile; REQ-UIK-006 keys on the UI record; N4 scenarios say the record is kept
- F5 [ambiguity] REQ-UIK-002: the file and section that hold the design approval row ("design", "design (re-approval)") are not named → fixed: the approval row's location is left to design.md contracts (stated in the terms comment), per the operator's Q1 answer
- F6 [contradiction] REQ-UIK-002: N2 refuses an approval when nothing changed since approval, but REQ-UIK-005.S1 says an update leaves no drift (the flagged button is unchanged) and REQ-UIK-005.S2 then approves the design to clear the review list; one of the two can't hold → fixed: per Q3, the standard version is in the fingerprint, so an update is drift until approval; REQ-UIK-005.S1 and S2 updated; approval clears the review list
- F7 [ambiguity] REQ-UIK-002: N1 expects "evidence is required", but approve already refuses empty evidence for every gate with "approval needs --evidence"; say whether the design gate uses the existing message → fixed: REQ-UIK-002.N1 now expects the existing "approval needs --evidence"
- F8 [ambiguity] REQ-UIK-003: the fingerprint is not defined the way REQ-APR-002 defines the constitution's: which files are "the theme" and "the project's own components", byte-exact or normalized content, whether the profile's version and changed-file record are inside it, and which app files are ignored (B2 names only the lock file; package folders and build output written after install are not mentioned) → fixed: REQ-UIK-003 defines the fingerprint (SHA-256, 12 hex, exact bytes and paths, version included, no other app file); B2 covers lock, package folder, build output and a page
- F9 [coverage] REQ-UIK-003: the statement names a project component changed or removed, but only "added" (N1) has a scenario → fixed: REQ-UIK-003.N5 (component changed) and N6 (removed) added
- F10 [ambiguity] REQ-UIK-004: Scope says drift refuses "every gate", the statement lists spec, plan, results, amend, advance verified and archive; approve constitution is neither listed nor exempted → fixed: per Q4, approve constitution is exempt in the statement; REQ-UIK-004.B2 added
- F11 [ambiguity] REQ-UIK-005: "each shipped file the project never changed" needs the previous version's shipped content, which the installed SDD no longer has; say what it is compared against (fingerprints stored in the profile at set-up and approval, or the approved record) → fixed: bases (each shipped file's fingerprint as written) are kept in the UI record at set-up and update; "never changed" means matches its base
- F12 [coverage] REQ-UIK-005: no scenario for an update while the design has drift (a stock file edited but not approved, so it is not in the approved record) → fixed: per Q2, REQ-UIK-005.N5 refuses an update during drift and writes nothing
- F13 [coverage] REQ-UIK-005: no scenario for a new shipped file whose path is already taken by a project file → fixed: per Q5, REQ-UIK-005 statement keeps and flags a clash; S4 added
- F14 [untestable] REQ-UIK-005: N4's Given doesn't say the UI is from 1.2.0, yet the Then checks "the profile records 1.2.0" → fixed: REQ-UIK-005.N4 Given now says an approved UI from 1.2.0
- F15 [ambiguity] REQ-UIK-006: "report nothing about a design" is broader than meant: set-up, approve design and update with no UI do report ("no UI is set up"); limit it to status and check. B1 has no exit code → fixed: REQ-UIK-006 limited to status, check and gates; B1 has exit 0 and an active draft

- Q1 What records that a project has a UI? A) a separate entry that set-up writes under specs/ naming the UI folder, so a deleted profile is reported as missing and every gate refuses B) the design profile's existence, so deleting it means the project has no UI — recommended: A
  - Answer: A, with detection: the init interview asks whether the project has a UI and sets it up; where the set-up record lives is settled in design; scanning an existing project for a UI and upgrading it to the standard becomes a future change (operator, 2026-11-30)
- Q2 Should updating the UI refuse while the design has unapproved drift? A) yes, refuse with the drift error and write nothing B) no, update anyway and flag the drifted files too — recommended: A
  - Answer: A, refuse with the drift error and write nothing (operator, 2026-11-30)
- Q3 After an update replaces stock components, does the design need a new approval before gates pass? A) yes, the update counts as drift until the design is approved, which also clears the review list B) no, no drift, but approve design is allowed while files are flagged even if the fingerprint is unchanged — recommended: A
  - Answer: A, the update counts as drift until the operator reviews the gallery and approves the design again (operator, 2026-11-30)
- Q4 Does design drift refuse approve constitution? A) no, like approve design and new B) yes, it refuses too — recommended: A
  - Answer: A, drift does not refuse approve constitution (operator, 2026-11-30)
- Q5 When a new shipped file's path is already taken by a project file, what does the update do? A) keeps the project file and lists it as flagged for review B) refuses the whole update and writes nothing — recommended: A
  - Answer: A, keep the project's file, go ahead with the rest, and flag the clash for review (operator, 2026-11-30)

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (at most 5): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->

### Round 2 — 2026-11-30 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-001 | issues | F4, F5 |
| REQ-UIK-002 | ok |  |
| REQ-UIK-003 | issues | F2 |
| REQ-UIK-004 | issues | F8 |
| REQ-UIK-005 | issues | F1, F6, F7 |
| REQ-UIK-006 | issues | F3 |

- F1 [ambiguity] REQ-UIK-005: after an update, the spec doesn't say what base a flagged shipped file, a clash file or a removed-upstream file gets, or whether clash and removed-upstream files still count in the fingerprint ("no other file of the app counts"); if they drop out, later edits to them are never drift → fixed: per Q2, REQ-UIK-005 sets every shipped base to the new manifest fingerprint and kept removed-upstream and clash files count as own components (REQ-UIK-003 fingerprint text); B4 added
- F2 [coverage] REQ-UIK-003: the UI record's bases are not in the fingerprint, so editing a stock file and rewriting its base in the UI record hides the change; REQ-APR-002 detects the matching edit to the constitution's front matter (N3, N7), here no scenario covers it → fixed: per Q1, the UI record is in the fingerprint; REQ-UIK-003.N7 added
- F3 [coverage] REQ-UIK-006: deleting the UI record makes the project "have no UI", so status, check and every gate stop looking at the design although the UI folder and design approval rows remain; no scenario or known gap covers it → fixed: per Q3, approval rows without a UI record are drift: REQ-UIK-003 statement and N8, REQ-UIK-004 statement and N6, REQ-UIK-006 needs no record and no row
- F4 [coverage] REQ-UIK-001: no dependency scenario for a shipped file whose content doesn't match its manifest fingerprint, and the statement doesn't say whether the base is the manifest's fingerprint or the written file's → fixed: the base is the manifest fingerprint and the written file must match it; REQ-UIK-001.N9 added
- F5 [untestable] REQ-UIK-001: N1 expects an "error naming the missing folder" when no folder was given; state the message (e.g. "a folder is required") → fixed: REQ-UIK-001.N1 expects "a folder is required"
- F6 [ambiguity] REQ-UIK-005: a UI already at the installed version that has drift matches both N1 ("already up to date", exit 0) and N5 (drift error, exit 1); say which wins → fixed: REQ-UIK-005 runs the drift check first; B3 added
- F7 [coverage] REQ-UIK-005: no dependency scenario for an update when the design profile was deleted and the UI record kept (as REQ-UIK-003.N4 and REQ-UIK-004.N4 have) → fixed: REQ-UIK-005.N6 added
- F8 [ambiguity] REQ-UIK-004: when the constitution changed (REQ-APR-002) and the design has drift, the gate's error isn't stated: both reasons, or which one first → fixed: REQ-UIK-004 gives both reasons; N7 added

- Q1 Should SDD notice when someone edits its own set-up record by hand? Example: your store approved its design; later an agent edits the stock button and also edits SDD's set-up record so the button looks untouched. Today that would pass unnoticed. A) yes: the set-up record counts in the design fingerprint, so any edit to it is reported as an unapproved change and gates refuse until you approve B) no: list it as a known gap, like a forged approval row — recommended: A
  - Answer: A, the set-up record counts in the design fingerprint, so editing it is drift (operator, 2026-11-30)
- Q2 Do files that SDD stopped shipping, or that clashed with a new SDD file, stay under watch after you approve them? Example: your store kept the old carousel after SDD 1.3.0 dropped it, and you approved the design; a month later an agent changes the carousel. A) yes: those kept files count like the project's own components, so the change is reported and gates refuse until you approve B) no: once approved they are ordinary app files and changes to them are not reported — recommended: A
  - Answer: A, kept files (removed upstream or clashing) stay watched like the project's own components (operator, 2026-11-30)
- Q3 What should happen if SDD's set-up record for the UI is deleted? Example: an agent deletes the record; SDD then treats your store as having no UI and stops blocking gates, although the store's UI and your past design approvals are still there. A) when design approval rows exist but the set-up record is missing, report it and refuse every gate, as for a missing design profile B) accept it as a known gap until change 0018 can find an existing UI — recommended: A
  - Answer: A, when design approval rows exist and the set-up record is missing, SDD reports it and refuses every gate (operator, 2026-11-30)

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (at most 5): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->
