# SDD method overview

## The two dials

Every change runs with two independent settings. **Size decides the
paperwork. Assurance decides the proof.**

- **Size** is set per change: how big is this change? Available: `inline`,
  `mini` and `standard` (`full` comes later).
- **Assurance** is set once per project in `specs/constitution.md`: how much
  trust does the product need? The levels are `prototype`, `internal`,
  `production` and `critical`. Approving the constitution records a
  fingerprint. Later edits are reported, block the gates, and take effect
  only once re-approved; while they're pending, the last approved level stays
  in force, and a lowered level is recorded as lowered. A change may raise its own level (`new
  --assurance`). Lowering it needs a recorded waiver, which isn't available yet.

### Sizes

| Size | When | What happens |
| --- | --- | --- |
| `inline` | Typo, copy change, one-line fix, config tweak, dependency bump | No spec files. Just do it when asked. If behavior changes, write the failing test first. The commit message cites the requirement or bug touched. If the fix contradicts a requirement in `specs/capabilities/`, it isn't inline: start a `mini` change. |
| `mini` | One area, up to ~5 requirements, no new component or interface | The change folder's seven files (below); `design.md` holds short Design notes only. One gate: the operator approves spec + plan together. |
| `standard` | Several areas, or a new component, interface or data model | The same seven files; `design.md` adds failure modes and contracts. Three gates: **spec**, **plan**, **results**. |

`full` (migrations, public APIs, security models, irreversible operations)
isn't available yet. Use `standard`, and tell the operator once that the
extra `full` safeguards (a design gate, checked contract content, decision
records) are missing.

What the words mean:
- **New component:** a new service, a new module boundary that others
  depend on, or a new data store.
- **New interface / public API:** a contract that other systems or teams
  consume, such as an HTTP API, a schema, an event, or a file format read
  elsewhere.
- Not either of these: a new command or option inside an existing tool, a new
  function inside an existing module, or tightening an internal function.

Pick the size by asking from the top, and stop at the first "yes":
1. Migration, public API, security model, irreversible? → `full` (not yet; use `standard`)
2. Several areas, or a new component or interface? → `standard`
3. One area, up to ~5 requirements, nothing new? → `mini`
4. Typo, one-line fix, config tweak? → `inline`

### Assurance: what each level requires

| | `prototype` | `internal` | `production` | `critical` |
| --- | --- | --- | --- | --- |
| Tests first | Happy path | Every scenario | Every scenario | Every scenario |
| Failure categories required | none: keep a **Known gaps** list | validation, state, dependency | + boundary, access | + concurrency, combination, invariant |
| A failure scenario's Then asserts | — | The error + nothing else happened | The error + no side effects + state unchanged | Same as production |
| Coverage review | Flag open questions only | Self-audit; `SDD check` enforces coverage. A Critic round (`clarify`) is required for `standard` changes. | Critic round required at any size, by a strong subagent or in a fresh session | Same as production, every round |
| Verification | Tests pass | Tests pass, coverage reported if available | + blocking coverage on the diff, adversarial probe *(v2)* | + mutation and property-based tests *(v3)* |

`SDD check` enforces the category requirements at **every** level. Independent
review at `production` (a strong subagent or a fresh session) is recorded and
warned about, not yet enforced. Blocking diff coverage and the adversarial
probe for `production` aren't built yet, and the `critical` signals come in v3. When a change is at
those levels, tell the operator this once.

## Changing code that has no spec yet

To record what existing code does before changing it, run a **baseline**
(`method/phases/baseline.md`): it drafts the spec from the code, touches no
code, and its spec approval writes the living spec. A project with no
archived change gets an initial baseline (0000); a project with archived
changes gets a catch-up baseline for what changed since the last one.

When a change alters behavior that exists in code but not in
`specs/capabilities/`, and no baseline records it:
- Write the **new** behavior as a normal, untagged requirement.
- Add a line to Scope: `- Changes existing behavior: <old> → <new>`, for
  example "parse_duration returned 0 for garbage → now raises ValueError". It
  appears in the review digest, so the operator approves it knowingly.
