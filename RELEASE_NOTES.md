# Release notes

What each version published, newest first. Versions follow
`MAJOR.MINOR.BUILD`: a small functional change raises MINOR and resets
BUILD; every build raises BUILD, at least once per push (from 1.2.0; until
1.1.0 every push raised MINOR). MAJOR became 1 when v1 was complete.
Versions before 0.5.0 are numbered by milestone (v0 = 0.1,
v1 increments 1–3 = 0.2–0.4).

**Behavior** marks changes to what the skill or `sdd.py` does. Other entries
are planning, specs and documentation.

## 1.8.4 — Resilience · 2026-12-19

- Ask product owners and external stakeholders what should happen when work
  is interrupted. Carry their answers through specification, clarification,
  architecture and verification, with the depth of proof set by assurance.
- Record resilience models and guardrails in the constitution. Cover data loss
  and recovery, and keep applicable privacy safeguards mandatory during restore
  and replay.
- **Behavior.** Record a scoped exception with the operator's stated
  product-owner role. Bind it to the approved constitution and the exact
  change, rule, terms, and scope. Preserve the earlier record when an owner
  approves a revision. Approval has no expiry (REQ-RES-001, REQ-RES-003).
- **Behavior.** Check declared departures at the standard spec and combined
  mini plan gates, and when an amendment changes them. Preserve the decision
  references in approval history and in the archive (REQ-RES-002).
- Verification of change 0048 passed 1,105 tests, with one environment-dependent
  UI test skipped. Replay confirmed all 35 tasks and all 20 mutations were caught.

## 1.8.3 — 2026-12-15

A baseline records what existing code does as a spec, by change 0025 (a
`standard` change, 13 requirements (12 new, 1 modified)). Done as an
ordinary change, a baseline took number 0001, ran far over the size cap and
stopped at the spec approval: archive needs a verified change, and nothing
recorded the tests the baseline lacked. Now a baseline is its own
command, numbered 0000 when nothing is archived, its spec approval writes the
living spec and archives it, and the operator decides whether new work waits
for the missing tests. The suite is now 1071 tests.

- **Behavior:** `baseline <slug> --title "…" [--capability name=PREFIX]…`
  creates a baseline: a `standard` feature change with `baseline_from` in its
  front matter, the seven standard files and `findings.md`, made active. With
  nothing archived it is numbered 0000 (the next number when a 0000 folder
  exists) and `baseline_from: none`; `new` still starts at 0001. A `note:`
  line names each open change that adds requirements. It refuses what `new`
  refuses, and a second baseline while one is open (REQ-BSL-001).
- **Behavior:** with archived changes, `baseline` makes a catch-up baseline
  with the next number, `baseline_from: <last archived change>` and
  `baseline_commit`, the commit that archived it, and prints the files
  changed since that commit outside `specs/`, untracked ones included and
  ignored ones left out. With no usable git history it records
  `baseline_commit: none` and says so (REQ-BSL-002).
- **Behavior:** a baseline has no size cap; `status` shows its line count
  with `(baseline: no size cap)` (REQ-BSL-003).
- **Behavior:** while a baseline is open, `check` needs a findings report
  with text in `findings.md` and a Known gaps bullet (REQ-BSL-004), and
  checks its optional `test-links.md`, which links a scenario to an existing
  test that proves it without naming it (REQ-BSL-010). `status` prints
  `tests: <n> of <m> scenarios have a test (<k> by link)` for an open
  baseline (REQ-BSL-011).
- **Behavior:** a baseline's spec approval is
  `approve spec --evidence "…" --tests hold|proceed`. After every check, it
  writes the capability specs as `archive` does (history line with
  `baseline: recorded as observed`, and a coverage gap
  `- <m-n> of <m> scenarios have no test naming them; the operator chose to <decision> (<id>)`
  per capability that lacks tests), the lexicon, for `hold` an open row in
  `specs/holds.md`, then `proposal.md`, and moves the baseline to
  `specs/archive/`. It checks every file and folder it writes before the
  first write. `--tests` is refused on any other gate or change
  (REQ-BSL-005).
- **Behavior:** `specs/holds.md` is a table only `sdd.py` writes; an invalid
  or unreadable record is reported, never raised (REQ-BSL-013). While a hold
  is open and not closed, `approve plan` refuses a feature change, naming
  every waiting baseline; an invalid record refuses it too; defect and
  hardening changes are not held (REQ-BSL-006). `status` prints one `hold:`
  line per open hold, with or without an active change, and `status --json`
  lists them under `"holds"` (REQ-BSL-007).
- **Behavior:** `hold lift <baseline-id> --evidence "…"` lifts a hold on the
  operator's words, changing only that row (REQ-BSL-008). A hold closes by
  itself while every scenario the baseline added or modified, as the living
  spec holds it now, has a test or a valid archived link; it opens again
  when a test goes (REQ-BSL-009).
- **Behavior:** a baseline's spec approval cannot be marked `--ultra`
  (REQ-APR-005, modified).
