# Change files format

`SDD check` parses this grammar. Anything inside `<!-- … -->` is ignored.

Every change, `mini` or `standard`, is a folder `specs/changes/NNNN-slug/`
with the same seven files. `SDD` reads the first six as one document, in
this order:

| File | Sections |
| --- | --- |
| `proposal.md` | front matter, Intent, Defect, Scope, Topics, Terms, Stakeholder input, Open questions, Amendments, Approvals |
| `spec.md` | Requirements, Known gaps (no front matter) |
| `clarifications.md` | Clarifications |
| `design.md` | Approach, Components and interfaces, Test strategy (with `- Test command:`, `- Test one:`, `- Test component:` and `- Test report:`), Failure modes, Contracts |
| `tasks.md` | Tasks, Mutations |
| `verification.md` | Verification |
| `execution-log.md` | the execution log, not part of the spec: `SDD` never reads it (see "execution-log.md" below) |

`proposal.md` is the change's **main file**: it holds the front matter, so
the status, the locks and the approvals are written there. The front
matter's `size` decides the gates, never the files.

Where a `mini` change differs, its file says so in a visible label line:

- **mini: `design.md`** starts with
  `> Mini change: short design notes, with no failure modes or contracts.`
  and holds a single `## Design notes` section (see "Design notes" below)
  instead of the standard sections.
- **mini: `proposal.md`** has, right after its title line,
  `> Mini change: one gate, where the plan approval covers the spec and the plan.`

The labels are for readers: `SDD` never reads or checks them. The other
files hold the same sections at both sizes.

A change that had a stakeholder round also holds a `stakeholders/` folder
(see "Stakeholder input" below), which is not spec text either.

A baseline (`method/phases/baseline.md`) also holds `findings.md` and,
optionally, `test-links.md` (see "Baseline files" below). Neither is spec
text.

### Earlier layouts

Changes created before 1.7.1 have one of two earlier layouts, which `SDD`
still reads and writes as it did then:

- **Earlier mini:** one `spec.md` holding the front matter and every
  section; it is the main file.
- **Earlier standard:** `proposal.md` with `spec-delta.md` in place of
  `spec.md` for Requirements and Known gaps.

A folder holding both `spec.md` and `spec-delta.md` is an error of that
change. `SDD migrate` moves every change in `specs/changes/` that is in an
earlier layout, whatever its status, to the seven files: an earlier mini
`spec.md` is split at its `## ` lines (outside comments and fenced code),
each section going to the file the table above names and any other section
to `proposal.md`, every line keeping its bytes and order; an earlier
`spec-delta.md` is renamed `spec.md`. Locks and approvals still match after
the move. Missing files are written as `SDD new` writes them. It refuses the
whole run before any write when a folder holds both spec files, when a
`spec.md` with no `proposal.md` has no front matter, already has
`clarifications.md`, `design.md`, `tasks.md` or `verification.md` beside it,
or leaves a comment or code fence open. `specs/archive/` is never changed:
archived changes keep the layout they were archived in.

## Front matter (written by the script)

```yaml
---
id: 0001-parse-duration
title: Parse durations
type: feature            # feature | defect | hardening
size: mini
assurance: internal      # project level, or higher for this change
status: draft            # change only via SDD approve / SDD advance
capabilities: duration=DUR   # name=PREFIX, comma-separated
created: 2026-10-07
---
```

After a stakeholder round the front matter also holds
`stakeholder_returns: <label>=<fingerprint>,<label>=<fingerprint>`, one
entry per stored return in storing order, joined by a comma with no
space, written only by `SDD stakeholders return`. Never edit it.

A baseline's front matter also holds `baseline_from: none` (an initial
baseline) or `baseline_from: <id>` (the last archived change, for a catch-up
baseline), and for a catch-up `baseline_commit: <hash>|none`, the commit that
archived that change. `SDD baseline` writes both; never edit them. The
`baseline_from` key marks the change as a baseline, whatever its value.

To add a capability, edit `capabilities:` (e.g. `duration=DUR, cli=CLI`).
Names use lowercase and hyphens. Prefixes are 2–6 uppercase letters/digits. An
existing capability's prefix is fixed (see `specs/capabilities/*/spec.md`).

## Requirements

One block per requirement, under `## Requirements`:

```markdown
### REQ-DUR-001 Parse hours and minutes
When the user passes a duration string such as "1h30m", the parser shall
return the total number of minutes.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the string "1h30m" | parse is called | it returns 90 |
| N1 | validation | the string "abc" | parse is called | it raises ValueError · nothing is returned |
| N2 | validation | an empty string | parse is called | it raises ValueError · nothing is returned |

- N/A state: the parser is a pure function without state
- N/A dependency: the parser calls no other component or service
```

- **Heading:** `### REQ-<PREFIX>-<NNN> <title>`. Get the ID from
  `SDD next-req <PREFIX>` and never reuse one.
- **Statement:** one EARS sentence containing **shall**. The patterns are:
  - ubiquitous: `The <system> shall <response>.`
  - event: `When <trigger>, the <system> shall <response>.`
  - state: `While <state>, the <system> shall <response>.`
  - unwanted behavior: `If <condition>, then the <system> shall <response>.`
  - optional feature: `Where <feature is included>, the <system> shall <response>.`

  Keep the statement to the main rule. Failure behavior goes either:
  - as **scenarios under this requirement** (the default, and the shortest), or
  - as **its own `If…then` requirement**, when it is a rule worth naming
    (e.g. "If the file cannot be read, then the tool shall print … and exit
    with status 2"). An `If…then` requirement needs no happy path and no
    coverage walk, but at least one non-happy scenario. In the main
    requirement, point to it: `- N/A dependency: covered by REQ-DUR-003`.
- **Scenario table:** the header must be exactly
  `| ID | Category | Given | When | Then |`.
  - IDs are a letter plus a number: `S` for happy, `N` for negative, `B` for
    boundary (`S1`, `N1`, `B1`).
  - Use concrete data, so that each row maps to exactly one test.
  - Write `\|` for a pipe inside a cell.
- **Categories** (exact keys):

  | Key | Meaning | Required at |
  | --- | --- | --- |
  | `happy` | Nominal success | all levels (≥ 1 per requirement) |
  | `validation` | Missing, empty, malformed, wrong type, too long | internal+ |
  | `state` | Wrong state, duplicate/replay, out of order, expired | internal+ |
  | `dependency` | Timeout/error/partial failure of anything called; what the user sees, what is rolled back | internal+ |
  | `boundary` | Min/max, ±1, zero, one, many | production+ |
  | `access` | Unauthenticated, wrong role, someone else's resource | production+ |
  | `concurrency` | Double submit, simultaneous update | critical |
  | `combination` | Rules with ≥ 2 conditions: one scenario per combination | critical |
  | `invariant` | What must always hold (property-based test) | critical |

- **N/A lines:** a required category with no scenario needs
  `- N/A <key>: <reason>`. The reason must be real and at least 3 words, for
  example "the parser calls no other component or service", or
  "covered by REQ-DUR-003". Any requirement ID you mention must exist.
  "Not needed" is rejected.
- **Failure scenarios** (any category except `happy`): the Then asserts the
  visible error **and** that nothing else happened, e.g.
  `error "invalid email" · no order created · no charge`. Separate assertions
  with `·`.

### Changing existing behavior

Requirements already in `specs/capabilities/` are changed by restating them
with a tag:

```markdown
### REQ-DUR-001 [MODIFIED] Parse hours, minutes and days
<full new statement and full scenario table>

### REQ-DUR-002 [REMOVED] Parse seconds
Reason: seconds moved to the timer capability.
```

An untagged requirement is new. Its ID must not exist yet.

## Defect (type `defect` only)

```markdown
## Defect
- Symptom: "1h 30m" returns 60 instead of 90
- Reproduce: parse_duration("1h 30m")
- Current behavior: returns 60
- Expected behavior: returns 90; spaces between parts are allowed
- Violates: REQ-DUR-001          # or: spec gap — <why no requirement covers it>
- Root cause: the regex ignored spaces between parts
```

Every field except Root cause is required from the start. Root cause is
required before verification passes.

- **Code defect** (`Violates: REQ-…`): that requirement must be restated in
  this change as `[MODIFIED]`, carrying the regression scenario.
- **Spec gap:** a new or modified requirement carries it.

**Regression scenarios** use IDs `R1`, `R2`…, and their test's red run must
reproduce the bug.

## Topics (the proposal interview)

`## Topics` records the proposal interview (`method/interview.md`). It lives
in the main file: `proposal.md` (or `spec.md` for a mini change in the earlier layout).

```markdown
## Topics
| Topic | Answer | Source |
| --- | --- | --- |
| why | Guests give up when asked to create an account | product owner |
| must-never | N/A: no payment data is stored here | product owner |
```

- The header is `| Topic | Answer | Source |` (case and spacing ignored).
- Topic names, case ignored: the 9 core topics `why`, `outcome`, `users`,
  `today`, `scope`, `priority`, `must-never`, `unknowns`, `stakeholders`,
  and the conditional topics `terms`, `data`, `systems`, `constraints`,
  `quality`, `ui`, `risk`, `impact`. Another name is a warning.
- An answer is text, or `N/A: <reason>` with a reason of at least 3 words.
  Placeholders are refused as an answer or a source: an empty cell, `-`,
  `…`, `TBD`, `TODO` or a bare `N/A`.
- Source is free text: who gave the answer, `product owner` for the person
  in the session.
- Checked for `feature` and `hardening` changes while they are open (draft
  or clarifying): each core topic needs one row, and a topic recorded twice,
  a missing header or a second `## Topics` section is an error. The spec
  gate (the plan gate for a `mini`) refuses until it passes. Defect changes
  and changes past their gate are not checked.

## Terms (a change's domain terms)

`## Terms`, in the same file as Topics, lists the domain terms the change
uses or defines. The section is optional.

```markdown
## Terms
| Term | Meaning | Source |
| --- | --- | --- |
| hold | a booking kept for 15 minutes before payment | booking policy v3 |
```

- The header is `| Term | Meaning | Source |`. Every row needs a term, a
  meaning and a source that are not placeholders; a term (case ignored) is
  listed once.
- The meaning comes from a source named in the constitution's `## Domain`
  section, or from the product owner, never from general knowledge.
- While the change is open, a term whose meaning or source differs from
  `specs/lexicon.md` is a warning.
- Topics, Terms and Stakeholder input are locked with the spec at the spec
  gate (plan gate for a `mini`), when they hold text.

## Stakeholder input (a stakeholder round)

A stakeholder round (`method/stakeholders.md`) adds a folder to the change
and a table to its main file.

**The `stakeholders/` folder**, in the change folder:

- `interview.md`, written by `SDD stakeholders interview`: the interview
  instructions (`templates/stakeholder-interview.md`), then the change's
  Intent, Scope, Topics (`| Topic | Answer |`, without the `stakeholders`
  row) and Terms (`| Term | Meaning |`, only when the change has a term),
  then the app's context: `## Vision` (the constitution's Vision, only when
  it is not empty or declined) and one `## Current behavior (<name>)` per
  capability the change names whose living spec holds a requirement, one
  `- <title>` line per requirement, without its ID. Written again from the
  current text on each run.
