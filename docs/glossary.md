# Glossary

Plain meanings for the terms this repository uses. The method and role terms
are alphabetical; the changes are in number order.

## The method

- **Amendment (A1, A2, ...)**: a recorded change to a spec after its spec gate
  was approved. Listed in the change's proposal, and it needs its own approval.
- **Assurance level**: how much testing a project or change needs
  (`prototype`, `internal`, `production`). Set in `specs/constitution.md`.
- **Capability**: one area of behavior of the product, small enough to test as
  one unit, with a short prefix (see Capabilities below).
- **Change**: a numbered folder in `specs/changes/` that proposes, plans and
  verifies one piece of work (for example `0008-run-plan`).
- **Checkpoint**: a point where tests are run: after a task, after a
  component's tasks, or the full suite at the end.
- **Constitution**: `specs/constitution.md`, the project's fixed rules.
- **Gate**: an approval the operator gives: spec, plan, results.
- **Known gap**: behavior that is deliberately not handled yet, written down.
- **Living spec**: `specs/capabilities/`, the current approved behavior.
- **Mutation**: breaking a rule on purpose to check that the tests notice.
- **Operator**: the person who approves gates and decides open questions.
- **Red / green**: the failing run of a test before the code is written, and
  the passing run after.
- **Regression**: a test that passed before the change and now fails.
- **Replay**: running each finished task's test at the revision before the
  change and now. A task marked `pre-existing` must pass at that revision; one
  marked `(after T<n>)` is checked now only; any other must fail there.
- **Requirement (REQ-XXX-nnn)**: one statement of required behavior, tagged
  with its capability's prefix and a number.
- **Scenario (S, N, B)**: a worked example under a requirement: S happy path,
  N negative case, B boundary case, each with a number.
- **Spec delta**: the part of a change that lists the requirements it adds,
  modifies or removes.
- **Tier**: the model strength a task or review needs (light, mid, strong).
- **Verification**: the independent check of a finished change, written in
  `verification.md`.

## Roles

- **Architect**: writes the design.
- **Critic (Spec Critic)**: reviews the spec and records findings in rounds.
- **Implementer**: writes the code and tests for a task.
- **Planner**: splits the design into tasks.
- **Spec Author**: writes intent, scope and requirements.
- **Spec Steward**: keeps the living spec current.
- **Verifier**: checks the finished change independently.

## Capabilities of `sdd.py`

Each prefix appears in requirement IDs and test names.

- **ANL (analysis)**: the `analyze` command, which checks the spec, design and
  tasks against each other before the plan gate.
- **APR (approvals)**: how the gates are recorded and protected from tampering.
- **ARC (archive)**: `archive`, which folds a finished change into the living
  spec and carries its known gaps to the right capability.
- **DEF (defects)**: the defect log, and how an open blocking defect stops the
  verify gates.
- **EVD (evidence)**: the test runner and the checks of a change's tests: the
  `test` command, replay, mutation runs and sorting failures.
- **ORC (orchestration)**: running a change through its steps: model tiers,
  `next` and `status`.

## Commands

- **`sdd.py test`**: runs the tests of one task (`T7`), one component
  (`component EVD`) or everything (`full`), and reports which tests failed and
  why. The full output goes to `specs/.sdd/runs/last-run.log`.
- **`sdd.py sort-failures`**: sorts failing tests into regression, expected or
  outside the change.

## Changes so far

- **0001**: results gate checks the verdict; constitution edits are detected.
- **0002**: subagents do reviews and verification, with model tiers per role.
- **0003**: deeper designs, plus `analyze` and `next`.
- **0004**: `archive` sends each known gap only to the capability it concerns.
- **0005**: test runs limited to a scope, and the defect log.
- **0006**: an open blocking defect stops the verify gates.
- **0007**: tests that passed before the run count as regressions.
- **0008**: the scripted test runner and run plan (1.0.0). Cut back by 0011.
- **0011**: the test runner cut back to what was asked: `sdd.py test` runs a task, a component or the full suite and reports the failed tests; the run plan, baseline, run reuse and red/green writer are removed (1.1.0).
- **0009**: a change retires the known gaps it resolves (draft).
- **0010**: an impact assessment chooses which tests a change runs (draft).