- Method: a new phase file, `method/phases/baseline.md`: touch nothing,
  record doubtful behavior as observed with a finding and a known gap, the
  catch-up diff rerun before the gate, capability by capability, the
  findings report, linking existing tests, the test decision at the gate and
  recovery from a failed write, and the hold. `SKILL.md` lists the
  `baseline` phase; `overview.md`, `format.md` (the `baseline_from` and
  `baseline_commit` lines, `findings.md`, `test-links.md`,
  `specs/holds.md`), `ultra.md` (a hold pauses the run; never `hold lift`;
  a baseline's questions on doubtful behavior wait for the operator),
  `clarify.md`, `approve.md`, `archive.md`, and the Spec Author and Spec
  Critic roles point to it.

## 1.8.1 candidate — 2026-12-10

**Behavior.** Change 0045 adds 142 admin screen compositions across nine
areas and 86 reusable blocks to the bundled UI standard. Projects can
browse the installed screen and block indexes, try the options in the
gallery, and bind their own data and actions to the selected composition.
UI setup and update deliver the files through the existing manifest,
including clash review for approved project files at newly shipped paths.

The catalog release check compares the implementation, generated indexes,
gallery and manifest with the approved inventory. A fresh setup passed
lint, formatting, type checking and the production build. Chromium
rendered all 142 previews and observed all 86 blocks. All 984 Python tests passed.

## 1.8.0 — 2026-12-09

The stakeholder interview works from what the app already does, by change
0044 (a `standard` change, 5 requirements (2 modified, 3 new), from the
first pilot's feedback). The pilot reported that the questions were too
wide, the examples did not come from the app, topics were left
unexplored, and the interview had too little context about the app. Now the interview file carries the app's context, opens with
behavior questions, offers follow-ups the stakeholder can decline, and
records what is left open. The suite is now 971 tests.

- **Behavior:** `stakeholders interview` adds to the file, after the Terms,
  the constitution's Vision (`## Vision`, left out when empty or declined)
  and, for each capability the change names whose living spec holds a
  requirement, a `## Current behavior (<name>)` part with one line per
  requirement title, without its ID. A malformed capabilities line, or a
  constitution or living spec that cannot be read, refuses the file
  (`interview file not written: cannot read <path>`) before any content
  check and writes nothing (REQ-STK-001).
- **Behavior:** the private-detail scan also covers the Vision and the
  requirement titles, as `private detail in Vision: <text>` and
  `private detail in Current behavior (<name>): <text>`, in section order
  (REQ-STK-002).
- **Behavior:** the interview instructions recommend the most capable model
  with extended thinking or the highest reasoning effort (REQ-STK-008); open
  with behavior questions drawn from the app's context, keep the eight
  question areas as a checklist, check a point against the listed current
  behavior and never say the app lacks one (REQ-STK-009); offer one or two
  follow-ups per answer at the depth the stakeholder chooses, record a topic
  left aside as `Left open: <topic>`, clear an answer that can be read two
  ways, and see every area covered, skipped or left open before the
  read-back (REQ-STK-010). The six example sentences and the line "Don't ask
  for rules" are gone; a return holding a `Left open:` point loads as before.
- Method: `method/stakeholders.md` lists the new parts and refusals and
  adds the reconciliation rule: a point may be restated as a behavior to
  affirm it with the product owner, never to choose between readings of an
  ambiguous point; a `Left open:` point is reconciled like any other.
  `method/format.md` describes the new parts of `interview.md`.

## 1.7.1 — 2026-12-09

Every change has the same files with the same names, whatever its size, by
change 0043 (a `standard` change, 7 requirements (5 new, 2 modified), 92
scenarios, 32 tasks). The operator wanted one layout for every reader (the
operator, reviewers, auditors and the agents): a mini change was one
`spec.md`, a standard one a folder whose requirements were in
`spec-delta.md`. Now both are the same seven files. The suite is now 953
tests.

- **Behavior:** `new` writes, at every size and type, `proposal.md` (front
  matter, Intent, Defect, Scope, Topics, Open questions, Amendments,
  Approvals), `spec.md` (Requirements and Known gaps, no front matter),
  `clarifications.md`, `design.md`, `tasks.md`, `verification.md` and
  `execution-log.md`, and names the seven in its `created` line
  (REQ-CHG-001). The templates are in `templates/change/`;
  `templates/standard/` and `templates/mini-spec.md` are gone.
- **Behavior:** a mini change's `design.md` starts with the line
  `> Mini change: short design notes, with no failure modes or contracts.`
  and holds only `## Design notes`; its `proposal.md` has
  `> Mini change: one gate, where the plan approval covers the spec and the plan.`
  after the title. The labels are for readers; no check reads them
  (REQ-CHG-002).
- **Behavior:** a change in the seven files is read the same way at both
  sizes: `proposal.md` is the main file (front matter, status, locks,
  approvals, Topics, Terms, Stakeholder input), the size and the gates come
  from the front matter's `size` only, Critic rounds go to
  `clarifications.md`, a mini change's design is read from `design.md`'s
  Design notes, and the size cap counts the change read as one document
  (REQ-CHG-003, REQ-PRP-001 [MODIFIED], REQ-EVD-002 [MODIFIED]).
- **Behavior:** changes in the earlier layouts (a mini `spec.md` with the
  front matter; a standard `proposal.md` with `spec-delta.md`) are read and
  written as before, in `specs/changes/` and `specs/archive/`, and archive
  never rewrites the archive. A folder holding both `spec.md` and
  `spec-delta.md` is an error of that change: "the change has both spec.md
  and spec-delta.md: keep one" (REQ-CHG-004).
- **Behavior:** the new `migrate` command moves every change in
  `specs/changes/` that is in an earlier layout, whatever its status, to
  the seven files: an earlier mini `spec.md` is split at its `## ` lines
  outside comments and fenced code, every line keeping its bytes (line
  endings included) and its order, and the labels are added; an earlier
  `spec-delta.md` is renamed `spec.md`. Missing files are written as `new`
  writes them; other files of the folder, `specs/archive/` and the active
  change are untouched, and the spec and intent locks still match. It
  prints `moved <id> to the uniform files` per change, then
  `moved <n> change(s); specs/archive/ unchanged`. Before any write it
  refuses a folder with both spec files, a `spec.md` with no front matter,
  an earlier mini folder that already holds `clarifications.md`,
  `design.md`, `tasks.md` or `verification.md`, and an unclosed comment or
  code fence; a change that can't be written is put back as it was and the
  run stops (REQ-CHG-005).
- Docs: `docs/two-dials.pdf` is removed; the guide is `docs/two-dials.html`.
- Upgrading: install 1.7.1 everywhere first, then run `sdd.py migrate`
  once. An `sdd.py` of 1.7.0 or earlier misreads a change in the seven
  files.
- Method: `method/format.md` describes the seven files for every change,
  with the mini notes on `design.md` and `proposal.md`, and the earlier
  layouts with `SDD migrate`; `method/overview.md` (sizes, the `specs/`
  tree, the script table), `SKILL.md`, `method/phases/design.md`,
  `specify.md`, `tasks.md`, `quick.md`, `propose.md`, `method/roles/planner.md`,
  `spec-critic.md`, `method/interview.md`, `method/stakeholders.md` and
  the README follow.

## 1.7.0 — 2026-12-04

Stakeholders contribute to a change's intent through one interview file,
by change 0033 (a `standard` change, 10 requirements (7 new, 3 modified),
143 scenarios, 110 tasks). The product owner wanted to integrate input and
feedback from stakeholders who are not in the session. After the proposal
interview, the agent writes one file the product owner emails to every
stakeholder; each runs it in their own Claude or Codex chat and sends back
a return file. When the product owner says every return is in, the round
is closed; the returns are then reconciled with the product owner point by
point, and the product owner approves the final intent before `specify`.
The suite is now 924 tests.

- **Behavior:** `stakeholders interview` writes
  `stakeholders/interview.md` in the active change's folder: the shipped
  interview instructions (one generic interview for every stakeholder,
  ending with the return layout and the line "Change: <id>"), then the
  change's Intent, Scope, Topics and Terms, with comments, sources and the
  "stakeholders" answer removed. It applies to an open feature or
  hardening change with no "intent" row, and refuses, writing nothing, an
  empty Intent or Scope or an uncovered interview. A second run writes the
  file again from the current text (REQ-STK-001).
- **Behavior:** the interview file never carries private details: an
  absolute path of two or more segments, a home or drive path, an email
  address or a fenced code block in the carried text is printed with its
  section, every finding at once, and the file is not written, an earlier
  one left unchanged (REQ-STK-002).
- **Behavior:** `stakeholders return <file>` copies a stakeholder's return
  byte for byte to `stakeholders/returns/<label>.md` and records the label
  and a fingerprint under `stakeholder_returns` in the front matter,
  recording the source path nowhere. It reads only the `Change:` line, the
  `Stakeholder:` line (1 to 40 lowercase letters, digits and hyphens) and
  the point lines `- P<n> <text>`. It refuses, storing nothing, a file that
  is not UTF-8 text, another change, no label, no point, a point listed
  twice, a line that looks like a point but is not written as one, a label
  already stored (a correction needs its own label) and an unrecorded file
  under that label; the same file given again is reported unchanged.
  Once the round is closed it refuses every file, the one already stored
  included: a later file's input can only start a new draft change
  (REQ-STK-003).
- **Behavior:** `stakeholders close --evidence "<the product owner's
  words>"` records the product owner's cut-off as a "returns closed" row
  in `## Approvals`, the status and the returns unchanged; a second close
  is reported unchanged. It refuses an empty evidence, a change that is not
  an open feature or hardening change, and a change with no interview
  file. After the close, `stakeholders interview` refuses too
  (REQ-STK-007, REQ-STK-001).
- **Behavior:** while returns are recorded, `check`, and so every gate,
  reports a missing or changed return and checks the `## Stakeholder input`
  table (`| Point | Input | Disposition |`): every stored point has one row
  with its input, and a disposition of `merged`, `decided: <decision>` or
  `drift: <another change>`; an open `conflict`, an unknown disposition, an
  empty decision and a drift naming no change are errors (REQ-STK-004).
- **Behavior:** `approve intent` refuses, after its existing checks, a
  change whose stakeholder round is still open ("intent approval refused:
  the stakeholder round is still open", the reconciliation not checked),
  then one whose stakeholder input is not reconciled, with "intent approval
  refused: the stakeholder input is not reconciled" (REQ-STK-005,
  REQ-APR-008 [MODIFIED]).
- **Behavior:** `approve spec`, and `approve plan` for a `mini` change,
  refuse a change that had a stakeholder round and has no "intent" row,
  after the status and ultra checks: the product owner approves the final
  intent first (REQ-STK-006).
- **Behavior:** the Stakeholder input table is locked with the intent and
  with the spec, when it holds text; the two lock messages name it. A
  change with no such section keeps the fingerprint 1.6.0 wrote
  (REQ-APR-009 [MODIFIED], REQ-PRP-002 [MODIFIED]).
- Method: the shipped `templates/stakeholder-interview.md` is the interview
  a stakeholder's chat runs with no SDD installed: a label for their team
  or role, one question at a time in plain words with an example, no
  invented answers, no personal details, paths or code, the points read
  back, then the return file in its exact layout, to read and send back by
  email. The new `method/stakeholders.md` holds the round inside `propose`,
  before the intent approval: when to offer it, the product owner reading
  the whole file before sending it, loading each return, the cut-off
  (wait, then close the round with the product owner's words when they say
  every return is in; a later file only starts a new draft), the recovery for
  a taken label or an unrecorded file, the reconciliation point by point
  (every line that is not a parsed point shown, conflicts decided by the
  product owner, drift as a new draft with `SDD new` then `SDD use` at
  once), who did not reply, and the updated intent and its approval.
  `method/phases/propose.md` (step 6),
  `method/phases/quick.md`, `method/interview.md`, `SKILL.md`,
  `method/format.md`, `method/overview.md`, `method/ultra.md` (the round
  runs with the operator, before the intent approval),
  `method/phases/approve.md` and `method/phases/amend.md` point to it.

## 1.6.0 — 2026-12-04

The UI standard is the default for every screen, by change 0041 (a
`standard` change, 2 requirements, 20 scenarios, 16 tasks). Testing SDD on
another project, the operator saw an agent design a page on its own
without the shadcn components. A change that adds or changes a screen now
sets up the UI standard first; the only opt-out is a "declined" the
operator records in the constitution. The suite is now 823 tests.

- **Behavior:** the constitution `init` writes has a `## UI` section after
  `## Domain`, holding only a comment. `approve constitution` refuses, with
  "the constitution's UI section must be empty or 'declined'" and changing
  nothing, a UI section holding any other text (comments and fenced code
  removed, spacing collapsed, case ignored, a final period allowed). The
  check runs after the Vision and Domain checks, and only when the heading
  is present, so a constitution written before 1.6.0 is approved as before
  (REQ-UIK-007).
- **Behavior:** while the UI section reads "declined", `status` prints
  "ui: declined in the constitution (screens are not built from the UI
  standard)" after the design lines. An empty or missing section prints
  nothing about the UI choice. `status --json`, `check`, the gates and
  `ui setup` do not refuse or warn because of it, apart from the existing
  "the constitution changed since approval" refusal (REQ-UIK-008).
- Method: `method/ui.md` "Set up" no longer asks whether the project should
  have a UI: a change that adds or changes a screen sets up the standard
  first, unless the constitution's `## UI` reads "declined"; only the
  operator declines, the agent reads the opt-out from that section or the
  text of `status` (never `status --json`), and a project with no screens
  is never asked. A project with its own hand-made UI is told the standard
  is the default and asked which to keep, the standard recommended
  (upgrades are change 0018). `method/phases/propose.md` step 5,
  `method/phases/init.md` (init no longer asks about a UI), `SKILL.md`, the
  interview's `ui` topic, `method/format.md` ("Vision, Domain and UI") and
  the pauses in `method/ultra.md` say the same. Where screens are built or
  fixed, the Implementer and Architect role files, `method/phases/implement.md`,
  `method/phases/design.md` and the defect intake in `method/phases/bug.md`
  point to `method/ui.md`: build only from the catalog, and set up the
  standard first when there is no `design:` line and no "declined".

## 1.5.0 — 2026-12-03

Ultra mode and an execution log in every change, by change 0040 (a
`standard` change, 8 requirements, 100 scenarios, 81 tasks). On the
operator's request, ultra runs every step after the operator's approval of
the documented intent without them, up to the end of verification, then
reports the findings and discusses their disposition with the operator. The
suite is now 809 tests.

- **Behavior:** `approve spec --ultra` and `approve plan --ultra` refuse a
  change with no "intent" row, right after the gate's size and status
  checks; otherwise they apply every check of the unmarked approval, record
  the row as "spec (ultra)" or "plan (ultra)", and move and lock the change
  as the unmarked approval does. A marked row counts as its gate's approval;
  only those exact cells are marked (REQ-APR-005).
- **Behavior:** the intent, results, amend, constitution and design
  approvals refuse `--ultra`, right after the init check, with "the <gate>
  approval is the operator's own: it cannot be marked ultra" (REQ-APR-006).
- **Behavior:** a `mini` change run in ultra needs the operator's results
  approval: `advance verified` from verifying refuses it with "this change
  ran in ultra: the operator approves the results (sdd.py approve
  results)", `approve results` accepts it with the standard checks, and
  `check` reports it at verified with no "results" row. A change blocked
  from verified still returns with `advance verified`; a `mini` change not
  run in ultra keeps its single gate (REQ-APR-007).
- **Behavior:** `approve intent --evidence "…"` records the operator's
  approval of the documented intent on a draft or clarifying change, at any
  size and type, and leaves the status as it is. It refuses an empty Intent
  or Scope, an uncovered interview, an open question in the intent, or a
  defect's incomplete Defect section, and a second intent approval
  (REQ-APR-008).
- **Behavior:** the approved intent (Intent, Defect without Root cause,
  Scope, Topics, Terms) is locked while the change is open: an edit makes
  `check`, and so every gate, report "the spec changed since it was
  approved (the approved intent: …)". `approve amend` now accepts a draft or
  clarifying change with an "intent" row and locks its intent again; from
  the spec gate the spec lock alone covers those sections (REQ-APR-009).
- **Behavior:** the defect gate of `approve results` also applies to a
  `mini` change run in ultra, and comes after the run-in-ultra check
  (REQ-DEF-007).
- **Behavior:** `new` writes `execution-log.md` in every change folder, a
  table header (Timestamp, Agent model, Effort level, Action, Result) and no
  entry, and names it in its output. No check, analysis, lock or gate reads
  it; `archive` carries it with the folder (REQ-ORC-013).
- **Behavior:** the SDD section `init` writes in AGENTS.md now says "When
  something breaks: stop, analyze, replan, execute. No blind retries and no
  brute force through a defect. After 5 analyses of the same problem, ask
  the operator for help. Report every workaround in the findings." in place
  of the two-failed-fixes rule (REQ-ORC-014).
- Method: the new `method/ultra.md` holds the ultra run: how a request is
  recognized (in any words, never suggested), the intent approval at the end
  of the interview, the prime session as orchestrator with every role in a
  background subagent, resuming from the execution log, the gates recorded
  with `--ultra`, Critic questions answered with the recommended option as
  assumptions, the pauses (an amendment, a constitution change, a design
  approval, 5 failed analyses, 5 verify rounds that still find gaps, a gate
  left with the operator, a fresh session on a host without subagents), progress answered from the log, and the
  findings report and discussion before the operator's results approval.
  `SKILL.md`, `method/format.md` (the execution log, the intent and ultra
  Gate cells, the intent lock, the ultra answer form), `method/overview.md`,
  the phases and every role point to it, and every role appends its own
  execution-log entries. "When
  something breaks" becomes stop, analyze, replan, execute, with a request
  for help after 5 analyses; an Implementer moves up one tier after every
  failed analysis until `strong`, in place of after two failed attempts.

## 1.4.0 — 2026-12-03

Questions to the operator are no longer capped at 5 per round; only
substantive questions are asked, by change 0039 (a `mini` change, 1
requirement, 4 scenarios, 4 tasks). The suite is now 732 tests.

- **Behavior:** `check` no longer refuses a Critic round with more than 5
  questions, so neither `approve` nor `next` reacts to the number of
  questions; a question without an answer still counts as open. `round`
  writes "Questions (substantive only, any number)" and its printed line
  ends "then findings and the substantive questions" (REQ-ORC-012).
- Method: a new "Asking questions" rule in `method/overview.md`: ask every
  substantive question and only those. A question is substantive when only
  the operator can answer it and its answer changes a requirement, a
  scenario, the scope, a must-never or the plan; what the code, the
  repository, an earlier answer or a safe default settles is decided and
  shown as an assumption at the gate. The roles, phases, `SKILL.md` and the
  README point to it in place of "at most 5".

## 1.3.0 — 2026-12-02

Every change now starts from the same complete intent, by change 0032 (a
`standard` change). Before, `propose` wrote Intent and Scope and asked at
most 3 questions, so what a proposal covered depended on the agent. Now a
proposal interview with a fixed topic set captures the product owner's
intent, the constitution holds the product vision and the domain, and each
project keeps a lexicon of domain terms with their sources. Two new
capabilities, `proposal` (PRP) and `lexicon` (LEX), with REQ-APR-004 and
REQ-ORC-004 and 005 restated: 8 requirements, 136 scenarios, 106 tasks. The
suite is now 728 tests. The change also carries 0019 (versioning).

- **Behavior:** a feature or hardening change that is open (draft or
  clarifying) must have a `## Topics` table, `| Topic | Answer | Source |`,
  in `proposal.md` (standard) or `spec.md` (mini), covering the 9 core
  topics (why, outcome, users, today, scope, priority, must-never,
  unknowns, stakeholders), each answered or `N/A: <reason>` of at least 3
  words. `check` reports each gap; `approve spec` (standard) and
  `approve plan` (mini) refuse until it passes. A topic that is neither core
  nor conditional is a warning. Defect changes and changes past their gate
  are not checked (REQ-PRP-001).
- **Behavior:** the spec lock also covers Topics and Terms, read from the
  main file, when they hold text. A change with neither keeps its 1.2.1
  fingerprint (REQ-PRP-002).
- **Behavior:** `next` lists `sdd propose: finish the interview (missing:
  <topics>)` first while a core topic is not covered; before, any spec error
  listed `sdd specify` first (REQ-ORC-004, REQ-ORC-005).
- **Behavior:** `init` writes `specs/lexicon.md` (a `## Terms` table,
  `| Term | Meaning | Source |`). `init --force` creates a missing lexicon
  and never touches an existing one. The "already initialized" error now
  reads "use --force to refresh the folders, AGENTS.md/CLAUDE.md and a
  missing specs/lexicon.md only" (REQ-LEX-001).
- **Behavior:** a change's `## Terms` table: every row needs a term, a
  meaning and a source, and a term is listed once. When the change has
  terms, an invalid or unreadable lexicon is an error; while it is open, a
  term whose meaning or source differs from the lexicon is a warning
  (REQ-LEX-002). `archive` adds new terms to the lexicon, replaces changed
  ones in place, and prints `specs/lexicon.md: added …; changed …`
  (REQ-LEX-003).
- **Behavior:** the constitution template has `## Vision` and `## Domain`.
  `approve constitution` refuses an empty Vision and a Domain with no
  `- Source:` line; "declined" passes. A constitution without these
  headings is approved as before; `status` prints a note for each missing
  one and `check` adds it as a warning, without changing the exit code
  (REQ-APR-004).
- Method: the new `method/interview.md` holds the topic set, how deep each
  topic goes at proposal time, and the interviewer rules; `propose` and
  `quick` run it by size (standard every topic, mini the core topics
  briefly, bug its defect intake), and `specify` starts once the topics are
  covered. `init` asks for the vision and the domain with its sources, and
  retrofits them into an older constitution. `format.md` describes the
  Topics and Terms tables, the lexicon and the two constitution sections.
  The change templates carry the Topics table and a commented Terms table.
- This repository's `docs/glossary.md` becomes `specs/lexicon.md`, each term
  with its source; its list of changes moved to the README roadmap.
- Versioning (0019, folded in): the README release checklist follows
  constitution rule 9: MINOR for a small functional change with BUILD reset,
  BUILD on every build and at least once per push, never a pushed version
  again, and a GitHub tag `v<MAJOR>.<MINOR>.0` for each MINOR after its
  merge. `sdd.py` creates no tag.
- Upgrade from 1.2.x: an open feature or hardening draft needs a Topics
  table before its gate. Run `init --force` to create the lexicon, and add
  the Vision and Domain sections to the constitution (or "declined"), then
  re-approve it. The UI standard's manifest stays at 1.2.0.
- Not handled, accepted: a topic's source is free text (stakeholders come
  with change 0033); retiring unused terms is change 0038.

