# SDD — spec-driven development for Claude Code and Codex

**Write the spec first, get it approved, then build it test-first.**

SDD is a skill for AI coding agents. It works in Claude Code (`/sdd …`) and
Codex (`$sdd …`). For each change, the agent writes a short spec, you approve
it, and the agent builds it test-first. A Python script checks the agent's
work against the spec at every step, and each finished change is merged into
a **living spec** of how your system behaves.

**Why we built it.** We needed to adapt quickly and build our own tools for
our work, with agents writing the code. We wanted the agent to stay inside
what was agreed, and we wanted proof that what it built does what was agreed.

**How we built it.** We started on 7 October 2026 with a study of seven
spec-driven tools (Spec Kit, Kiro, OpenSpec, BMAD, GSD, Agent OS and Tessl)
and kept what each does well. See [how SDD compares](#how-sdd-compares) and
the full study in [sdd-skill-study.md](sdd-skill-study.md).

## What SDD does differently

| | |
| --- | --- |
| **A script enforces every gate** | Approvals are recorded with your words, and the approved spec is locked. The agent can't skip a step or approve its own work. |
| **Process sized to the change** | A small fix gets short design notes and one approval. Payment code gets full failure coverage and independent review. |
| **Failure cases are required** | The script checks that each requirement covers the failure cases its risk level calls for, at the spec gate. |
| **Layered tests, less re-testing** | Tests run per task, per component, then once for the whole solution. Nothing re-tests the whole solution for each task. |
| **Verified with evidence** | An independent Verifier reruns each task's failing test and breaks rules on purpose. Results need its PASS. |
| **One living spec** | Each change merges into one spec of the whole system, which stays current after the code ships. |
| **Cheaper models for routine work** | Strong models are kept for hard tasks and review. In change 0005, 65 of 71 tasks ran on cheaper models. |
| **Plain files, no lock-in** | Specs and state are plain files in git. Work moves between Claude Code and Codex. The script uses only the Python standard library. |

> **Status: version 1.8.4, v1 complete.** The `mini` and `standard` sizes
> work end to end at every assurance level, and a scripted test runner runs
> a task, a component or the full suite and reports the failed tests. Each
> change starts with a proposal interview on a fixed set of topics, and
> each project keeps a lexicon of its domain terms. On request, ultra mode
> runs every step after your intent approval without you, up to a findings
> report after verification, and every change keeps an execution log
> (1.5.0). A UI standard ships with the skill (1.2.0), and every screen is
> built from it unless you record an opt-out in the constitution (1.6.0).
> Before you approve the intent, stakeholders outside the session can add
> their input through one interview file they run in their own chat, and
> you decide every conflict (1.7.0). Every change has the same seven files
> with the same names, whatever its size (1.7.1). The interview file gives the
> stakeholder's chat the app's Vision and current behavior, and a follow-up
> depth the stakeholder chooses (1.8.0). A baseline records what existing
> code does as a spec, and you decide whether new work waits for the missing
> tests (1.8.3). Resilience is reviewed from proposal through verification,
> with proof scaled by assurance and scoped exceptions approved by the
> product owner (1.8.4). SDD is developed with SDD, at `production`
> assurance. Next, in v2: impact-targeted testing, retiring resolved known
> gaps, `harden`, releases, deploy and the rest of `production` assurance. One developer per codebase
> today. What each version changed is in the [release notes](RELEASE_NOTES.md);
> what comes next is in the [roadmap](#roadmap).

---

## Contents

- [Requirements](#requirements) · [Install](#install) · [Your first change](#your-first-change)
- [How it works](#how-it-works)
- [Tests in three layers](#tests-in-three-layers)
- [The two dials](#the-two-dials)
- [The script, sdd.py](#the-script-sddpy)
- [How SDD compares](#how-sdd-compares)
- [Working with existing code](#working-with-existing-code) · [Building a UI](#building-a-ui)
- [Reference](#reference) · [Current limitations](#current-limitations)
- [Roadmap](#roadmap) · [Release notes](RELEASE_NOTES.md)
- [FAQ](#faq) · [Development](#development) · [License](#license)

---

## Requirements

- [Claude Code](https://code.claude.com) and/or [Codex](https://developers.openai.com/codex).
- Python 3.8 or newer, on your `PATH` as `python3`. Only the standard library
  is used; v0 was tested on Python 3.14.
- A git repository for your project (recommended: specs are meant to be
  committed with the code).

## Install

```bash
git clone https://github.com/fpapleux/sdd-skill.git
cd sdd-skill
./install.sh
```

`install.sh` symlinks `skill/sdd` into `~/.claude/skills/sdd` and
`~/.codex/skills/sdd`, skipping any tool that isn't installed. It never
overwrites an existing folder.

| Task | How |
| --- | --- |
| Check it works | Open a project and type `/sdd status` (Claude Code) or `$sdd status` (Codex). |
| Update | `git pull` in your `sdd-skill` checkout. The symlinks make it live at once. |
| Uninstall | `./install.sh --uninstall` removes only the links that point at this checkout. |
| Install for one project only | Copy or symlink `skill/sdd` into that project's `.claude/skills/sdd`. |

Restart your agent session after installing, so that it discovers the skill.

## Your first change

Inside your project:

```text
/sdd init
```

The agent asks one question to set your project's **assurance level** (see
[the two dials](#the-two-dials)). Then it creates `specs/` and adds a short SDD
section to `AGENTS.md` (plus `@AGENTS.md` in `CLAUDE.md`), and shows you a
one-page **constitution** to approve. The constitution holds the project rules
every change is checked against, plus the product **vision** and the
**domain** (what it is, and the verified sources its knowledge comes from),
which the agent asks you for; you can answer "declined". Init also creates
`specs/lexicon.md`, the project's **lexicon** of domain terms.

```text
/sdd quick "Add a total command that sums durations listed in a file"
```

The agent first runs the **proposal interview**: a short set of questions
on why you want the change, what success looks like, who uses it, how it
works today, what is in and out, its priority, what must never happen, what
is unknown and who else has a say. It records your answers in your words.
Then it writes the change in its folder, `specs/changes/0001-total-command/`
(`proposal.md`, `spec.md`, `design.md`, `tasks.md` and the rest), and checks
it with the script. It
asks you only the questions that are product decisions (for example, *"A line
that can't be parsed: A) stop with an error, or B) skip it?"*), then shows a
short review digest:

```text
REQ-DUR-001  Parse "1h30m", "45m", "2h" → minutes; anything else raises ValueError
             scenarios: 3 happy · 4 invalid inputs · state/dependency: N/A (pure function)
REQ-DUR-002  `total <file>` prints the sum; bad line → exit 1; unreadable file → exit 2
             scenarios: 2 happy · 2 boundary (empty file) · 4 failure
Behavior change: parse_duration returned 0 for garbage → now raises ValueError
check: OK · 2 REQs · 15 scenarios · 15 tasks · 0 open questions
Approve this spec and plan?
```

```text
/sdd approve
/sdd implement all      # failing test first, then code, for every scenario
/sdd verify             # re-runs everything, checks each test against its scenario
/sdd archive            # merges the change into specs/capabilities/
```

At any time, `/sdd status` shows where things stand and the single next step,
and `/sdd next` lists every step to the next gate.
In Codex, type `$sdd` instead of `/sdd`.

If you prefer to go step by step instead of using `quick`:
`propose` → `specify` → `tasks` → `approve`.

Bigger work (several areas, or a new component or interface) is a
**`standard`** change: the same files, a fuller design (failure modes,
contracts) and three approvals instead of one.
The next section walks through it.

## How it works

### Eight steps and three approvals

A `standard` change goes through eight steps. You approve three times: the
spec, the plan and the results.

| # | Step | What happens | Command | Gate after it |
| --- | --- | --- | --- | --- |
| 1 | Propose | The proposal interview, then intent and scope; the agent suggests a size, you confirm | `/sdd propose "Guest checkout"` | |
| 2 | Specify | Requirements and scenarios | `/sdd specify` | |
| 3 | Clarify | The Spec Critic audits every requirement and asks the substantive questions | `/sdd clarify` | **✓ spec** (now locked) |
| 4 | Design | Approach, components, failure modes, contracts | `/sdd design` | |
| 5 | Tasks | Test-first plan, with a model tier per task; `analyze` checks design, spec and tasks against each other | `/sdd tasks` · `/sdd analyze` | **✓ plan** |
| 6 | Implement | A range of tasks on one authorization, test-first | `/sdd implement all` | |
| 7 | Verify | An independent Verifier checks the work against the spec | `/sdd verify` | **✓ results** |
| 8 | Archive | The change is merged into the living spec | `/sdd archive` | |

A `mini` change runs the same loop in the same files with **one approval**: you
approve the spec and the plan together. Until then, the agent doesn't touch
production code for that change.

### The proposal interview, the vision and the lexicon

Every feature change starts with the same interview
([`method/interview.md`](skill/sdd/method/interview.md)). The agent asks one
topic at a time, in plain words with an example, and stops once it knows
what you want: the details come later, in `specify`.

- **9 core topics**, always: why, outcome, users, today, scope, priority,
  must-never, unknowns, stakeholders. Each is answered or marked
  `N/A: <reason>`.
- **Conditional topics**, when an answer points to them: terms, data,
  systems, constraints, quality, ui, risk, impact.
- The answers go in a `## Topics` table in the change, with who gave them.
  The script refuses the spec gate until every core topic is covered.
- A `standard` change covers every topic, a `mini` the core topics in a line
  or two each, and a bug fix uses its defect intake instead.
- When the stakeholders topic names people whose input you want, the agent
  writes one interview file (`sdd.py stakeholders interview`) that you read
  and email to them. Each runs it in their own Claude or Codex chat and
  sends back a return file of numbered points. You load each return
  (`sdd.py stakeholders return <file>`). When you say every return is in,
  the round is closed (`sdd.py stakeholders close`) and no later return is
  taken; the agent then goes through every point with you: merged, a
  conflict you decide, or drift that becomes a new draft change. The
  script refuses the intent approval until the round is closed and every
  point has its row, and keeps each return with the change
  ([`method/stakeholders.md`](skill/sdd/method/stakeholders.md)).

The **vision** (what the project is for) and the **domain** (its business
area and the sources its knowledge comes from) are asked once, at `init`,
and kept in the constitution. Domain terms come only from those sources,
never from the model's general knowledge: a change records each term with
its meaning and source in a `## Terms` table, and `archive` merges them
into `specs/lexicon.md`. This repository's own lexicon is
[`specs/lexicon.md`](specs/lexicon.md).

### What you approve

- Nothing moves past `draft` without your recorded approval. The script
  enforces it, and the agent can't approve.
- The approved spec is fingerprinted. Editing it afterwards fails the check
  until you approve a logged amendment (`/sdd amend`).
- Results need a PASS verdict from the Verifier.
- Each failure found during a run is logged as a defect for you to decide.
- After the interview you can approve the documented intent
  (`approve intent`); it is then locked like the spec.
- **Ultra**, only when you ask for it (`/sdd ultra`, or "run this in
  ultra"): after your intent approval the agent runs every step up to the
  end of verification without you, records the spec and plan approvals as
  `spec (ultra)` and `plan (ultra)` with your intent approval as evidence,
  and answers the Critic's questions with the recommended option. It then
  reports every finding, assumption, workaround and open defect, and goes
  through each with you; the results approval stays yours, at any size.
  Nothing is archived, merged, pushed or tagged before it.
- Every change has an `execution-log.md`: one entry per agent step, with
  timestamp, model, effort, action and result. The script never checks it.

### Roles

The agent works through a sequence of roles. Each role has a boundary: what
it may write, and what it must not do. Handoffs happen through the spec file,
not through conversation.

| Role | Writes | Must not |
| --- | --- | --- |
| **Spec Author** | Intent, scope, requirements, scenarios, known gaps | Choose technology, write code, invent product decisions |
| **Spec Critic** | Review rounds: a verdict per requirement, findings, substantive questions | Edit the spec, or answer its own questions |
| **Architect** | `design.md` for `standard` changes: approach, components, test strategy | Change requirements, or design behavior the spec doesn't ask for |
| **Planner** | Test-first tasks (plus design notes in `mini`) | Change requirements |
| **Implementer** | Code, tests, red/green evidence | Change the spec (it stops and asks instead) |
| **Verifier** | Verification report, gap tasks | Fix code, or trust a ticked box without re-running |
| **Spec Steward** | The living spec (via the script) | Accept behavior that was never approved |
| **You (operator)** | Intent, answers, approvals | — |

### Models sized to the work

Where the host has subagents (Claude Code), the model you talk to is the
**prime model**. It keeps the conversation, the gates and every approval, and
hands each role's work to a subagent that reads the rest from `specs/`.

- **Model by tier.** Each task in the plan carries a tier (`light`, `mid` or
  `strong`), and the Implementer runs on that model. A task moves up one
  tier after each failed analysis, until `strong`.
- **Independent review.** At `production` and above, the Spec Critic and the
  Verifier run as strong read-only subagents, and the review record says so.
  The script warns when it says otherwise.
- **Codex.** Without subagents, the same session plays each role in order, and
  the Critic and Verifier run in a fresh session.

### Where the state lives

```text
specs/
  constitution.md                  # vision, domain, assurance level + project rules (you approve it)
  lexicon.md                       # the project's domain terms, each with its source
  capabilities/<name>/spec.md      # LIVING spec: current approved behavior, known gaps, history
  changes/0002-guest-checkout/         # an in-flight change, mini or standard: proposal.md,
                                       #   spec.md, clarifications.md, design.md, tasks.md,
                                       #   verification.md, execution-log.md
  archive/0001-total-command/          # finished changes, in the layout they were archived in
  defects.md                       # failures found during runs, and your decisions
  .sdd/active                      # which change is active
  ui.json                          # projects with a UI: the UI record
  design-approvals.md              # projects with a UI: your design approvals
web/design/                        # projects with a UI: the design profile (theme.css)
AGENTS.md                          # short SDD section (read by Codex and others)
CLAUDE.md                          # gains "@AGENTS.md" (read by Claude Code)
```

Commit `specs/` with your code, in the same pull request. Then the spec change
is reviewed, merged and reverted together with the code it describes. Because
all state is in files, a change can start in Claude Code and finish in Codex.

### A requirement, as written in the spec

```markdown
### REQ-DUR-002 Total the durations in a file
When the user runs the total command on a readable file that holds one
duration per line, the durations tool shall print the sum in minutes.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | lines "1h30m", "45m", "2h" | `total f.txt` | stdout "255" · exit 0 |
| B1 | boundary | an empty file | `total f.txt` | stdout "0" · exit 0 |
| N1 | validation | lines "1h", "abc" | `total f.txt` | stderr "error: line 2: invalid duration 'abc'" · exit 1 · stdout empty |
| N3 | dependency | no file "missing.txt" | `total missing.txt` | stderr "error: cannot read missing.txt" · exit 2 · stdout empty |

- N/A state: the command keeps no state between runs and writes no files
```

Each requirement is one [EARS](#faq) sentence with **shall**. Each
scenario is a concrete Given/When/Then row that becomes exactly one test,
named after its ID (`test_REQ_DUR_002_N1_rejects_bad_line`). And each task
records its evidence:

```markdown
- [x] T9 REQ-DUR-002.N1 Bad line stops with exit 1
  - test: tests/test_total.py::test_REQ_DUR_002_N1_rejects_bad_line
  - red: AssertionError: 1 != 0
  - green: 1 passed in 0.02s
```

---

## Tests in three layers

Tasks assemble components, and components make up the solution. Each layer
has its own tests and runs them once, at its own checkpoint.

| Layer | What runs, and when |
| --- | --- |
| **Task** | Each task has predefined test scenarios, written before the code. It runs only its own tests. |
| **Component** | Each component has its own test scenarios (the design's `Test component:` line). They run once, when the component's tasks are done. |
| **Solution** | The full suite runs once, before the run closes. Then an independent Verifier tries to break it: it replays each task's failing test and breaks each rule on purpose to check that a test catches it. |

Before 0.19.0, a run re-ran the whole suite at every task. Now it doesn't, and
in our use build rounds are noticeably shorter and use fewer tokens. We haven't
measured the difference.

**Test-first, always.** Every task follows the same loop:
1. Write the test for one scenario, named with its ID.
2. Run it, and record the **red** output. It must fail on an assertion about
   the behavior, not on an import error.
3. Write the minimal code.
4. Run it, and record the **green** output.
5. Refactor.

If the behavior already existed, the agent records
`red: pre-existing — <reason>`. Such tasks are reported to you and reviewed
by the Verifier.

**A run stops only when:**
- a test that passed before now fails (a regression);
- a task's own test still fails after two planned fixes;
- the spec turns out to be wrong.

A failing test of a task not done yet is expected and only counted.
`sdd.py sort-failures` sorts failing test names into regression, expected and
outside the change; given the tests that passed before the run
(`--passed-before`), it counts each of them that now fails as a regression.

**Every other failure is logged as a defect** in `specs/defects.md`
(`sdd.py defect add`). You decide each one in your own words: fix now, later
or won't fix. An open critical or major defect that isn't decided later or
won't fix refuses the change's results approval and archive.

**Failure cases are planned, not hoped for.** Each requirement is walked
through the failure categories its assurance level requires:

| Category | Questions it forces |
| --- | --- |
| `validation` | Missing, empty, malformed, wrong type, too long? |
| `state` | Wrong state, duplicate/replay, out of order, expired? |
| `dependency` | What it calls fails or times out: what does the user see, and what gets rolled back? |
| `boundary` | Min/max, ±1, zero, one, many? |
| `access` | Unauthenticated, wrong role, someone else's resource? |
| `concurrency` · `combination` · `invariant` | Double submit · every combination of conditions · what must always hold |

Each required category gets a scenario, or `- N/A <category>: <real reason>`.
A blank is an error, and so is a lazy "not needed".

---

## The two dials

Two settings decide how much process a change gets. **Size** is chosen per
change and decides the paperwork. **Assurance** is set once per project and
decides the proof. Small work stays light, and important work gets the proof
it needs.

There's also a two-page illustrated guide: [docs/two-dials.html](docs/two-dials.html).

| | Dial 1 · Size | Dial 2 · Assurance |
| --- | --- | --- |
| **Question** | How big is this change? | How much trust does the product need? |
| **Controls** | Paperwork: which files exist, how many approvals, which roles run | Proof: which tests, how many failure cases, how independent the review is |
| **Set** | Per change. The skill suggests one, and you confirm or change it. | Once per project, at `sdd init`. A change may go **higher**; going lower needs your recorded waiver. |
| **Scale** | `inline` · **`mini`** (default) · `standard` · `full` | `prototype` · `internal` · `production` · `critical` |

### Typical examples

| Size ↓ · Assurance → | `prototype` | `internal` | `production` | `critical` |
| --- | --- | --- | --- | --- |
| **`inline`** · no spec files | Change a demo label | Fix a typo in a report | One-line config fix, test first | Fix a refund error message, test first |
| **`mini`** · short design, 1 approval | Clickable checkout demo | Team CSV invoice importer | "Resend confirmation" on the live shop | A small fee rule in billing |
| **`standard`** · full design, 3 approvals | Multi-screen pitch prototype | Internal approval workflow | Guest checkout on the live shop | A refund engine redesign |
| **`full`** *(v3)* · + contracts, 4 approvals | Not used | Not used | A public API change | New refund rules in the payment service |

### Picking the settings

Start at the top of each ladder, and stop at the first "yes". If you're
unsure between two, take the higher one.

| Size | | Assurance | |
| --- | --- | --- | --- |
| Migration, public API, security, irreversible? | `full` | Money, security, safety, regulated, irreversible? | `critical` |
| Several areas, or a new component or interface? | `standard` | External users, or business data that persists? | `production` |
| One area, up to ~5 requirements, nothing new? | `mini` | Used by you or your team, with real data? | `internal` |
| Typo, one-line fix, config tweak? | `inline` | Demo or experiment; may be thrown away? | `prototype` |

### Dial 1 · Size: the paperwork (per change)

| Size | Typical change | What you get | Approvals | Normal flow |
| --- | --- | --- | --- | --- |
| `inline` | Typo, copy change, one-line fix, config tweak, dependency bump | No spec files. The commit message cites the requirement or bug. | None: your request is the approval | Just ask |
| **`mini`** (default) | One area, up to ~5 requirements, no new component | The seven change files; `design.md` holds short design notes | 1: spec + plan together | `quick` → approve → `implement` → `verify` → `archive` |
| `standard` | Several areas, or a new component, interface or data model | The same seven files; `design.md` adds failure modes and contracts | 3: spec · plan · results | propose → specify → clarify → **✓ spec** → design + tasks → **✓ plan** → implement → verify → **✓ results** → archive |
| `full` *(v3)* | Data migration, public API, security model, irreversible operations | Change folder + interface contracts + decision records | 4: spec · design · tasks · results | Like standard, plus a separate design approval |

Until `full` arrives, those changes run as `standard`, and the change lists
the safeguards it lacks.

### Dial 2 · Assurance: the proof (per project)

| | `prototype` | `internal` | `production` | `critical` |
| --- | --- | --- | --- | --- |
| **Means** | Demo, experiment, learning; may be thrown away | Used by you or your team; real data, small blast radius | External users or business data that must persist | Money, security, safety, regulated, or irreversible |
| **Tests first** | Happy path | Every scenario | Every scenario | Every scenario |
| **Failure cases** | **None required.** A **Known gaps** list instead, one line per thing not handled | Bad input · wrong state or duplicates · failure of anything it calls | The above + boundaries · access rights (6 core categories) | The 6 core + concurrency · rule combinations · invariants |
| **A failure test checks** | — | The error shown, and that nothing else happened | The error, no side effects, state unchanged | Same as production |
| **Spec review** | Only open questions are flagged | Self-check; the script rejects blank coverage. `standard` changes get a Critic round. | Critic round at any size, by a strong subagent or in a fresh session (recorded, and the script warns otherwise) | Independent reviewer, every round *(v3)* |
| **Verification** | Tests pass | Tests pass, coverage reported | Independent verifier (strong subagent or fresh session, recorded), with red evidence replayed and planned mutations run by the script; blocking coverage of changed code and probing for unexpected inputs *(v2)* | Production checks + mutation testing + property-based tests *(v3)* |

### Resilience

For new systems and executables, and changes that materially affect failure
behavior, the proposal interview asks what people need when work is interrupted.
The constitution records the project's resilience model and guardrails. The
effective assurance level sets how deeply the change specifies and verifies
safe continuation, data loss, restart, and recovery. Applicable privacy
safeguards stay in effect during recovery.

A departure from a waivable guardrail needs a scoped product-owner approval.
The CLI checks the approved terms at spec or combined plan approval and when
an amendment changes the declared departure. A revision preserves the earlier
decision. A recovery deadline is part of the design, and the approval has no
expiry. The reviewer checks routine resilience coverage. See the
[resilience method](skill/sdd/method/resilience.md).

### When a prototype grows up

The **Known gaps** list is the to-do list for hardening. When a change is
archived, its known gaps are carried into the living spec of the capabilities
they concern: a trailing tag such as `(cli)`, else the requirement IDs a gap
names, else every capability the change touches. In v1,
`sdd harden <capability> --to production` will turn them into failure-case
scenarios and tests, delivered as one normal change. Prototypes cost nothing
extra up front, and nothing is forgotten when they become real.

---

## The script, sdd.py

Most skills are instructions only. SDD also has a Python script that the
agent runs at each step. The markdown files tell the agent what to do; the
script checks that it was done, the same way each time.

| Predictability | Consistency | Performance |
| --- | --- | --- |
| Steps run in a fixed order: no stage can be skipped or entered out of order. | One format for every change: IDs for every requirement and scenario, EARS statements, scenario tables. | `check`, `status` and coverage run in seconds, without the model. |
| An approval needs your recorded words; the agent can't approve. | Failure categories are enforced per assurance level, or need a real N/A reason. | `replay` reruns each task's red test against the base commit. |
| The approved spec is fingerprinted; any edit fails the check until amended. | Every scenario has a task, and a test that names its ID. | `mutate` breaks each rule in a scratch copy and expects a test to fail. |
| Results need a PASS verdict, or nothing is marked verified. | The script merges each change into the living spec. | `analyze`, `next`, `sort-failures` and `defect` do the mechanical parts of review, so the model spends no tokens on them. |

As of 1.8.4 the script is about 5,600 lines with 22 commands and 1,106 tests
of its own. In change 0005, `replay` confirmed all 71 tasks and `mutate` caught
all 59 planned mutations.

### What the script checks

No AI judgment is involved in any of these:
- requirement and scenario IDs are unique and well formed, and every
  requirement has a happy path (an `If…then` rule needs a failure scenario
  instead);
- the required failure categories are covered, or have a real N/A reason;
- every scenario has a task, and every task proves a scenario;
- every ticked task has red evidence that shows a failure, and green
  evidence;
- before verification passes, every scenario is named in a **test file**;
- `approve results` and `advance verified` need the Verifier's latest
  verdict to be PASS;
- the approved constitution is fingerprinted: later edits are reported, block
  the gates, and take effect (including a lowered assurance level, recorded as
  such) only when you re-approve them;
- a change can't leave `draft` without a recorded approval, a `standard`
  change passes its spec, plan and results gates in order, and a blocked
  change can only return to where it was;
- **the approved spec is locked**: editing its intent, scope, requirements,
  known gaps, topics or terms afterwards fails the check until you approve a logged amendment;
- a feature or hardening change records the proposal interview: each of
  the 9 core topics is answered, or marked N/A with a reason, before the
  spec gate, and `next` lists `sdd propose` with the missing topics;
- every domain term a change records has a meaning and a source, and the
  lexicon is valid; archive merges the change's terms into
  `specs/lexicon.md`;
- the constitution's vision is not empty, and its domain names at least one
  source (or either says "declined");
- a defect names the requirement it violates (or "spec gap") and carries a
  regression scenario, whose test must reproduce the bug;
- spec size stays under the cap (200 lines for `mini`);
- for a `standard` change from the plan stage on, every listed interface has
  a contract entry; and `approve plan` refuses while `analyze` reports an
  error: a design that names a requirement that doesn't exist, a malformed
  or uncovered failure mode, or (at `production` and above) a design with no
  failure modes;
- a `prototype` change keeps a Known gaps list;
- when a Critic round is required (`standard` at `internal`+, any size at
  `production`+), the latest round audits every requirement, every finding
  has an outcome, and every question has your answer.

The **Verifier** then does what a script can't. It re-runs everything, reads
each test against its scenario ("does it assert every part of the Then,
including that nothing else happened?"), and reports coverage if your project
has a coverage tool. Spec gaps it finds are put to you: amend now, or accept
as a known gap.

### Running it yourself

```bash
python3 ~/.claude/skills/sdd/scripts/sdd.py status
python3 ~/.claude/skills/sdd/scripts/sdd.py check            # validate the active change
python3 ~/.claude/skills/sdd/scripts/sdd.py check --stage verify
python3 ~/.claude/skills/sdd/scripts/sdd.py next-req DUR     # next free requirement ID
```

Other commands: `init`, `new`, `round`, `analyze [--json]`, `next`, `approve`,
`advance`, `archive`, `use`, `migrate`, `replay --base <rev>`, `mutate`,
`test <T<n>|component <PREFIX>|full>`, `sort-failures <file>`, `defect add|decide|close`,
`stakeholders interview|return <file>|close` and `ui setup|update`. Run `sdd.py --help` for
details. Exit code `1` means errors were found.

---

## How SDD compares

SDD takes each framework's strength and addresses its main weakness. The
figures are from published reviews cited in [the study](sdd-skill-study.md).

| Framework | Strength SDD borrows | Weakness | How SDD addresses it |
| --- | --- | --- | --- |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | A constitution of project rules, checked at the gates; `[NEEDS CLARIFICATION]` markers and a read-only analyze step | Long specs (2,100 lines for 600 lines of code in one review), one snapshot per feature | Size sets the paperwork, and the script warns when a spec passes its size cap. Archive merges each change into one living spec. |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | Living specs per capability; ADDED / MODIFIED / REMOVED deltas merged at archive | Duplicates and contradictions build up in the specs | A Spec Steward reviews each capability after archive. The script refuses a reused ID, or a MODIFIED one that doesn't exist. |
| [AWS Kiro](https://kiro.dev) | EARS requirements; bugfix specs that state current and expected behavior | Heavy for small changes; a finished task doesn't show the requirement works | `inline` and `mini` sizes for small work. Each scenario needs a test that names its ID, and the Verifier reruns it. |
| [BMAD](https://github.com/bmad-code-org/BMAD-METHOD) | Each task carries its own context; adversarial review | Persona hand-offs compound errors and use many tokens (3× slower in one test) | Seven roles with file boundaries; hand-offs go through files. Routine tasks run on cheaper models. |
| [GSD](https://github.com/open-gsd/gsd-core) | Verifier subagents in a fresh context; a resumable state file | Stops at implement and verify, as all the frameworks reviewed do | Releases and deploy are planned for v2. |
| [Agent OS](https://buildermethods.com/agent-os) | Relies on the host's plan mode and subagents | Earlier versions rebuilt orchestration the host already had | Fan-out uses the host's subagents; `sdd.py` only runs deterministic checks. |

Tessl was also reviewed: it generates code from specs, which we judged
premature.

## Working with existing code

You can adopt SDD in an existing repository at any time. `init` adds files and
never changes your code. Specs grow as you change things: each archived change
adds its requirements to `specs/capabilities/`.

When a change alters behavior that exists in code but isn't specified yet, the
agent writes the new behavior as a requirement and lists it in the digest as
**"Changes existing behavior: old → new"**, so that you approve it knowingly.

To specify existing code before you change it, run `sdd baseline`. The agent
drafts requirements from the code and its tests, capability by capability,
and changes no code. Behavior that looks wrong is recorded as it is, with a
finding in `findings.md` and a known gap. Existing tests that prove a
scenario without naming it can be linked in `test-links.md`. The baseline's
spec approval writes the living spec and archives it in one step, and you
choose `--tests hold` (new feature work waits until every recorded scenario
has a test, or until you lift the hold with `sdd.py hold lift`) or
`--tests proceed` (the missing tests stay recorded as known gaps). The first
baseline of a project is numbered 0000; a later one covers what changed
since the last archived change.

## Building a UI

Since 1.2.0 the skill ships a UI standard: a Next.js app with every shadcn
component pre-configured (Base UI, style `base-nova`, base color `mist`,
lucide icons), a layout layer with named steps for page width, spacing and
type, page templates, the rules for building screens, lint rules that enforce
them, and a catalog of every part. Agents build each screen from the catalog,
so you only say which components go where, and every screen in the project
looks like the rest.

Your project's own look lives in one design profile, `<folder>/design/`: the
theme (`theme.css`: colors, fonts, radius, borders, shadows and the values
behind the named steps) and your own components. The agent turns your colors,
fonts, logo and screenshots into the theme.

| Command | What it does |
| --- | --- |
| `sdd.py ui setup <folder>` | Writes the app, the design profile and `specs/ui.json`, and prints the install command (it never installs packages) |
| `sdd.py approve design --evidence "..."` | Records your approval of the design after you have seen the gallery page (`/gallery`), with a fingerprint of the design |
| `sdd.py ui update` | After a new SDD version: replaces the stock files you never changed, keeps the ones you changed and lists them for review |

**The design gate.** `sdd.py` fingerprints the theme, the stock files you
changed and your own components. Any change you haven't approved is drift:
`status` and `check` name each changed file, and every gate refuses until
you approve the design again or the files are reverted. A UI that was set up
but never approved counts as drift. An agent may propose a design change
but can't make one silently: it goes through a change and a new design
approval. Projects without a UI are not affected.

## Reference

### Phases

| Command | What happens |
| --- | --- |
| `sdd init [level]` | Set up `specs/`, choose the assurance level, approve the constitution |
| `sdd quick "<idea>"` | Whole `mini` change in one pass, ending at the approval gate |
| `sdd propose "<idea>"` | Start a change: the proposal interview, then intent and scope |
| `sdd specify` | Requirements, scenarios, coverage |
| `sdd clarify` | Spec Critic review round: audits every requirement, substantive questions for you |
| `sdd design` | `standard` only: approach, components, test strategy, failure modes, contracts; a strong reviewer looks for missed failure modes |
| `sdd tasks` | Test-first plan, then the plan gate |
| `sdd analyze` | Cross-artifact check: the design traces to the requirements, every failure mode has an outcome, every listed interface has a contract, plus clause and balance warnings. The plan gate runs it too. |
| `sdd next` | List the steps to the next gate, then run them one by one; it stops at the gate |
| `sdd approve` | Record your approval of the pending gate: constitution, intent, spec, plan, results, an amendment, or the UI design |
| `sdd approve resilience-exception --decision <file> --role product-owner --evidence "…"` | Record the operator's approval of a declared resilience exception or its revision |
| `sdd implement [T3\|T1-T45\|next\|all]` | Red → green → refactor, task by task; a range runs to its end on one authorization, with task, component and full-suite test levels |
| `sdd amend "<reason>"` | Change the approved spec mid-work: logged, shown to you, approved |
| `sdd bug "<symptom>"` | Defect change: reproduce, trace to the spec (violated requirement or spec gap), regression test first |
| `sdd verify` | Check the work against the spec |
| `sdd archive` | Merge into the living spec |
| `sdd status` | Where things stand, and the next step |

### Rules the agent follows

Defined in [`skill/sdd/SKILL.md`](skill/sdd/SKILL.md):
- Only you approve. Approvals are recorded with your words. In ultra,
  your intent approval is the evidence for the spec and plan approvals.
- No production code before the plan is approved.
- Test-first, always.
- Files are the memory.
- When the spec and reality disagree, the agent stops and asks.
- **When something breaks: stop, analyze, replan, execute.** No blind
  retries and no brute force through a defect. Every workaround is reported
  in the findings. After 5 analyses of the same problem, the agent asks you
  for help; in ultra the run pauses until you can attend.
- Every agent step is logged in the change's execution log.

## Current limitations

- One developer per codebase. Several developers working on branches is a
  proposed design, not scheduled yet (see [the roadmap](#roadmap)).
- No `full` size yet. Use `standard` for migrations, public APIs and security
  models; the extra safeguards (a design gate, contracts, decision records)
  come in v3.
- The `production` and `critical` levels: the script enforces their failure
  categories and records who reviewed, but blocking coverage, the adversarial
  probe and property-based tests aren't built yet. The independent reviewer is
  recorded and warned about, not enforced.
- No `harden` phase yet.
- A baseline's rule that the agent changes no code, and that doubtful
  behavior is recorded as a gap rather than as intended, is an instruction
  checked by review, not by the script. A link in `test-links.md` names a
  test; the script neither runs it nor checks that it proves the scenario.
  A hold is checked at the plan gate only.
- `analyze` checks a contract entry's presence, not its content, and its
  clause and balance warnings are heuristics. Design findings apply to
  `standard` changes only.
- Subagents are an instruction to the host, not an enforced boundary: the
  host doesn't stop a "read-only" subagent from writing, so check the diff.
  The runner and tier in review records are written by the agent and not
  verified. Without subagents (Codex), independent review means a fresh session.
- `replay` and `mutate` need git and a `Test one:` line in the design, have no
  time limit, and plan a mutation as a single-line find and replace.
- `sort-failures` reads the test names it is given: it doesn't run tests,
  and it doesn't check that the `--passed-before` list really passed. A
  defect blocks only the change named in its row.
- No repository-wide CI check or pre-commit hook yet.
- Codex support is designed in from the start (portable `SKILL.md`, all state
  in files, `agents/openai.yaml`), but has had less hands-on testing than
  Claude Code so far.

## Roadmap

Versions follow `MAJOR.MINOR.BUILD` (see [Development](#development)); MAJOR
became 1 when v1 was complete, in 1.0.0.

| Version | Adds |
| --- | --- |
| **v1** | `standard` size (separate proposal / design / tasks / verification files, three gates); `clarify` with a Spec Critic coverage audit; subagent fan-out (a prime model orchestrates; the Critic and Verifier run as read-only subagents on strong models, routine tasks on cheaper ones; a fresh session is the fallback in Codex); `analyze`; `bug` and `amend` phases; a scripted test runner (1.0.0 added a run plan, a baseline and run reuse; 1.1.0 removed them, leaving a runner that reports failures). **Complete in 1.1.0.** |
| **v2** | Impact-targeted testing (change 0010); a change retires the known gaps it resolves (change 0009); `harden <capability> --to <level>`; **releases** (build once, approval bound to the package digest) and **deploy** (approval bound to target and digest, receipts, rollback), with delivery profiles and install options offered as a choice; `production` assurance: blocking diff coverage, adversarial probing; opt-in git pre-commit gate and CI recipe |
| **v3** | `full` size and `critical` assurance (contracts, decision records, mutation and property-based testing); Claude Code plugin + marketplace; an eval suite run in both tools |
| **UI** | The UI standard: done (change 0012, in 1.2.0). Planned: screen specs checked against the catalog (0013), frameworks other than Next.js (0014), domain template packs such as commerce pages (0015), visual tests of screens (0016), importing a design from a design tool (0017), finding and upgrading the UI of an existing project (0018), `ui update` comparing the shipped files so a new BUILD needs no design re-approval (0037) |
| **Later** | Not scheduled: a UX design capability (user journeys, flows, wireframes) |

v1 was built in increments, each one an SDD change from increment 4 on:

| # | Increment | State |
| --- | --- | --- |
| 1 | `amend` and `bug`; the approved spec is locked | done (0.2) |
| 2 | `standard` size with spec, plan and results gates | done (0.3) |
| 3 | `clarify` and the Spec Critic | done (0.4) |
| — | Change 0001 (a defect): approval integrity; the results gate checks the PASS verdict, and constitution edits are detected | done (0.8–0.13) |
| 4 | Change 0002, subagent fan-out: prime orchestrator, role tiers, read-only Critic and Verifier subagents, scripted verification evidence | done (0.14–0.16) |
| 5 | Change 0003: `design` depth with the Architect, `analyze`, `next` | done (0.17) |
| — | Change 0004: each known gap goes to the capability it concerns | done (0.18) |
| — | Change 0005: scoped test runs and a defect log | done (0.19) |
| — | Changes 0006 and 0007: open defects block the verify gates; tests that passed before the run count as regressions | done (0.20) |
| — | Change 0008: a scripted test runner and run plan | done (1.0) |
| — | Change 0011: the runner cut back to what was asked: `sdd.py test` runs a task, a component or the full suite and reports the failed tests with their reasons; the run plan, baseline, run reuse and red/green writer are removed | done (1.1) |
| — | Change 0010: an impact assessment chooses the tests a change runs | moved to v2 |
| — | Change 0009: a change retires the known gaps it resolves | moved to v2 |
| 6 | Releases and deploy, with delivery profiles and install options | moved to v2 |
| 7 | `production` assurance: blocking diff coverage, adversarial probe | moved to v2 |
| 8 | `harden <capability> --to <level>` | moved to v2 |

After v1, every change is numbered in `specs/changes/` (in progress or
planned) or `specs/archive/` (done):

| Change | What it does | State |
| --- | --- | --- |
| 0012 | The UI standard | done (1.2.0) |
| 0032 | The proposal interview, the vision and domain in the constitution, the lexicon; carries 0019 (versioning and a GitHub tag per MINOR) | done (1.3.0) |
| 0039 | Questions to the operator: no limit of 5, only substantive ones | done (1.4.0) |
| 0040 | Ultra mode: every step after the intent approval runs without the operator, up to a findings report; an execution log in every change | done (1.5.0) |
| 0041 | The UI standard is the default for every screen; only the operator opts out, in the constitution's UI section | done (1.6.0) |
| 0033 | Stakeholders contribute to a change's intent through one interview file: their returns are reconciled with the product owner, who decides each conflict and approves the final intent | done (1.7.0) |
| 0043 | Every change has the same seven files, whatever its size; `migrate` moves the drafts in the earlier layouts | done (1.7.1) |
| 0044 | The stakeholder interview file carries the app's Vision and current behavior, opens with behavior questions, follows up at the depth the stakeholder chooses and records what is left open | done (1.8.0) |
| 0025 | `baseline`: record what existing code does as a spec; the spec approval archives it with the operator's test decision, and a hold keeps new feature work waiting for the missing tests | done (1.8.3) |
| 0048 | Resilience by assurance level, from proposal and stakeholder interviews through verification, with constitutional guardrails and scoped owner-approved exceptions | done (1.8.4) |
| 0009, 0010 | Retiring resolved known gaps; impact-targeted testing | draft, v2 |
| 0013–0018, 0037 | UI: screen specs, other frameworks, template packs, visual tests, design import, existing projects, `ui update` by files | draft |
| 0020, 0021 | Releases built once; deploy with its own approval, receipt and rollback | draft, v2 |
| 0022, 0023 | `production` assurance (blocking diff coverage, adversarial probe); `harden` | draft, v2 |
| 0024 | Pre-commit check and CI recipe | draft, v2 |
| 0026, 0027 | The `full` size; `critical` assurance | draft, v3 |
| 0028, 0029 | A Claude Code plugin; an eval suite run in both tools | draft, v3 |
| 0030 | Several developers on branches | draft |
| 0031 | UX design: user journeys, flows, wireframes | draft, later |
| 0034, 0035 | Learning from findings; task references in plain words, core behavior before edge cases | draft |
| 0036, 0038 | Domain-driven design; retiring lexicon terms no longer in use | draft |

### Team-based development

SDD works for one developer per codebase today. Larger, team-based work needs
four things. Only the last one is built (1.8.3).

| Area | State | What it adds |
| --- | --- | --- |
| Several developers on branches | Proposed design, not scheduled | Change numbers that can't clash between branches; each branch writes only its own change folder; one step on main merges each change into the living spec. Open: how to repair a clash in requirement IDs, and whether that step runs in CI. |
| Environments and releases | Planned, v2 | Build a package once and record its fingerprint; the same package moves from one environment to the next; each deployment needs its own approval for that package and configuration; a receipt for every deployment, and a planned rollback. |
| Checks in git and CI | Planned, v2 | An optional pre-commit check, and a CI recipe that runs the SDD checks on every pull request. |
| Existing codebases | Built (1.8.3) | `baseline`: draft specs from existing code, so a team can start SDD on a system that has none. |

What each version changed is in [RELEASE_NOTES.md](RELEASE_NOTES.md). The
full design rationale is in [sdd-skill-study.md](sdd-skill-study.md).

## FAQ

**Isn't this waterfall?** No. A `mini` change is short notes and one approval,
usually a few minutes of reading. When implementation discovers the spec is
wrong, the agent stops and you amend it. The ceremony scales with the dials.

**What is EARS?** The *Easy Approach to Requirements Syntax* (Mavin et al.,
IEEE RE 2009): five sentence templates that make requirements unambiguous.
- ubiquitous: `The <system> shall …`
- event: `When <trigger>, the <system> shall …`
- state: `While <state>, …`
- unwanted behavior: `If <condition>, then …`
- optional feature: `Where <feature>, …`

Given/When/Then scenarios under each requirement turn the rule into concrete
tests.

**Which languages does it work with?** Any. The agent finds your test command.
The script only needs the scenario ID in a test's name or description
(`test_REQ_DUR_001_N1_…`, `it("REQ-DUR-001.N1 …")`, `TestREQ_DUR_001_N1`),
in a file that follows common test-file conventions (`tests/`, `test_*`,
`*_test.*`, `*.test.*`, `*.spec.*`, `*Test.*`).

**Can I switch between Claude Code and Codex in the middle of a change?**
Yes. Everything lives in `specs/`. Any session in either tool continues from
the files.

**Where are my approvals stored?** In the `## Approvals` table of each change
spec, and in the constitution. Each row records the gate, the date and your
words.

**Can the agent approve on my behalf?** The instructions forbid it. The script
also refuses to move a change past `draft` without a recorded plan approval.
Because approvals are plain files, review them in the pull request like the
rest of the spec.

## Development

```bash
python3 -m unittest tests.test_sdd     # the script's test suite
```

| Path | What |
| --- | --- |
| `skill/sdd/SKILL.md` | Entry point: routes `sdd <phase>` to the method files |
| `skill/sdd/method/` | `overview.md`, `format.md` (spec grammar), `interview.md` (the proposal interview), `ui.md`, `phases/*.md`, `roles/*.md` |
| `specs/lexicon.md` | This repository's lexicon: the method's terms, each with its source |
| `skill/sdd/templates/` | Constitution, change spec, capability spec, AGENTS.md section |
| `skill/sdd/scripts/sdd.py` | The deterministic helper (Python standard library only) |
| `skill/sdd/agents/openai.yaml` | Codex UI metadata |
| `skill/sdd/ui/` | The shipped UI standard: `app/` (the Next.js app), `profile/theme.css` (the starter theme), `manifest.json` (each shipped file's fingerprint) |
| `tools/ui_release.py` | Release step for the UI standard; not shipped |
| `tests/test_sdd.py` | Tests for `sdd.py`, including failure cases |
| `docs/two-dials.html` | The two-dials guide. Keep it and the README section in sync. |
| `sdd-skill-study.md` | Design study: rationale, landscape review, decisions |

**Versioning:** `MAJOR.MINOR.BUILD`, recorded in `skill/sdd/SKILL.md`
(constitution rule 9).
- Local candidate builds keep MAJOR and MINOR fixed and raise BUILD.
- Every build raises BUILD, pushed or not. Every push raises it at least
  once, so no two pushes carry the same version.
- Each MINOR is tagged on GitHub as `v<MAJOR>.<MINOR>.0`, after it is
  merged into `main`.
- MAJOR became 1 when v1 was complete.

**Release checklist:**
1. When choosing a new release version for a small functional change,
   raise MINOR and reset BUILD to 0 in `skill/sdd/SKILL.md`. Before a push,
   check that the version was never pushed before (`git fetch`, then
   compare with `main` and the tags); if it was, raise BUILD again.
2. Add a `RELEASE_NOTES.md` entry for the version.
3. If the UI standard's files changed, refresh it:
   `python3 tools/ui_release.py <shadcn checkout> <scratch app>` copies the
   regenerated shadcn components, records the upstream commit, rewrites
   `skill/sdd/ui/manifest.json` with the new version, and runs install,
   lint, the formatter check, the type check and the build in the scratch
   app. When the components are not refreshed,
   `python3 tools/ui_release.py --manifest-only` rewrites only the manifest
   (version and hashes).
4. Commit, then `python3 tools/ui_release.py --check-clone` checks the
   manifest on a fresh clone (when step 3 ran).
5. Push and open the pull request from `v1` into `main`. After a MINOR is
   merged, tag the merge commit and push the tag:
   `git tag v<MAJOR>.<MINOR>.0 && git push origin v<MAJOR>.<MINOR>.0`.

The skill is developed with its own discipline. Since 0.5.0 this repository
runs SDD on itself at `production` assurance (see `specs/`), using a pinned
copy of the tool that is separate from the code being changed. Script changes
start with a failing test, every new rule is broken on purpose once to prove
a test catches it, and review and verification run in fresh sessions or on
strong subagents.
Dogfood runs by a fresh agent that reads only `SKILL.md` follow the larger
increments. Issues and pull requests are welcome; please include a
failing test for script changes.

## License

[MIT](LICENSE) © 2026 Fabien Papleux