- Existing tests that encode the old behavior are updated by the Implementer
  and listed in the implement report.

## Lifecycle of a change

```text
draft ──(operator approves: SDD approve plan)──► planned ──► implementing ──► verifying ──► verified ──► archived
                                                                  ▲               │
                                                                  └── gaps found ─┘
any non-final status ──► blocked | abandoned
```

| Phase | Role | Status after |
| --- | --- | --- |
| `quick` or `propose` → `specify` → `tasks` | Spec Author, then Planner | `draft` |
| `approve` | Operator (you record it) | `planned` |
| `implement` | Implementer | `implementing` |
| `verify` | Verifier | `verified`, or back to `implementing` |
| `archive` | Spec Steward | `archived` (folder moved to `specs/archive/`) |

The **gate** is the operator's approval of the plan. Before it, nobody touches
production code for this change.

A **`standard`** change has three gates:

```text
draft ─(clarifying)─► SPEC GATE ─► spec-approved ─► design ─► designed ─► tasks ─► PLAN GATE ─► planned
  ─► implementing ─► verifying ─► RESULTS GATE ─► verified ─► archived
```

| Phase | Role | Status after |
| --- | --- | --- |
| `propose` → `specify` | Spec Author | `draft` |
| `clarify` | Spec Critic, then Spec Author | `clarifying` |
| `approve` (spec) | Operator | `spec-approved`: the spec is locked |
| `design` | Architect | `designed` (`SDD advance designed`) |
| `tasks` → `analyze` → `approve` (plan) | Planner, then the operator | `planned` |
| `implement` → `verify` | Implementer, Verifier | `verifying` |
| `approve` (results) | Operator | `verified` |
| `archive` | Spec Steward | `archived` |

A standard `design.md` lists its **failure modes**, each answered by a
scenario or an N/A reason, and a **contract** entry for each new interface
(`method/format.md`). `SDD analyze` checks them with the design trace, and
the plan gate runs the same analysis.

**Every change starts with the proposal interview** (`method/interview.md`):
a fixed set of topics, answered in the operator's words and recorded in a
`## Topics` table that `SDD check` reads before the spec gate. It ends with
the operator's approval of the documented intent (`SDD approve intent`):
Intent, Scope, Topics and Terms, or a defect's Defect section. The status
stays `draft`, and the intent is locked: an edit to it needs an approved
amendment. The intent approval is optional in a normal run and required in
ultra, and after a stakeholder round (`method/stakeholders.md`): input from
stakeholders outside the session, gathered through one interview file and
reconciled with the operator before the intent approval.

**Ultra** (`method/ultra.md`) runs every step after the intent approval
without the operator, up to the end of verification, and only when the
operator asks for it. The spec and plan approvals are recorded with
`--ultra` and the intent approval as their evidence; the results approval
stays the operator's, after a findings report and discussion, at every size.

**Every change keeps an execution log** (`execution-log.md`): one entry per
agent step, with timestamp, model, effort, action and result, in normal and
ultra runs (`method/format.md`).

**The approved spec is locked.** Approval stores a fingerprint of Intent,
Defect, Scope, Requirements and Known gaps, plus Topics, Terms and
Stakeholder input when they hold text. Changing any of them later is an
**amendment**: logged, shown to the operator and approved (`sdd amend`).
Until then, `SDD check` fails. Tasks and Design notes stay editable.

**Defects** are changes of type `defect` (`sdd bug`). They carry a `## Defect`
record and at least one regression scenario (`R1`). That scenario lands in the
living spec, so the bug can't return silently.

## Files