## 1.2.1 — 2026-12-01

- Draft changes 0020 to 0031 record every pending roadmap item (releases,
  deploy, production assurance, harden, git and CI checks, baseline, the
  full size, critical assurance, a Claude Code plugin, an eval suite, team
  branches, UX design), each with an early intent and scope. No behavior
  change; the UI standard's manifest stays at 1.2.0.

## 1.2.0 — 2026-12-01

The skill ships a UI standard that every SDD user interface is built from, by
change 0012 (a `standard` change). Operators building a UI kept correcting
agents over borders, padding, page widths and font sizes, and each agent
designed a UI its own way. Now a project's UI is set up from one shipped
Next.js app, screens are built only from its catalog, and the project's look
is one design profile the operator approves. A new capability, `ui`, has 6
requirements and 74 scenarios; the change has 63 tasks. The suite is now 665
tests.

- **Behavior:** `sdd.py ui setup <folder>` writes the shipped app (all shadcn
  components with Base UI, style `base-nova`, base color `mist` and lucide
  icons; a layout layer; page templates; `UI-RULES.md`, `CATALOG.md` and the
  lint configuration; a gallery page), the design profile
  `<folder>/design/theme.css` and the UI record `specs/ui.json`. It prints
  `install: cd <folder> && npm install` and never installs packages. It
  refuses a folder outside the project, inside `specs/`, a file or a
  non-empty folder, and a second UI. Set-up is all or nothing (REQ-UIK-001).
