# Ultra: running a change without the operator after the intent approval

In an ultra run, the operator takes part in two places: the proposal
interview, which ends with their approval of the documented intent, and the
findings discussion after verification. Every step in between (specify,
clarify, design, tasks, analyze, implement, verify) runs without them, in
the order `next` gives (`method/phases/next.md`). Each step follows its phase
and role files as usual; this file says only what changes in ultra.

## Starting

- **Only the operator starts ultra.** They ask for it in any words:
  `/sdd ultra`, `/sdd <phase or idea> ultra mode`, "run this in ultra". The
  word ultra marks the run and is not a phase: parse the rest of the
  invocation as usual (SKILL.md, section 1).
- **Never suggest ultra.** Don't offer it, recommend it or list it as an
  option, at any step.
- **Any change can run in ultra:** every size and type, at every assurance
  level, `critical` included.
- **Log the request first.** The first execution-log entry of the run has the
  Action `ultra requested` and the operator's words as its Result
  (`method/format.md`, "execution-log.md").

## The interview and the intent approval

The proposal interview runs with the operator as in any change
(`method/interview.md`, `method/phases/propose.md` or `quick.md`; a defect
uses its intake, `method/phases/bug.md`). A stakeholder round
(`method/stakeholders.md`) is part of the interview: it runs with the
operator, who sends the file, gives the returns and decides each conflict,
and it comes before the intent approval. The run starts only after it. The
interview ends with the intent approval:

1. Show the operator the documented intent: Intent, Scope, Topics and Terms,
   and the Stakeholder input table after a round (for a defect, the Defect
   section), as written in the main file.
2. Ask "Approve this intent?" and stop until they answer.
3. Record their answer with
   `SDD approve intent --evidence "<the operator's words, where and when>"`.
   The intent is then locked: an edit to those sections needs an amendment
   the operator approves (`method/phases/amend.md`).

The intent approval is the operator's own and is never marked ultra. From
the moment it is recorded until verification is complete, run every phase
without the operator.

A change already past `clarifying` with no "intent" row can't get one
(`SDD approve intent` refuses). An ultra request on such a change leaves its
remaining spec or plan gate with the operator; the rest of the run is ultra.

## The prime session orchestrates

In ultra the prime session only orchestrates. Every role runs as a
background subagent (SKILL.md, section 4). The prime session operates
`SDD`, starts each subagent, reads its report, records the gates and its own
execution-log entries, and stays free to talk with the operator while the
work runs. One writer at a time still applies: one subagent works on the
change at a time.

Where the host has no subagents (Codex), run each role in turn in the
session, as `next` does, and keep the fresh-session rule wherever the method
asks for it: the Critic and the Verifier where the assurance level needs it,
the design's failure-mode review (`method/phases/design.md`, step 4) and each
of the 5 analyses.

## Resuming

A session that takes up a change reads its `execution-log.md`. An
`ultra requested` entry with no later end of the run (the operator's results
approval, or an entry saying the operator ended the run) means the change
continues in ultra, under the intent approval already recorded.

## Gates

The intent approval is the tacit approval of every later step until
verification is complete.

- **Spec and plan.** Record them with
  `SDD approve spec --ultra --evidence "<the intent row's evidence, quoted, where and when>"`
  (`approve plan --ultra` likewise). The row is written as `spec (ultra)` or
  `plan (ultra)`. The ultra request itself is not their evidence, and
  `SDD approve` refuses `--ultra` while the change has no "intent" row.
- **A request made mid-change** applies to the gates still ahead, once the
  intent is approved. A gate already recorded without `--ultra` stays as it
  is.
- **Results** stay with the operator, after the findings discussion. A `mini`
  change run in ultra also needs them: `SDD advance verified` refuses it, and
  `SDD approve results` records the operator's approval. A `mini` change with
  no "plan (ultra)" row has no results gate: the operator's yes is recorded
  with `SDD advance verified`.
- **Intent, results, amend, constitution and design** approvals are the
  operator's own; `SDD approve` refuses `--ultra` on them.
- **A baseline's spec approval** is the operator's own too: it carries the
  test decision (`--tests hold|proceed`), and `SDD approve` refuses `--ultra`
  on it (`method/phases/baseline.md`, step 8).

## Questions and decisions