- `returns/<label>.md`, one per stakeholder, copied byte for byte by
  `SDD stakeholders return <file>` and recorded in `stakeholder_returns`.
  Each return is preserved with the change: `SDD check` reports a missing
  return, or one whose text changed since it was stored (line endings and
  trailing spaces aside). Never edit one; a correction comes under its own
  label (`finance-2`).
- The folder is never spec text: no lock reads it, and `SDD archive` moves
  it with the change folder.

**The cut-off**: `SDD stakeholders close --evidence "<the product owner's
words>"` adds a `returns closed` row to `## Approvals`. After it,
`SDD stakeholders return` and `SDD stakeholders interview` refuse, and
`SDD approve intent` refuses a round without it.

**The return file**, written by the stakeholder's chat:

```text
# Stakeholder return
Change: 0050-guest-checkout
Stakeholder: finance

## Points
- P1 Refunds for guest orders must work like member refunds
- P2 Guests pay by card only
```

- UTF-8 text with no NUL byte. `SDD` reads the first line starting
  `Change:` (it must name the change), the first line starting
  `Stakeholder:` (a label of 1 to 40 lowercase letters, digits and
  hyphens) and each point line: `- P`, a number, a space, then the text.
  At least one point; a point ID is listed once.
- A line that, leading spaces removed, starts with `-` or `*`, a space, `P`
  or `p` and a digit but is not a point line is refused with its line
  number. Every other line is not read: the agent shows it to the product
  owner during the reconciliation.

**The `## Stakeholder input` table**, in the main file after `## Terms`
(after `## Topics` when there is no Terms section):