- **Behavior:** `sdd.py approve design --evidence "..."` records a row in
  `specs/design-approvals.md` with a fingerprint of the UI record, the theme,
  the project's own components and every stock file that differs from what
  was shipped (REQ-UIK-002).
- **Behavior:** design drift. `status` prints
  `design: <folder> · standard <version> · approved`, or the line "the design
  has unapproved changes" naming each changed item; `check` reports drift as
  an error, also with no active change, and `next` shows it after a changed
  constitution (REQ-UIK-003, extends REQ-ORC-004).
- **Behavior:** while the design has drift, approve spec, plan, results and
  amend, advance verified and archive refuse. A UI set up but never approved
  counts as drift. approve design, approve constitution and new still work
  (REQ-UIK-004).
- **Behavior:** `sdd.py ui update` brings the shipped files to the installed
  SDD version: stock files the project never changed are replaced; changed
  ones, project files at a new shipped path and files no longer shipped are
  kept and listed under `to review:` in status until the next design
  approval. It refuses while the design has drift, and is all or nothing
  (REQ-UIK-005).
- **Behavior:** `approve` without `--evidence` now exits 1 with "approval
  needs --evidence", for every gate; before, it was an argument error (exit
  2).
- Projects without a UI see no design line and no new refusal (REQ-UIK-006).
- Method: `init` and `propose` ask whether the project has a UI; the new
  `method/ui.md` covers turning the operator's colors, fonts, logo and
  screenshots into the theme, building screens only from the catalog and the
  rules, the gallery and the design approval, design changes through a
  change, drift, and `ui update`. `format.md` describes the three UI records.