- **Critic questions.** Answer each with the option the Critic recommends,
  in the form `- Answer: <option> — assumption (ultra: the recommended option)`
  (`method/phases/clarify.md`). The exception is a baseline's question
  on behavior that looks like a bug, a leftover or an unapproved change:
  never answer it; it waits for the operator
  (`method/phases/baseline.md`, step 3).
- **Every decision is logged.** Each answer, and every other decision taken
  during the run (an assumption in specify, a design choice, a task tier
  raised), is an execution-log entry with the Action `decision: <what>` and
  the choice and why as its Result. Each one is listed in the findings.
- **The approved intent and scope don't change.** When the run finds that
  the intent or scope should change, raise it as a finding; don't amend it.

## When something breaks

Follow SKILL.md section 3, "When something breaks": stop, analyze, replan,
execute, with the tier escalation of section 4. Log each analysis and each
workaround; every workaround is a finding.

## Pauses

The run stops, asks the operator, and continues in ultra after their
answer, in these cases only:

- **An amendment or a constitution change.** After the intent approval it
  should not happen. If one is needed, stop until the operator decides
  (`method/phases/amend.md`).
- **A UI design approval** (`SDD approve design`, `method/ui.md`),
  including the first one after the run sets up the UI standard for a
  change that adds a screen. An opt-out of the standard (`declined` under
  the constitution's `## UI`) is a constitution change and pauses as above;
  the run never records one on its own.
- **A constitution exception**: work outside the Design notes that the
  constitution doesn't allow, such as a dependency rule 2 forbids
  (`method/phases/implement.md`, step 6). Work it allows is a decision,
  logged and listed in the findings.
- **A problem still unsolved after 5 analyses**, each one run in a fresh
  subagent (or a fresh session), as SKILL.md section 3 says. Wait until the
  operator can attend.
- **Verify still finding gaps after 5 rounds.** Gaps of untested or failing
  behavior go back to `implement` without the operator
  (`method/phases/verify.md`, step 7); the fifth round that still ends in a
  gap counts as 5 analyses of the same problem, and the run pauses.
- **A gate left with the operator.** A change already past `clarifying`
  with no "intent" row keeps its spec and plan approvals with the operator
  (see "The interview and the intent approval" above): the run pauses at each one.
- **A fresh session on a host without subagents** (Codex). Every step the
  method runs in a fresh session needs one, which the operator opens: the
  Critic and the Verifier (where the assurance level needs it), the design's
  failure-mode review and each of the 5 analyses; the run pauses until the operator has opened it and the
  work there is done.

- **A plan gate refused by a hold** (`plan approval refused: new work is on
  hold until the tests catch up with baseline …`). Show the operator the
  hold line and the options (`method/phases/baseline.md`, step 9); only the
  operator lifts a hold.

Log each pause, and the operator's answer, as entries. Never run
`SDD defect decide` in ultra: open defects stay undecided and go into the
findings. Never run `SDD hold lift` in ultra.

## Progress

The operator can ask at any time how the run stands, or which decisions
were taken. Answer from the execution log, without stopping the run: the
steps done, the current step, and the decisions with their reasons.

## The end of verification

Verification is complete once no gap is left that a task can fix: a gap of
untested or failing behavior goes back to `implement` without the operator,
and a spec gap waits as a finding (`method/phases/verify.md`, step 7). Then,
whatever the verdict:

1. **Findings report.** List, each with its ID, one line and the proposed
   disposition:
   - every assumption and decision, Critic answers included;
   - every workaround;
   - every Verifier finding and gap;
   - every open defect;
   - every intent or scope change raised;
   - every pause, with the operator's answer.
2. **Process summary.** Summarize the run from the execution log: the steps,
   the gates recorded, the tests run and the time taken.
3. **Discussion.** Go through each Verifier finding with the operator and
   record the disposition they choose. A defect decision is recorded with
   `SDD defect decide` in their words; a spec change goes through `amend`.
   When a disposition amends the spec or adds tasks, or the verdict is
   GAPS, run `implement` and `verify` again until the Verifier writes PASS;
   `approve results` refuses any other verdict.
4. **Results approval.** The operator's results approval
   (`SDD approve results --evidence "<their words>"`, a `mini` change run in
   ultra included) makes the change ready to archive and deploy. A `mini` change with no "plan (ultra)" row (asked into ultra after its plan gate) has no results gate: after the discussion, the operator's yes is recorded with `SDD advance verified`, and that ends the run.

Ultra ends there. Nothing is archived, merged, pushed or tagged before that
approval.