```markdown
## Stakeholder input
| Point | Input | Disposition |
| --- | --- | --- |
| finance.P1 | Refunds for guest orders must work like member refunds | merged |
| finance.P2 | Guests pay by card only | decided: guests pay by card only |
| support.P1 | Gift cards at checkout | drift: 0051-gift-cards |
```

- The header is `| Point | Input | Disposition |`. Point is
  `<label>.P<n>`, case ignored; Input is the point in the stakeholder's
  words, never empty.
- Disposition, keyword case ignored: `merged`; `conflict` (open: the
  product owner has not decided); `decided: <the product owner's
  decision>`; `drift: <change id>`, another change in `specs/changes/` or
  `specs/archive/`. Several points may name the same drift change.
- While returns are recorded, `SDD check` reports a missing section or
  header, a stored point with no row, a point with two rows, a row naming
  no stored point, an empty Input, an unknown disposition, an open
  `conflict`, a `decided:` with no decision and a `drift:` naming this
  change or no change. `SDD approve intent` refuses until it passes. A
  change with no recorded return is not checked.

## The lexicon (`specs/lexicon.md`)

The project's terms, written by `SDD init` and merged by `SDD archive`:

```markdown
# Lexicon

## Terms
| Term | Meaning | Source |
| --- | --- | --- |
| hold | a booking kept for 15 minutes before payment | booking policy v3 |
```

- Same table as a change's Terms. Text before `## Terms` and sections after
  it are kept as they are.
- Archive adds each new term at the end of the table, replaces in place the
  row of a term whose meaning or source changed, and prints
  `specs/lexicon.md: added …; changed …`. Every other line keeps its bytes.
- A lexicon with no Terms table, or with a bad row, fails the check of any
  change that has terms.

## Constitution: Vision, Domain and UI

`specs/constitution.md` has two sections the operator fills at `init`, and
a UI section that stays empty unless the operator opts out:

```markdown
## Vision
A booking service for small venues and their customers.

## Domain
Event venue booking.
- Source: booking policy v3
- Source: the venue manager

## UI
<!-- Leave this section empty: every screen is built from the UI standard
(method/ui.md). Write "declined" only when the operator opts out. -->
```

- `## Vision`: what the project is for and who it serves, or `declined`.
- `## Domain`: what the domain is, and at least one line
  `- Source: <document, role or system>` (`*` also works, case ignored),
  or `declined`.
- `SDD approve constitution` refuses an empty Vision and a Domain with no
  Source line. A constitution without these headings (written before 1.3.0)
  is approved as before; `status` and `check` then print a note asking for
  them.
- `## UI`, after `## Domain`: empty (the default: every screen is built
  from the UI standard, `method/ui.md`) or `declined` (the operator's
  opt-out, for the whole project; no reason after it). Comments and fenced
  code are ignored, case too, and a final period is allowed.
  `SDD approve constitution` refuses any other text with "the
  constitution's UI section must be empty or 'declined'", after the Vision
  and Domain checks. A constitution without the heading (written before
  1.6.0) is the default and gets no note.
- While the UI section reads `declined`, `SDD status` prints
  `ui: declined in the constitution (screens are not built from the UI standard)`.
  `status --json`, `check` and the gates never report it. Editing the
  section in an approved constitution is a constitution change: every gate
  refuses until it is approved again.

## Clarifications (Spec Critic rounds)

`## Clarifications` (in `clarifications.md`) holds
one block per review round. Start a round with `SDD round`, which lists
every requirement:

```markdown
### Round 1 — 2026-10-08 · Critic: same session

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-DUR-001 | issues | F1, F2 |

- F1 [coverage] REQ-DUR-001: no scenario for an empty string → fixed: N2 added
- F2 [ambiguity] REQ-DUR-001: is "90" minutes? → Q1
- Q1 Should "90" (no unit) count as minutes? A) yes B) no, reject — recommended: B
  - Answer: B — reject (operator, 2026-10-08)
```

In an ultra run (`method/ultra.md`) the agent answers with the Critic's
recommended option and records it as an assumption:
`  - Answer: B — assumption (ultra: the recommended option)`.

- **Verdict:** `ok` or `issues`. A `?` fails the check.
- **Finding types:** `ambiguity`, `contradiction`, `untestable`,
  `coverage`, `weak-negative`, `conflict` (with the living spec), `scope`.
- **Finding outcomes:** `→ fixed: …`, `→ accepted: …`,
  `→ rejected: <reason>`, or `→ Q<n>`. A finding without an outcome, or
  waiting on an unanswered question, fails the check.