- Release: `tools/ui_release.py` (in this repository, not shipped) refreshes
  the shipped components from upstream shadcn, records the upstream commit,
  rewrites `skill/sdd/ui/manifest.json` and checks it on a fresh clone. The
  release checklist is in the README.
- Upgrade from 1.1.0: nothing changes for a project without a UI. Agents on
  the 1.1.0 method text that omit `--evidence` get exit 1 instead of 2.
- Not handled, accepted: the gallery is not checked by `sdd.py`, so a design
  approval doesn't prove the operator saw it; a forged design approval row is
  not detected; a project that already has a hand-made UI is not detected or
  upgraded (change 0018).
- Planned UI changes: screen specs checked against the catalog (0013),
  frameworks other than Next.js (0014), domain template packs (0015), visual
  tests of screens (0016), importing a design from a design tool (0017), and
  existing projects' UIs (0018).

## 1.1.0 — 2026-11-30

The test runner of 1.0.0 is cut back to the one the operator asked for, by
change 0011 (a `standard` change). 1.0.0 shipped a run plan, a baseline of the
tests that passed before the change, sorting of failures inside the report,
reuse of earlier runs, run records and a red and green writer around
`sdd.py test`. The operator's request was a script that is sent a task, a
component or `full`, runs those tests and reports which failed and why, so an
agent no longer runs and judges tests one at a time. `evidence` loses 3
requirements and its two runner requirements are restated; `orchestration`
loses 3. The change has 36 scenarios and 15 tasks. The suite is now 601 tests,
and all 63 planned mutations are caught.

- **Behavior:** `sdd.py test T<n>`, `test component <PREFIX>` and `test full`
  run the design's command for the step with no shell. The report is the
  command, one `result:` line with the passed, failed, errored and skipped
  counts, each failed or errored test with up to 5 lines of its reason, and
  the path of the full output. Exit 1 when a test failed or errored, so an
  agent reads the report to see which; before, an expected failure exited 0
  (REQ-EVD-007, restated).
- **Behavior:** the full output goes to `specs/.sdd/runs/last-run.log`, the
  only file `test` writes, and `specs/.sdd/runs/.gitignore` is rewritten to
  hold only `*` unless it already does. If the log cannot be written, the
  report is printed first, then an error naming the file, exit 1.
- **Behavior:** `test` refuses `baseline` as a step, and its argument parser
  refuses `--red`, `--green` and `--rerun` (usage error, exit 2). Its other
  refusals are unchanged (REQ-EVD-011, restated).