```text
specs/
  constitution.md            # vision, domain, assurance level + non-negotiable rules (operator-approved)
  lexicon.md                 # the project's domain terms, each with its source (merged by SDD archive)
  capabilities/<name>/spec.md  # LIVING spec: current approved behavior (written by SDD archive)
  changes/NNNN-slug/           # an in-flight change, mini or standard: proposal.md (front
                               #   matter, intent, scope, topics, approvals), spec.md
                               #   (requirements, known gaps), clarifications.md, design.md
                               #   (mini: design notes; standard: with failure modes and
                               #   contracts), tasks.md, verification.md, execution-log.md
  changes/NNNN-slug/execution-log.md  # every change: one entry per agent step (never checked)
  changes/NNNN-slug/stakeholders/     # after a stakeholder round: interview.md and returns/<label>.md (kept)
  changes/NNNN-slug/findings.md       # a baseline: its findings report for the developers
  changes/NNNN-slug/test-links.md     # a baseline: links from its scenarios to existing tests (optional)
  archive/NNNN-slug/           # finished changes, each in the layout it was archived in
  holds.md                     # holds recorded by baselines' spec approvals (written only by SDD)
  .sdd/active                  # the active change ID
  ui.json                      # projects with a UI: the UI record (method/ui.md)
  design-approvals.md          # projects with a UI: the design approvals
<folder>/design/             # projects with a UI: the design profile (theme.css)
AGENTS.md                    # SDD section (read by Codex)
CLAUDE.md                    # contains @AGENTS.md (read by Claude Code)
```

The grammar of the change files (requirements, scenario tables, N/A lines,
tasks and evidence) is in `method/format.md`. Read it before writing or
editing a spec. Changes created before 1.7.1 may still be in an earlier
layout (one mini `spec.md`, or a standard `spec-delta.md`); `SDD` reads them
as before, and `SDD migrate` moves them to the seven files.

## The script

