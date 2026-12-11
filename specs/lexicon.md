# Lexicon

## Terms
| Term | Meaning | Source |
| --- | --- | --- |
| Amendment (A1, A2, ...) | a recorded change to a spec after its spec gate was approved; listed in the change's proposal, and it needs its own approval | method/phases/amend.md |
| Assurance level | how much testing a project or change needs (`prototype`, `internal`, `production`, `critical`); set in `specs/constitution.md` | method/overview.md |
| Capability | one area of behavior of the product, small enough to test as one unit, with a short prefix such as ANL | method/phases/propose.md |
| Change | a numbered folder in `specs/changes/` that proposes, plans and verifies one piece of work (for example `0008-run-plan`) | method/overview.md |
| Checkpoint | a point where tests are run: after a task, after a component's tasks, or the full suite at the end | method/phases/implement.md |
| Constitution | `specs/constitution.md`, the project's fixed rules | method/phases/init.md |
| Gate | an approval the operator gives: spec, plan, results | method/overview.md |
| Known gap | behavior that is deliberately not handled yet, written down | method/format.md |
| Living spec | `specs/capabilities/`, the current approved behavior | method/overview.md |
| Mutation | breaking a rule on purpose to check that the tests notice | method/format.md |
| Operator | the person who approves gates and decides open questions | SKILL.md |
| Red / green | the failing run of a test before the code is written, and the passing run after | method/phases/implement.md |
| Regression | a test that passed before the change and now fails | SKILL.md |
| Replay | running each finished task's test at the revision before the change and now; a task marked `pre-existing` must pass at that revision, one marked `(after T<n>)` is checked now only, any other must fail there | method/overview.md |
| Requirement (REQ-XXX-nnn) | one statement of required behavior, tagged with its capability's prefix and a number | method/format.md |
| Scenario (S, N, B) | a worked example under a requirement: S happy path, N negative case, B boundary case, each with a number | method/format.md |
| Spec delta | the part of a change that lists the requirements it adds, modifies or removes | method/format.md |
| Tier | the model strength a task or review needs (light, mid, strong) | method/roles/planner.md |
| Verification | the independent check of a finished change, written in `verification.md` | method/phases/verify.md |
| Architect | the role that writes the design | method/roles/architect.md |
| Critic (Spec Critic) | the role that reviews the spec and records findings in rounds | method/roles/spec-critic.md |
| Implementer | the role that writes the code and tests for a task | method/roles/implementer.md |
| Planner | the role that splits the design into tasks | method/roles/planner.md |
| Spec Author | the role that writes intent, scope and requirements | method/roles/spec-author.md |
| Spec Steward | the role that keeps the living spec current | method/roles/spec-steward.md |
| Verifier | the role that checks the finished change independently | method/roles/verifier.md |
| ANL (analysis) | the `analyze` command, which checks the spec, design and tasks against each other before the plan gate | specs/capabilities/analysis/spec.md |
| APR (approvals) | how the gates are recorded and protected from tampering | specs/capabilities/approvals/spec.md |
| ARC (archive) | `archive`, which folds a finished change into the living spec and carries its known gaps to the right capability | specs/capabilities/archive/spec.md |
| DEF (defects) | the defect log, and how an open blocking defect stops the verify gates | specs/capabilities/defects/spec.md |
| EVD (evidence) | the test runner and the checks of a change's tests: the `test` command, replay, mutation runs and sorting failures | specs/capabilities/evidence/spec.md |
| ORC (orchestration) | running a change through its steps: model tiers, `next` and `status` | specs/capabilities/orchestration/spec.md |
| `sdd.py test` | runs the tests of one task (`T7`), one component (`component EVD`) or everything (`full`), and reports which tests failed and why; the full output goes to `specs/.sdd/runs/last-run.log` | method/overview.md |
| `sdd.py sort-failures` | sorts failing tests into regression, expected or outside the change | method/overview.md |
| Block | A reusable assembly of shadcn components that an agent can use when building a page. | product owner |
| Active theme | The single theme file SDD uses to build UI in the current repository. | product owner |
| Theme key | A named setting in the active theme that controls a visual value wherever that setting is used. | product owner |