- **Questions:** only substantive ones (`method/overview.md`, "Asking questions"). Each needs an `Answer:` line; an
  unanswered question counts as an open question and blocks the gate.
- **The gate:** when a Critic round is required, the **latest** round must
  audit every current requirement.
- **Runner:** the heading says who reviewed: `Critic: same session`,
  `Critic: fresh session` or `Critic: subagent (<tier>)` (from `SDD round`,
  `--fresh` or `--subagent <tier>`). At `production` and above, check warns
  unless the latest round ran in a fresh session or on a strong subagent.

Clarifications are review history. They aren't locked and don't count toward
the size cap.

## Known gaps

`## Known gaps`: one bullet per behavior this change deliberately does not
handle. It is required at `prototype`; write `- None` if there are none. At
other levels it's optional, and useful for things out of scope.

A gap is its bullet line: `sdd.py archive` carries each gap only to the
capabilities it concerns, and reads nothing from continuation lines. It picks
them in this order:

1. A **capability tag** ends the line: a space, then in parentheses one or
   more names of capabilities the change touches (lowercase, comma-separated,
   at most one space after each comma), then optionally a period:
   `- Output is not localized (cli).` or `- Units are English only (duration, cli)`.
   The gap goes to those capabilities with the tag removed (the period stays).
   A tag naming a capability the change doesn't touch isn't a tag.
2. Otherwise, the touched capabilities whose requirement IDs the gap names
   (`REQ-DUR-001`, with or without a scenario suffix; by prefix alone).
3. Otherwise, every capability the change touches.

## Design notes

`## Design notes` (mini: in `design.md`, after its label): just enough "how" for a small change: files or modules
touched, approach, test strategy. It must keep a line such as
``- Test command: `python3 -m unittest` ``. For `SDD replay` and `SDD mutate`,
add the command that runs **one** test: ``- Test one: `python3 -m unittest
{name}` ``, where `{test}` is a task's whole test line, and `{file}` and
`{name}` are its parts before and after `::`.

To run the tests of one capability at a checkpoint, add a **component**
command as a list line, one per design: ``- Test component: `python3 -m
unittest -k REQ_{prefix}_` ``. Every `{prefix}` stands for a capability's
requirement prefix. At the plan stage and later, `SDD check` refuses a command
without `{prefix}`, with a quote that isn't closed, or a second
`Test component:` line, and warns, without failing, when the design has no
such line or an empty one (the component checkpoints are then skipped).