| Command | Use |
| --- | --- |
| `SDD init --assurance <level> [--force]` | Create `specs/` (with `specs/lexicon.md`) and wire AGENTS.md/CLAUDE.md; `--force` refreshes the folders, the wiring and a missing lexicon only |
| `SDD new <slug> --title "…" --capability name=PREFIX [--size mini\|standard] [--type feature\|defect\|hardening] [--assurance <higher level>]` | Create a change (the seven files, the execution log with its header only) and make it active |
| `SDD baseline <slug> --title "…" [--capability name=PREFIX]…` | Create a baseline (`method/phases/baseline.md`): numbered 0000 when nothing is archived, else the next number with `baseline_from` and `baseline_commit` and the list of files changed since the last archived change; the eight files (`findings.md` included); a `note:` line per open change that adds requirements. Refuses while another baseline is open |
| `SDD next-req <PREFIX>` | Next free requirement ID |
| `SDD round [--fresh \| --subagent <tier>]` | Start a Spec Critic round: appends it to Clarifications with every requirement listed, headed with who runs it |
| `SDD check [--stage spec\|plan\|implement\|verify]` | Validate the active change. Exit 1 = errors. |
| `SDD analyze [--change <id>] [--json]` | Check's plan report plus the cross-artifact findings: design trace, failure modes and contracts (standard), clause and balance warnings. Read-only. Exit 1 = errors. |
| `SDD next [--change <id>]` | The remaining steps to the next gate, `1. sdd <phase>` …, then a `gate:` line. Read-only. |
| `SDD status [--json]` | Summary + next step. For an open baseline, a `tests: <n> of <m> scenarios have a test (<k> by link)` line. Whether or not a change is active, one `hold:` line per open hold (waiting or closed), or `holds: <problem>` for an invalid record; `--json` lists them under `"holds"` |
| `SDD approve constitution\|intent\|spec\|plan\|results\|amend --evidence "…" [--ultra]` | Record an operator approval. `constitution` records its fingerprint (and refuses an unchanged or invalid one). `intent` (draft or clarifying) checks the intent, the interview and, after a stakeholder round, its close and the reconciliation, then locks the intent; the status stays. `spec` (standard) or `plan` (mini) locks the spec, and refuses a change that had a stakeholder round and has no `intent` row. `plan` runs the analysis and refuses on its errors. `results` (standard, or a mini change run in ultra) needs a PASS verdict and marks it verified. `amend` needs a logged spec change and a clean check, then re-locks the spec, or the intent of an open change. `--ultra` marks a `spec` or `plan` approval in an ultra run and needs an `intent` row; every other gate refuses it, and so does a baseline's spec approval. `spec --tests hold\|proceed` is a baseline's spec approval: it records the operator's test decision, writes the living spec (with a coverage gap per capability where scenarios lack a test), for `hold` an open row in `specs/holds.md`, and archives the baseline. While a hold is open and not closed, `plan` refuses a feature change. |
| `SDD advance clarifying\|designed\|implementing\|verifying\|verified\|blocked\|abandoned` | Move the status (`verified` for mini only; standard, and a mini change run in ultra, use `approve results`). A blocked change returns only to the status it had. |
| `SDD archive` | Merge a verified change into `specs/capabilities/` (requirements, known gaps, history line) and archive it |
| `SDD use <change-id>` | Switch the active change |
| `SDD migrate` | Move every change in `specs/changes/` that is in an earlier layout to the seven files, keeping every line; `specs/archive/` is never changed. Refuses before any write on a folder it can't move |
| `SDD stakeholders interview\|return <file>\|close --evidence "…"` | The stakeholder round of the active change (`method/stakeholders.md`). `interview` (an open feature or hardening change with no `intent` row) checks the interview and scans for private details, then writes `stakeholders/interview.md`. `return <file>` copies a stakeholder's return to `stakeholders/returns/<label>.md` and records it in the front matter. `close` records the product owner's cut-off (a `returns closed` row); after it, `return` and `interview` refuse. |
| `SDD replay --base <rev>` | Rerun each ticked task's test at the base revision and now; report each as confirmed or a mismatch. Needs git and a `Test one:` line. |
| `SDD mutate` | Run the planned `## Mutations`; report each as caught, survived or invalid. Needs git and a `Test one:` line. |
| `SDD test T<n>\|component <PREFIX>\|full [--change <id>]` | Run one step with the design's command and print its report: the result and each failed test with its message. Writes the whole output to `specs/.sdd/runs/last-run.log`, which git ignores. Exit 1 when a test failed, when the command failed with no failure in the report, or on a refusal. |
| `SDD sort-failures <file> [--passed-before <list>] [--change <id>]` | Sort failing test names (one per line) into `regression` (a ticked task plans its scenario), `expected` (the change's scenario, task not done) and `outside`, then a `sorted:` line. With `--passed-before`, a failing test on that list of tests that passed before the run is a `regression`. Writes nothing. Exit 1 = a regression. |
| `SDD hold lift <baseline-id> --evidence "…"` | Lift a baseline's open hold on the operator's words: its row in `specs/holds.md` gets `lifted`, the date and the evidence; nothing else changes. Never in ultra |
| `SDD defect add\|decide\|close` | The project's defect log, `specs/defects.md`. `add --test <name> --severity critical\|major\|minor [--capability <PREFIX>]` records an open, undecided defect for a failing test. `decide D<n> fix-now\|later\|wont-fix --evidence "<the operator's words>"` records the operator's decision. `close D<n> --evidence "…"` closes a decided defect with what fixed it, or why it is closed. |

All take `--change <id>` to target a change other than the active one, where
relevant.

## Asking questions

Ask every substantive question and only those, most important first, with no
count limit. A question is substantive when only the operator can answer it (a
product decision) and its answer changes a requirement, a scenario, the scope,
a must-never or the plan. What the code, the repository, an earlier answer or a
safe default settles is decided and recorded as an assumption, shown at the
gate. Wording and format are not asked. Each question gives options and your
recommendation. In ultra the agent answers each question with that
recommendation and records it as an assumption, listed in the findings
(`method/ultra.md`).

## Reporting to the operator

Keep reports short and decision-oriented:
- what you did (files touched);
- the check result in one line (`check: OK · 3 REQs · 9 scenarios (3 happy, 6 negative) · 0 open questions`);
- at a gate, a **review digest**: each requirement's one-line rule, its
  scenarios as short phrases, N/A reasons, known gaps, **behavior changes to
  existing code**, assumptions you made, and open questions;
- the single next command, using the operator's prefix (`/sdd` or `$sdd`).