- **Removed:** `sdd.py run-plan` (REQ-ORC-009 to 011), the baseline and
  `baseline.txt` (REQ-EVD-008), reuse of the last run (REQ-EVD-009), the
  script-written red and green lines (REQ-EVD-010), run records and the hiding
  of the project path in output. `sort-failures`, `replay` and `mutate` are
  unchanged, and `sort-failures` still takes `--passed-before`.
- Method: implement and verify run each step with `SDD test T<n>`,
  `SDD test component <PREFIX>` and `SDD test full` and read the report; red
  and green lines are written by hand; there is no passed-before list, and
  failures are sorted by writing the failed names, one per line, to a file for
  `sort-failures`.
- Upgrade from 1.0.0: nothing breaks, but the files 1.0.0 wrote stay. In
  `specs/.sdd/runs/`, untrack `last-run.json` and `last-run.log` (for example
  `git rm --cached`) and delete the `run-of-*` files; delete each change's
  `baseline.txt`. The first `test` run rewrites that folder's `.gitignore`.
  Agents on the 1.0.0 method text that pass `--rerun`, `--red` or `--green`
  get a usage error.
- Verification: see the change's verification record.
- Not handled, accepted: an untracked file at the `Test report:` path can be
  deleted before the run; a run that never ends is not stopped; Ctrl-C leaves
  the old log in place. The known gaps 0008 left for the run plan, the baseline
  and reuse stay in the living specs until change 0009 can retire them.

## 1.0.0 — 2026-11-25

v1 is complete. This release adds change 0008, a `standard` change, verified
and archived: a scripted test runner and run plan. `evidence` gains 5
requirements (11 in all) and `orchestration` gains 3 (9). The change has 8
requirements, 112 scenarios and 27 tasks. The suite is now 677 tests, and all
153 planned mutations are caught. Impact-targeted testing (change 0010),
retiring resolved known gaps (change 0009) and `harden` move to v2.

- **Behavior:** `sdd.py run-plan [T<n>|T<a>-T<b>|next|all]` prints the test
  steps of an implement run in order: the baseline, each task's test, the
  component checkpoints and the full suite. It runs nothing and writes
  nothing, so every run of the same tasks follows the same plan (change 0008).
- **Behavior:** `sdd.py test T<n>|component <PREFIX>|full|baseline` runs one
  step with the design's command, records it in `specs/.sdd/runs/`, and prints
  a short report: the result, each failure with its message, and the sort into
  regressions, expected failures and the rest. With a `Test report:` line in
  the design it reads a JUnit XML report (change 0008).
- **Behavior:** the last run is reused when the change, the step, the command,
  the commit and the files are unchanged; `--rerun` runs it anyway. `baseline`
  writes the tests that pass before the change to `baseline.txt` once, and
  `--red` and `--green` write a task's red or green line from the run
  (change 0008).
- **Behavior:** files the runner rewrites keep their mode (change 0008,
  amendment A4).
- The implement phase and the Implementer role use `run-plan` and `test`; a
  test line that names a group of tests is recorded by hand.

## 0.20.0 — 2026-11-03

Two of the follow-ups 0.19.0 left open, each a `mini` change, verified and
archived: open defects now block a change's verify gates, and a test that
passed before the run counts as a regression. `defects` gains 3 requirements
(8 in all) and `evidence` gains 1 (6). The two changes have 35 scenarios and
31 tasks. The suite is now 562 tests, and all 23 planned mutations are caught.

- **Behavior:** `approve results`, `advance verified` (also on a return from
  blocked) and `archive` refuse while the change has a blocking defect: a
  defect it recorded that is open, critical or major, and undecided or
  fix-now. Minor, closed, later and wont-fix defects, and those of other
  changes, never block. The refusal lists each one in log order, for example
  "D1 (critical, fix-now) is open: close it, or decide later or wont-fix,
  first", is the only refusal shown, and changes no file. An invalid
  `specs/defects.md` refuses the same three gates (change 0006).
- **Behavior:** `check` at the verify stage reports each blocking defect as an
  error with the same text (change 0006).
- **Behavior:** `sdd.py sort-failures <file> --passed-before <list>` reads a
  file of the tests that passed before the run. A failing test on it is a
  regression, outside the change or in a task not done yet, and its line ends
  "passed before the run". A list that names no test prints a warning before
  the `sorted:` line. Without the option, nothing changes (change 0007).
- Method: before a run's first task, the agent records the tests that pass
  and gives that list at every sort; a test on it that fails is a regression.
  The triage step says which defects will refuse the verify gates.
- Upgrade: nothing to edit. A project without `specs/defects.md`, or whose log
  has no blocking defect, behaves as before, and `sort-failures` without the
  option sorts as in 0.19.0.
- Verification: strong read-only subagents ran two Critic rounds on each
  change and verified each one: 0006 passed in one round; 0007 passed in its
  second, after two test names were made to carry every scenario ID and the
  method text was aligned. The operator rejected a third finding, on a
  `SKILL.md` sentence that still holds.
- Archived with the pinned 0.19.0 tool, so the gap "needs a baseline
  (follow-up change)" stays in `evidence` and `defects` although 0007
  resolves it. Change 0009 (planned) lets a change retire the gaps it
  resolves. Change 0008, a scripted run plan, is specified and comes next.

## 0.19.0 — 2026-10-28

An intermediary release ahead of increment 6. On larger programs a run spent
most of its time re-running the whole suite at every task, and the failing
tests of tasks not built yet sent the run back to the operator. Change
0005-scoped-test-runs (a `standard` change) passed its second verification
round and was archived. New living spec:
[`defects`](specs/capabilities/defects/spec.md) (5 requirements); `evidence`
gains 2. The change has 71 scenarios and 71 tasks. The suite is now 534
tests, and all 59 planned mutations are caught.

- **Behavior:** a design may name a component test command,
  `- Test component: <command>` with `{prefix}` for the capability's
  requirement prefix. From the plan stage, `check` reports a malformed line as
  an error, and a missing one as a warning that the component checkpoints
  will be skipped.
- **Behavior:** `sdd.py sort-failures <file>` sorts failing test names, by the
  scenario IDs they carry, into `regression` (a ticked task plans the
  scenario), `expected` (no ticked task plans it) and `outside`. It exits 1 on
  any regression and writes nothing.
- **Behavior:** a defect log, `specs/defects.md`, owned by the script:
  `defect add` (test, severity critical, major or minor, capability),
  `defect decide D<n> fix-now|later|wont-fix --evidence "<the operator's
  words>"` and `defect close D<n> --evidence "<why>"`. IDs are never reused,
  and a test has at most one open defect. `status`, `check` and `analyze`
  count the open defects. A malformed log is refused by the defect commands,
  is an error at check's verify stage and a warning elsewhere.
