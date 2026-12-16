# Phase: `baseline <slug>`

Record what existing code does as a spec, without changing the code. Roles:
**Spec Author** (`method/roles/spec-author.md`) drafts, **Spec Critic**
(`method/roles/spec-critic.md`) reviews; both follow this file in a
baseline. The operator approves the spec and decides what happens with the
missing tests.

A baseline is a `standard` feature change with a `baseline_from` line in its
front matter. Its spec approval is its last gate: it writes the living spec
and archives the baseline in one step. It has no design, tasks or
verification.

- **Initial baseline:** the project has no archived change. The baseline is
  numbered 0000 and covers the whole code.
- **Catch-up baseline:** the project has archived changes. The baseline takes
  the next number and covers what changed since the last archived change.

## 1. Before

1. The installed `sdd.py` must be 1.8.3 or later. An older one treats a
   baseline as a plain feature change and ignores `specs/holds.md` and
   `test-links.md`. Check `metadata.version` in the installed `SKILL.md`.
2. Run `SDD baseline <slug> --title "<title>"`, with one
   `--capability <name>=<PREFIX>` per capability you already know (more can
   be added to the proposal's capabilities line later).
3. Read what it prints:
   - the `created` line: initial or catch-up baseline;
   - for a catch-up: `catch-up baseline: covers what changed since <id>
     (commit <hash>)` and the list of changed files, or `no git history for
     <id>`, in which case you compare the whole code with the living spec
     (step 4);
   - each `note:` line names an open change that adds requirements. Ask the
     operator whether the baseline records those requirements; if so, the
     operator abandons that change (`SDD advance abandoned --change <id>`).
     Otherwise the baseline's spec approval refuses with "also added by
     in-flight change".

## 1a. The proposal

Write the proposal like any change: Intent, Scope and the nine core topics
of the proposal interview (`method/interview.md`). Then follow `SDD next`
through propose, specify and clarify to the spec gate; the baseline's
approval is that gate (step 8).

## 2. Touch nothing

- Do not edit, create, rename or delete code, tests, data or configuration.
  Only the baseline's own folder in `specs/changes/` is written.
- You may read the code and run the existing tests when the run changes no
  tracked file. Never run a test that can write to a database or an outside
  service, and never one that logs a defect (`SDD defect add`).
- Never write a file, a test or a comment whose only purpose is to name
  scenarios so that a hold closes (step 9).

## 3. Record what the code does

- A requirement states what the code does now. Take its scenarios from the
  code and its tests.
- Behavior that looks like a bug, a leftover or a change nobody approved is
  written as observed and flagged twice: a finding `F<n>` in `findings.md`
  and a known gap `- F<n> <what> (REQ-…)` that names it. Never write doubtful
  behavior as intended, and never leave a finding without its gap.
- Ask the operator about doubtful behavior when it matters. Never answer
  those questions yourself, in ultra either (`method/ultra.md`).
- The Known gaps section needs at least one bullet: the gaps, or `- None`.

## 4. Catch-up: what changed

- Cover only the listed files and the behavior they reach. New behavior is
  an untagged requirement, changed behavior `[MODIFIED]` with the whole
  requirement restated, removed behavior `[REMOVED]`.
- With no git history (no repository, a shallow clone, the archived folder
  never committed, no git program, or file names git could not print as
  text), compare the whole code with the living spec instead.
- The list is printed once, when the baseline is created. Before you ask for
  the approval, run the diff again from `baseline_commit`
  (`git diff --name-only <commit>` and `git ls-files --others
  --exclude-standard`) so that files edited during a long draft are covered.
- List in `findings.md` the open changes that touch the same capabilities,
  for the operator: an open change that modifies a requirement the baseline
  restates will conflict with it later.

## 5. Capability by capability

1. Name the capabilities first and confirm them with the operator.
2. Draft and review one capability at a time. Spec Author subagents may
   draft one capability each; one writer puts them into `spec.md`.
3. The Critic round audits every capability. Critic subagents may review one
   capability each; their verdicts go into one round (`SDD round`).
4. Before the gate, give the operator a short digest per capability: its
   requirements, its findings and its test count.

A baseline has no size cap: `SDD status` shows its line count with
`(baseline: no size cap)`.

## 6. The findings report

`findings.md` is for the developers. `SDD check` refuses the baseline while
it holds only its heading and comments. Write:

- the findings `F<n>`, each with where it shows in the code and the known
  gap that names it;
- the tests that exist: how many, where, and how they are run;
- how many recorded scenarios have a test that names them, and how many an
  existing test proves without naming them;
- the rough effort of linking those (step 7) and of writing the missing
  tests;
- the test coverage gap, with the same figures as `SDD status`'s line
  `tests: <n> of <m> scenarios have a test (<k> by link)`;
- the open changes that touch the same capabilities (step 4).

## 7. Linking existing tests

Before the gate, give the operator the figures of step 6 and ask whether to
link existing tests to the scenarios they prove. When the operator says yes:

- write `test-links.md` in the baseline's folder (`method/format.md`), one
  row per scenario and existing test, `| REQ-<PREFIX>-<NNN>.<ID> |
  <path>::<name> |`. A pytest ID such as `tests/test_x.py::Class::method`
  is fine;
- never rename, move or change a test to make a link;
- the file must be a real test of the project, the kind the verify stage
  reads; a link to anything else is refused by `SDD check`;
- report in `findings.md` a linked test that fails or was not run;
- run `SDD check` and fix each `test-links.md` error.

Tell the operator that a link names a test, not its content: `sdd.py` does
not run the test or check that it proves the scenario. A link counts only
for this baseline and its hold. A later change that modifies a linked
requirement needs tests named after its own scenarios.

## 8. The gate

1. Run `SDD status`. Tell the operator the `tests:` line and the coverage
   gap, and explain the two choices:
   - **hold:** new feature work waits. The plan gate of every feature change
     refuses until each scenario of the baseline has a test or a link, or
     until the operator lifts the hold;
   - **proceed:** new work goes on; the missing tests stay recorded as a
     known gap in each capability.
2. Ask the operator for the approval and the decision. Record them with
   `SDD approve spec --evidence "<their words>" --tests hold|proceed`.
   The decision is the operator's: never choose it, and never mark this
   approval `--ultra` (`SDD approve` refuses it).
3. Approve the baseline while it is the active change. Do not use `--change`
   for a baseline while another change is active.
4. The approval writes the living spec, the lexicon, for `hold` an open row
   in `specs/holds.md`, then archives the baseline with `findings.md` and
   `test-links.md`. It prints the archive lines, the `tests:` line and
   `<id>: spec approved → archived (baseline; tests: <decision>)`.
5. `next` and `status` show the plain spec gate for a baseline. The
   approval's own error names `--tests` when it is missing.
6. **A write that fails part way.** `sdd.py` checks every file and folder
   before the first write, but a write can still fail (as root, for
   example). Then restore the files it modified and remove the files it
   created (new capability specs, a new lexicon or `specs/holds.md`), for
   example with `git restore` and `git clean` on exactly those paths, and
   approve again. A failure after `proposal.md` was written leaves the
   archived baseline in `specs/changes/`: move it to `specs/archive/` by hand.

Coverage gap lines (`- <n> of <m> scenarios have no test naming them; …`)
stay in the living spec after the tests catch up; retiring them is a later
change.

## 9. The hold

- `specs/holds.md` is written only by `sdd.py`. Never edit it.
- While a hold is open, `SDD status` shows
  `hold: new work waits for the tests to catch up with baseline <id> (…)`,
  and the plan gate of a feature change refuses. Defect and hardening
  changes are not held.
- A plan gate refused by a hold: show the operator the hold line and the
  options: write the missing tests, named after the scenarios, in a change
  that is not held (a defect or hardening change), or lift the hold. Links
  can no longer be added: `test-links.md` is archived with the baseline.
- The hold closes by itself when every scenario the baseline added or
  modified, as the living spec holds it now, has a test or a valid archived
  link. `SDD status` then shows `hold: closed for baseline <id>: …`. The
  closure is computed at each read: when a test goes, the hold opens again.
- Run `SDD hold lift <id> --evidence "<the operator's words>"` only on the
  operator's words. Never in ultra.