To let `SDD test` read each test's outcome, add the path of the **JUnit
XML report** the runner writes: ``- Test report: `build/junit.xml` ``. The
path is relative to the folder that holds `specs/`, and should be
git-ignored. `SDD test` deletes it before each run and refuses a path that
is absolute, leads outside the project (its folders' symlinks followed), is
tracked by git or names a folder. Without the line, or with an empty one, a
run reports only its exit code and last 20 output lines: no per-test
outcome.

`SDD test` reads each of the lines it needs (`Test command:`, `Test one:`,
`Test component:`, `Test report:`) from the design's first list line with
that key, without backticks; a mention in prose doesn't count.

## execution-log.md

The execution log, an audit trail of every step the agents run on a change.
`SDD new` writes it with the header only; the agents append the entries, in
normal and ultra runs. `SDD` never reads it in any check, analysis, lock or
gate, and `SDD archive` moves it with the change folder.

```markdown
| Timestamp | Agent model | Effort level | Action | Result |
| --- | --- | --- | --- | --- |
| 2026-10-08T09:14:02Z | claude-opus-5-5 | high | Spec Critic: clarify round 1 | 3 findings, 1 question (Q1) |
| 2026-10-08T09:20:47Z | claude-opus-5-5 | default | decision: Q1 answered B (ultra) | the Critic's recommended option; blank input is rejected |
| 2026-10-08T10:02:11Z | claude-haiku-4-5 | medium | Implementer: T3 red run (SDD test T3) | exit 1 · AssertionError: None != 90 |
```

- **One row per agent step**: a phase run, a command, a decision and why, a
  task, a test run, a plan, an approval recorded, a defect, a pause.
  Appended at the end of the table when the step ends.
- **Timestamp:** UTC, `YYYY-MM-DDTHH:MM:SSZ`. **Agent model:** the model ID
  the host reports. **Effort level:** the effort the step ran at, or
  `default`. **Action:** the role, then the step. A decision is
  `decision: <what>`. **Result:** one line: the exit code, the red or green
  line, the verdict, the answer.
- Write `\|` for a pipe inside a cell.
- **Who writes:** the prime model writes the entries for its own steps; each
  subagent appends its own before it reports back. One writer at a time.
- A change created before 1.5.0 has no log; create it with the header above
  when logging starts.
- The agent reads the log to answer the operator's questions on progress
  and decisions, and in ultra to resume a run and to summarize it
  (`method/ultra.md`).

## Run files

`specs/.sdd/runs/last-run.log` holds the whole output of the last `SDD test`
run. The folder has a `.gitignore` holding `*`, so git ignores it.

## design.md: Failure modes and Contracts (standard)

A `standard` change's `design.md` holds two checked sections. Lines inside
HTML comments or fenced code blocks never count.

```markdown
## Components and interfaces
- interface: parse_duration

## Failure modes
- FM1 the text has letters → REQ-DUR-001.N1, REQ-DUR-001.N2
- FM2: the cache is stale → N/A: the parser keeps no cache

## Contracts
### parse_duration
- Input: `parse_duration(text: str)`; output: minutes as an int
- Errors: `ValueError` naming the bad text
```

- **Failure modes.** A bullet starts with `- ` or `* `, at any indent; other
  lines are ignored. An entry is one line: `FM<n>` (then a space, `:` or `—`),
  text, `→`, and an outcome. The line splits at its last `→`. An outcome is
  scenario references separated by commas, or `N/A`, then `:` or `—` and a
  reason of at least 3 words. A reference must name a scenario of the change
  or of a living-spec requirement the change neither modifies nor removes.
  FM numbers are unique and compare as integers (`FM01` is `FM1`). When
  nothing new can fail, the section holds a single `- None — <reason>`
  (case-sensitive, a reason of at least 3 words). At `designed` and later,
  `SDD analyze` reports a section with no entry: an error at `production`
  and above, a warning below.
- **Contracts.** Each `- interface: <name>` line (key in any case, outside
  `## Contracts`) needs one `### <name>` entry under `## Contracts`. Names
  are trimmed of spaces, then of surrounding backticks, and must match
  exactly; an interface listed twice needs one entry. `SDD check` reports a
  missing, nameless or repeated entry from the plan stage on, and warns
  about an entry no interface lists.

## Tasks

```markdown
- [ ] T1 REQ-DUR-001.S1 Parse "1h30m"
  - tier: light
  - test: tests/test_duration.py::test_REQ_DUR_001_S1_parses_hours_minutes
  - red: AssertionError: None != 90
  - green: 1 passed in 0.01s
- [ ] T2 REQ-DUR-001.N1 Reject "abc"
  - tier: mid
  - test:
  - red:
  - green:
```

- **Tier** (optional; check warns when a task has none): `light`, `mid` or
  `strong`, the model the Implementer runs on. A task escalated after each
  failed analysis keeps its history, one tier per step: `light → mid`,
  `light → mid → strong` (SKILL.md, Orchestration, "Escalation").

- One task per scenario, normally. Group scenarios into one task when the
  same minimal code satisfies all of them: several happy or boundary
  examples of one rule (e.g. `REQ-DUR-001.S1 REQ-DUR-001.S2 REQ-DUR-001.S3`).
  Then write all their tests first, and take one red run. Otherwise the second
  example passes at once and proves nothing. Keep each failure path in its own
  task.
- Put each negative task right after its happy path, never batched at the end.
- Tick `[x]` only once `red` and `green` are both recorded:
  - `red:` is the failing run, failing on an assertion about the behavior.
    `SDD check` rejects reds that show no failure, such as "1 passed".
  - `red: pre-existing — <reason>` is for behavior that already existed when
    the test was written. It is accepted, reported, and reviewed by the
    Verifier.
  - `(after T<n>)` in a red line (`red: pre-existing (after T3) — …`,
    `red: AssertionError (after T3): …`) says the claim holds only after an
    earlier task's code. `SDD replay` then checks it in the working tree
    only.
  - `green:` is the passing run. Write both lines by hand from the report
    of `SDD test`.

## Mutations

`## Mutations` (in `tasks.md`) lists the rules to
break on purpose. `SDD mutate` runs them; it doesn't count toward the size
cap.

```markdown
- M1 REQ-DUR-001.N1 src/duration.py
  - find: `if not text:`
  - replace: `if False:`
```

- One entry per mutation: an ID, the scenario whose test should catch it, and
  a file relative to the project root (not absolute, never `..`).
- The texts are everything between the line's first and last backtick, so
  leading spaces and inner backticks are kept. A replace line with two
  backticks and nothing between them deletes the find text. The find text
  must occur exactly once in the file, and the replace text must differ.
- `SDD mutate` runs the tests of the tasks that plan the scenario: before the
  mutation (they must pass), then after (at least one must fail). The result
  is `caught`, `survived` or `invalid`.

## The defect log (`specs/defects.md`)

The project's failing tests that the operator must decide on. It belongs to
the project, not to a change, and the script writes it: `SDD defect add`,
`SDD defect decide` and `SDD defect close`. Don't edit it by hand.

```markdown
# Defects

| ID | Status | Severity | Decision | Capability | Change | Test | Evidence | Close evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | open | critical | undecided | DUR | 0007-x | test_REQ_DUR_001_S1_parses |  |  |
```

- **ID** `D<n>`: one more than the highest number in the log, so a closed
  defect's number is never reused.
- **Status** `open` or `closed`; **Severity** `critical`, `major` or `minor`;
  **Decision** `undecided`, `fix-now`, `later` or `wont-fix`.
- **Capability**: the requirement prefix, from the first requirement ID in the
  test name or from `--capability`. **Change**: the active change, or
  `--change`. **Test**: the failing test's name. One test has at most one
  open defect.
- **Evidence**: the operator's words for the decision. **Close evidence**:
  what fixed the defect, or why it is closed.
- A row is `| ` and its cells joined by ` | `, then ` |`; an empty cell is two
  spaces between pipes, and a `|` inside a cell is written `\|`.

## Baseline files

**`findings.md`**, the baseline's findings report for the developers.
`SDD baseline` writes it as a `# Findings` heading and one comment. While the
baseline is open, `SDD check` needs a line of text outside comments and that
heading (else: "a baseline needs its findings report: write findings.md for
the developers"). Its content is described in `method/phases/baseline.md`,
step 6.

**`test-links.md`** (optional), links from the baseline's scenarios to
existing tests that prove them without naming them:

```markdown
| Scenario | Test |
| --- | --- |
| REQ-SES-001.N1 | tests/test_sessions.py::test_unknown_session_is_refused |
| REQ-SES-002.S1 | tests/test_sessions.py::ListTests::test_lists_all |
```

- The Test cell is `<path>::<name>`: the path is the text before the first
  `::`, the name the rest. A name holding `::` (a pytest ID) is found when
  each of its parts is in the file. A `|` is written `\|`.
- `SDD check` refuses, per row: a row without two cells, a Test cell without
  `<path>::<name>`, a scenario that is not the baseline's, a scenario linked
  twice, a path that is not a test file of the project (see "Test naming"),
  and a name the file doesn't contain; and a file without the header
  `| Scenario | Test |`, or one it cannot read.
- A valid link counts as a test for the baseline's `tests:` line, its
  coverage gaps and its hold, and for nothing else.

## The hold record (`specs/holds.md`)

The holds recorded by baselines' spec approvals with `--tests hold`. It
belongs to the project and only the script writes it: `SDD approve spec
--tests hold` adds a row, `SDD hold lift` lifts one. Don't edit it by hand.

```markdown
# Holds

| Baseline | Status | Since | Evidence | Lifted | Lift evidence |
| --- | --- | --- | --- | --- | --- |
| 0000-app-baseline | open | 2026-12-14 | Approve the baseline (operator, chat) |  |  |
```

- **Status** `open` or `lifted`; dates `YYYY-MM-DD`; Lifted and Lift evidence
  stay empty while the hold is open. A `|` in a cell is written `\|`, a line
  break as a space.
- An open hold closes by itself while every scenario the baseline added or
  modified, as the living spec holds it now, has a test or a valid link in
  the archived `test-links.md`. The closure is computed at each read and
  never written.
- With no file there is no hold. A file without the header, a row without 6
  cells, an unknown status, or a file that can't be read is invalid: `SDD
  status` shows `holds: <problem>`, and the plan gate of a feature change and
  `hold lift` refuse.

## Test naming

The test that proves a scenario carries its full ID in any style the stack
allows: `test_REQ_DUR_001_N1_rejects_letters`, `it("REQ-DUR-001.N1 rejects
letters")`, `TestREQ_DUR_001_N1`. `SDD check --stage verify` searches all
**test files** outside `specs/` for each scenario ID. Test files are files
in a `test`, `tests`, `__tests__`, `spec` or `testing` folder, or named
`test_*`, `*_test.*`, `*.test.*`, `*.spec.*` or `*Test.*`. A mention in a
README or a code comment doesn't count.

## Verification, Open questions, Approvals

- `## Verification`: written by the Verifier (see `method/roles/verifier.md`).
  It ends with a **verdict line**, `Verdict: PASS` or `Verdict: GAPS — <why>`.
  `approve results` (standard, or a `mini` change run in ultra) and
  `advance verified` (mini) proceed only when the latest verdict line says
  PASS. That word can be in any case and
  followed by more text. A list marker or `**emphasis**` is fine, but lines
  in code blocks, comments or tables don't count, and words other than PASS
  or GAPS (such as PASSED) are refused.
- `## Open questions`: write each unknown as `[NEEDS CLARIFICATION: …]` at
  the place where it matters. Plan approval is refused while any marker
  remains. When the operator answers, replace the marker with the decision and
  log it here as `- <question> → <answer> (operator, <date>)`.
  In ultra, an open question the agent settles is logged as `- <question> →
  <answer> (assumption, ultra, <date>)` and listed in the findings.
- `## Amendments`: one line per spec change made after approval,
  `- A<n> <date>: <reason> → <what changed>`. `SDD approve amend` requires one
  new entry per amendment.
- `## Approvals`: a table written only by `SDD approve`. A change past
  `draft` must have a `plan` row; `SDD check` fails otherwise. The Gate
  cells, matched exactly once trimmed of spaces:
  - `intent`: the operator's approval of the documented intent
    (`SDD approve intent`, at `draft` or `clarifying`). The status stays as
    it is.
  - `spec (ultra)` and `plan (ultra)`: a spec or plan approval recorded in
    an ultra run (`SDD approve spec|plan --ultra`), with the intent row's
    evidence. Each counts as its gate's approval. A change with one is run
    in ultra; a `mini` change run in ultra then needs a `results` row to
    reach `verified`.
  - `constitution`, `spec`, `plan`, `results`, `amend` as their commands
    say. Any other spelling, such as `Plan (Ultra)`, is an ordinary cell.
- The size cap excludes Clarifications, Tasks (including test/red/green evidence), Verification, Amendments, Approvals and comments; spec and design still count. Task coverage and evidence checks still apply.
- After plan approval, the front matter carries `spec_hash`, the lock. Never
  edit it.
- **The intent lock.** `SDD approve intent` stores `intent_hash`, a
  fingerprint of Intent, Defect (without its Root cause line), Scope, and
  Topics, Terms and Stakeholder input when they hold text. While the change
  is open (`draft` or `clarifying`), an edit to those sections makes
  `SDD check` fail with
  "the spec changed since it was approved (the approved intent: …)" until
  `SDD approve amend` locks the intent again. From the spec gate (the plan
  gate for a `mini`) the spec lock covers them. Never edit `intent_hash`.
  After a stakeholder round, `SDD approve intent` also refuses while the
  round is open (no `returns closed` row) or the stakeholder input is not
  reconciled, and `SDD approve spec` (`plan` for a
  `mini`) refuses the change until it has an `intent` row.

## UI records (projects with a UI)

A project that ran `SDD ui setup <folder>` has three more records. All three
are written by `SDD`; don't edit them by hand. How to work with them is in
`method/ui.md`.

- **`specs/ui.json`, the UI record.** The UI folder, the standard version,
  each shipped file's fingerprint as written (its base), the files kept by an
  update, the files to review, and the hashes at the last design approval. A
  project has a UI when this file exists. It is part of the design
  fingerprint, so an edit to it is drift.
- **`<folder>/design/`, the design profile.** `theme.css` holds the theme;
  a missing `theme.css` means the profile is missing, which is drift.
  `approved.json` lists the shipped files that differed from their base at
  the last design approval. The project's own components go in
  `design/components/`.
- **`specs/design-approvals.md`, the design approvals.** An `## Approvals`
  table, `| Gate | Date | Evidence |`, written by `SDD approve design`. Each
  row is `design` (the first) or `design (re-approval)`, and its evidence
  ends with `· fingerprint <12 hex digits>`. The newest row is the reference
  for drift.