- Method: `implement` takes a range (`T1-T45`) on one authorization and runs
  to its end. Tests run at three levels: the task's own test during
  development, the capability's tests at the end of its tasks, and the whole
  suite once before the run closes. Only a regression, a task's own test that
  still fails after two planned fixes, or a wrong spec stops the run. The run
  closes with a triage report: each failure is recorded as a defect and the
  operator decides it. The Spec Author proposes capabilities as units of
  coherent functional purpose, confirmed at the spec gate.
- Upgrade: a design without `Test component:` keeps working; `check` warns and
  the run skips the component checkpoints. No spec needs editing.
- Moved to a follow-up change: a scripted run plan, a baseline of tests that
  passed before the run, and defects that block results approval and archive.
- Verification: a strong read-only Verifier subagent ran two rounds. Round 1
  found two untested or undecided defect-log cases, closed by amendment A1;
  round 2 passed. The change was built with its own discipline: each task ran
  its own test, each capability its tests at its checkpoint, and the full
  suite ran once per run.
- Archived with the pinned 0.16.0 tool, so its known gaps were copied into
  both touched capabilities; a follow-up change will route them.
- Merged into `main` from the `v1` branch on 2026-10-28, together with 0.17.0
  and 0.18.0, in one PR.

## 0.18.0 — 2026-10-26

Change 0004-archive-gap-routing (a mini change, found by the Steward reviews
of 0002 and 0003) passed its fourth verification round and was archived. New
living spec: [`archive`](specs/capabilities/archive/spec.md) (2
requirements). The change has 24 scenarios and 24 tasks. The suite is now 463
tests, and all 12 planned mutations are caught.

- **Behavior:** `archive` carries each known gap only to the capabilities it
  concerns, choosing by the first of these that applies:
  - a capability tag ending the gap's line, such as `- Output is not localized
    (cli).` or `(duration, cli)`. The gap goes to those capabilities, and the
    tag is removed;
  - the touched capabilities whose requirement IDs the gap names, such as
    `REQ-DUR-001`, matched by prefix;
  - every capability the change touches, as before.
- **Behavior:** a capability reached through two prefixes gets each gap and
  the change-history line exactly once.
- Method: `format.md` documents the tag and the order of the rules, and the
  `archive` phase describes the routing.
- Upgrade: no spec needs editing. A gap with no tag and no requirement ID is
  carried as before, which the Verifier checked byte for byte against 0.17.0.
  The gaps that 0002 and 0003 already copied into every capability stay
  where they are.
- Verification: a strong read-only Verifier subagent ran four rounds. Rounds
  1 to 3 found four gaps around the tag anchor and capabilities with two
  prefixes, and each was closed by an amendment the operator approved (A1 to
  A3). Round 4 passed.
- Published on the `v1` branch together with 0.17.0, in the same PR; not
  merged into `main` yet.

## 0.17.0 — 2026-10-21

Change 0003-design-depth-analyze-next (v1 increment 5) passed its second
verification round and was archived. Living specs:
[`analysis`](specs/capabilities/analysis/spec.md) (8 requirements, new) and
[`orchestration`](specs/capabilities/orchestration/spec.md) (now 6
requirements). The change has 11 requirements, 147 scenarios and 146 tasks.
The suite is now 439 tests, and all 158 planned mutations are caught.

- **Behavior:** new `sdd.py analyze [--change] [--json]`. It prints check's
  plan-stage report headed `analyze <id>`, adds the cross-artifact findings
  and a scenario count, and exits 1 on any error. For a `standard` change at
  designed or later:
  - the design must not name a requirement that doesn't exist (error), and
    should name every requirement of the change (warning);
  - every `- FM<n> <text> → <outcome>` failure mode, or a single
    `- None — <reason>` line, must be well formed, and its outcome must be
    scenario references that exist or `N/A` with a reason of at least three
    words;
  - at `production` and above a design with no failure modes is an error
    (below, a warning).
  At any size it also warns about a requirement clause no scenario exercises
  and about a change with more happy than non-happy scenarios. Both are
  heuristics.
- **Behavior:** in a `standard` change, from the plan stage on, each
  `- interface: <name>` line needs a `### <name>` entry under `## Contracts`.
  `check` reports a missing, nameless or repeated entry as an error and an
  entry no interface lists as a warning.
- **Behavior:** `approve plan` runs the same analysis and refuses on any
  analyze error. It prints the report and records nothing. Warnings don't
  block, and a `mini` plan approval is unchanged.
- **Behavior:** new `sdd.py next [--change]`. It lists the numbered steps to
  the next gate for the change's size and status, then the gate line. It puts
  a fixing step first (`specify`, `design` or `tasks`) when a report shows the
  problem. A changed constitution, an edited approved spec, a blocked or an
  abandoned change each print their own line. It runs nothing and writes
  nothing.
- **Behavior:** `status` at designed, with tasks and a clean check, now says
  `sdd analyze, then ask for plan approval`.
- Method: the design phase adds Failure modes, Contracts and a failure-mode
  review by a strong read-only subagent (a fresh session in Codex). New
  `analyze` and `next` phases. The Architect role, `format.md`, `overview.md`,
  the `tasks` phase, `SKILL.md` and the standard design template follow.
- Upgrade: no spec needs editing, but a `standard` change at `production`
  that reaches the plan gate now needs a Failure modes section (or a `- None`
  line). A change already past the plan gate sees the design findings only in
  `analyze`.
- Built with the 0.16.0 fan-out: the prime session routed all 146 tasks to
  implementer subagents by tier (86 light, 43 mid, 11 strong, plus 6 light
  repair tasks). Verification ran in a separate fresh session. Round 1 found 12 gaps, and
  the operator chose to amend four (amendment A2: four new scenarios) and
  accept five as known gaps. Round 2 passed.
- Known issue: `archive` copies every known gap of a change into each
  capability it touches, so `analysis` and `orchestration` both list all 16.
- Roadmap: delivery profiles and install options move from increment 5 to 6,
  with releases and deploy. A visual design step (style guide, style sheets,
  mock-ups) is recorded as unscheduled after v1, and contract depth is to be
  revisited with the `full` size.
- Published on the `v1` branch; not merged into `main` yet.

## 0.16.0 — 2026-10-18

Change 0002-subagent-fanout (v1 increment 4) passed verification and was
archived. Living specs:
[`orchestration`](specs/capabilities/orchestration/spec.md) (3 requirements)
and [`evidence`](specs/capabilities/evidence/spec.md) (3 requirements).
It has 6 requirements, 81 scenarios and 68 tasks. The suite is now 290 tests,
and all 49 planned mutations are caught.

- **Behavior:** a task may carry `  - tier: light|mid|strong`, or an escalation
  such as `light → mid`. `check` rejects other values, and warns about a task
  without a tier from the plan stage on. `status` and `status --json` count
  tasks per tier.
- **Behavior:** `sdd.py round --subagent <tier>` heads a Critic round with its
  runner. At `production` and above, `check` warns unless the latest round ran
  in a fresh session or as a strong subagent.
- **Behavior:** at `production` and above, `check --stage verify` warns unless
  the latest `Verifier:` line names a fresh session or a strong subagent.
- **Behavior:** new `sdd.py replay --base <rev>`: reruns each ticked task's
  test at the base revision and in the working tree, and reports each task
  as confirmed or a mismatch. A red line marked `(after T<n>)` is checked in
  the working tree only.
- **Behavior:** new `sdd.py mutate`, with a `## Mutations` section (not counted
  toward the size cap) that `check` validates. Each mutation is run in a
  scratch copy and reported as caught, survived or invalid.
- **Behavior:** a design may name its single-test command with
  `- Test one:`, which `replay` and `mutate` need. Both need git, and neither
  changes your working tree.
- Method: `SKILL.md` gains an Orchestration section (prime model, subagent
  hand-off, tier → model, escalation after two failed attempts, Codex
  fallback). Every role file starts with its tier, effort and read-only rule.
  The Planner assigns tiers and mutations; the Verifier runs `replay` and
  `mutate`.
- Upgrade: no spec needs editing. Existing specs now show the new warnings
  (no tier, and a `production` change's Verifier or Critic runner) but still
  pass `check`.
- Known gaps carried into the living specs: runner and tier records are written
  by the agent and not verified; read-only subagents are an instruction, not
  enforced; `replay` and `mutate` have no time limit; a mutation is a
  single-line find and replace.
- Not yet exercised live: spawning a Critic or Verifier subagent. The method
  half was verified by review.
- Merged into `main` from the `v1` branch, together with 0.14.0 and 0.15.0.

## 0.15.0 — 2026-10-14

- These release notes, listing every version since v0.
- README: current status, the v1 increments with their state, and how SDD
  develops itself.
- Published on the `v1` branch; not merged into `main` yet.

## 0.14.0 — 2026-10-14

- Roadmap: **subagent fan-out** becomes v1 increment 4. A prime model will
  orchestrate, while the Critic and Verifier run as read-only subagents on
  strong models and routine tasks run on cheaper ones. A fresh session stays
  the fallback in Codex. The later increments move up by one: design depth
  (5), releases and deploy (6), `production` assurance (7), `harden` (8).
- Dogfood runs are scheduled after increments 4, 5 and 8.
- Published on the `v1` branch; not merged into `main` yet.

## 0.13.0 — 2026-10-14

- Change 0001-approval-integrity passed its third verification round and
  was archived.
- First living spec in this repository:
  [`specs/capabilities/approvals/spec.md`](specs/capabilities/approvals/spec.md),
  with 3 requirements, 53 scenarios and 4 known gaps.
- Merged into `main` in
  [fpapleux/sdd-skill#4](https://github.com/fpapleux/sdd-skill/pull/4),
  together with 0.5.0–0.12.0.

## 0.12.0 — 2026-10-14

- Tests for amendment A2: a verdict inside a comment spanning several lines
  is ignored; "Verdict: PASSED" is refused as unknown; re-wrapping a
  constitution rule counts as a change; a missing assurance level is
  refused. Each test is proven by a deliberately broken copy of the code.
  208 tests.

## 0.11.0 — 2026-10-12

- Verification round 2 found five gaps, mostly rules that were stated but
  not tested. Amendment A2 was approved to cover them.

## 0.10.0 — 2026-10-12

- **Behavior:** numbered list items ("1. Verdict: …", "1) Verdict: …") count
  as verdict lines.
- **Behavior:** only the fingerprint note at the very end of an approval's
  Evidence cell counts, so evidence that quotes an older note can't put an
  old level back in force.
- **Behavior:** with no approved level on record, a missing or invalid
  assurance level is refused by `new`, `check` and `status`, with an error
  naming the four levels. Before, a missing level silently became
  `internal` and an invalid one crashed.
- 205 tests.

## 0.9.0 — 2026-10-12

- Verification round 1 found seven gaps, five of them in the spec itself.
  Amendment A1 was approved to cover them.

## 0.8.0 — 2026-10-12

- **Behavior:** `approve results` (standard) and `advance verified` (mini)
  need the Verifier's latest verdict to be PASS. Before, a GAPS verdict was
  accepted.
- **Behavior:** approving the constitution records its fingerprint and
  approved level. Later edits are reported by `status`, fail `check`, and
  block the gates until you re-approve. Until then the last approved
  assurance level stays in force, and a re-approval that lowers the level
  is labelled "assurance lowered X → Y".
- **Behavior:** re-approving an unchanged constitution is refused.
- Upgrading: a change already in `verifying` needs a `Verdict:` line before
  it can be verified. A constitution approved by an earlier version is
  protected from its next approval on.
- 194 tests.

## 0.7.0 — 2026-10-12

- The first SDD change developed with SDD on this repository: defect
  0001-approval-integrity, planned and approved after a fresh-session Critic
  review.

## 0.6.0 — 2026-10-12

- Constitution re-approved with the versioning rule.

## 0.5.0 — 2026-10-11

- Versioning rule: `MAJOR.MINOR.BUILD`.
- SDD now develops itself: `specs/` was initialized on this repository at
  `production` assurance, with a pinned copy of the tool kept separate from
  the code being changed.
- Delivery design: releases are built once and approved by digest; deploys
  get their own lifecycle with receipts and rollback
  ([sdd-deployment-approach.md](sdd-deployment-approach.md)).

## 0.4 — 2026-10-08 · v1 increment 3

- **Behavior:** new `clarify` phase and Spec Critic role. Each review round
  gives a verdict per requirement, typed findings that each need an outcome,
  and at most 5 questions for you.
- **Behavior:** a Critic round is required before the gate for `standard`
  changes at `internal` and above, and for any size at `production` and
  above. New command `sdd.py round`.
- 151 tests.

## 0.3 — 2026-10-08 · v1 increment 2

- **Behavior:** the `standard` size: a change folder (proposal, spec delta,
  design, tasks, verification) with three gates: spec, plan and results.
- **Behavior:** new `design` phase and Architect role.
- 128 tests.

## 0.2 — 2026-10-08 · v1 increment 1

- **Behavior:** the approved spec is locked. Later edits fail `check` until
  an amendment is logged and approved (`amend`).
- **Behavior:** `bug` creates a defect change with a reproduction, a root
  cause and a regression scenario that lands in the living spec.
- 102 tests.

## 0.1 — 2026-10-07 · v0

- First release: the `mini` size end to end in Claude Code and Codex. EARS
  requirements with Given/When/Then scenarios, one approval gate, test-first
  tasks with recorded red and green evidence, verification, and a living
  spec.
- The two dials: size (paperwork) and assurance (proof), with failure
  categories enforced by the script at all four levels.
- `sdd.py`, standard library only. 82 tests.
