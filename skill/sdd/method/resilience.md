# Resilience

Review resilience for a new system or executable and when a change materially
affects behavior under disruption. The approved constitution records the
project's resilience model and its essential guardrails. The effective
assurance level sets the minimum depth of review and proof, including when
different kinds of work use different models.

## Interview

In `propose` and `quick`, start with one familiar task. Ask the operator one
question at a time and use an example from their work.

- If this stops halfway through, what should still be there when you return?
- What can you still do while you're waiting? When does the wait matter?
- If you saved or sent something but can't see whether it worked, what would
  you need to know before trying again?
- Which work would cause a problem if it had to be redone or happened twice?

Follow up on the consequences that matter. A stateless utility may need one
answer about a safe rerun. Where a stakeholder round is held, use the same
plain-language prompts in the generated interview. Record the person's words,
reconcile stakeholder answers with the operator, and trace the decision into
an observable requirement and its verification scenario.

## Specification and clarification

- Walk the affected workflow through prevention, detection, safe continuation,
  interruption, restart, and return to normal as applicable. Include dependency
  failures, overload, lost confirmations, partial writes and storage loss
  where they affect the agreed behavior.
- Trace saved and acknowledged work from capture through recovery. For relevant
  failure points, say what survives, what loss is acceptable, how missing work
  becomes visible, and whether work pauses, resumes, or may safely be rerun.
  Include overwrite, silent omission, and recovery that can itself fail.
- Derive mandatory privacy safeguards from applicable obligations. Check
  operator settings, emergency controls, and recovery entry points, including
  backup, restore, replay, temporary copies, access, and logging when applicable.
  Operator controls cannot bypass these safeguards, and constitution
  reapproval cannot waive applicable obligations. Affected processing stays
  blocked while a mandatory safeguard is unavailable. Resolve applicability
  with the responsible privacy authority.
- Before the applicable approval gate, the reviewer walks the whole workflow
  and records omitted decisions and how they were resolved in the existing
  review files. The CLI checks declared exceptions at the applicable gate.

| Level | Minimum evidence for an applicable change |
| --- | --- |
| `prototype` | Record what may be discarded, demonstrate recovery behavior the prototype claims, and record deferred cases as known gaps. |
| `internal` | Exercise a safe rerun or restart with representative state and relevant dependency failures. Check preserved work and unintended repeat effects. |
| `production` | Exercise relevant disruptions through the usual entry point in a representative environment. Measure agreed readiness and loss limits, check what users and operators see, and exercise a restore when required. |
| `critical` | Verify critical invariants across relevant repeated and concurrent failures, an interruption during recovery, and the safe outcome when recovery cannot proceed. |

## Exceptions and approval

Give each guardrail a stable ID in the constitution. Its kind is `operational`
or `mandatory-privacy`. Use `waivable` or `non-waivable` for waiver eligibility.
The owner approves the constitution through the existing constitution gate.

When a proposed design departs from a waivable rule, show the operator the exact
rule, exception terms, scope, rationale, and risk. Ask “In what role are you
approving?” Record the operator's stated product-owner role and explicit
approval of those exact terms. A decision is scoped to the current
constitution and change. A readiness deadline belongs to the design and does
not end approval. A revision requires a new owner approval and preserves the
original decision.

Prepare a JSON draft for `SDD approve resilience-exception --decision <file>
--role product-owner --evidence "<operator's words and where>"`. The draft has
`rule`, `terms`, `scope`, `rationale`, and `risk` string fields. A revision also
names the current decision reference in `predecessor`. Carry the returned
reference in the proposal's `## Resilience departures` table with columns
`Rule`, `Terms`, `Scope`, and `Decision`. The standard spec or mini combined
plan gate checks the decision against the approved policy and retains the
reference. SDD uses the existing local approval trust model and the operator's
stated role.

If a spec amendment changes the departure table, `SDD approve amend` checks
the remaining declarations against the current approved policy before locking
the amended spec. It records the matching decision references and preserves
prior approvals. An unrelated amendment keeps the historical exception
reference, including after constitution reapproval.

## Design and verification

Derive the architecture and test plan from the approved scenarios. Trace
failure modes and tests to scenario IDs. Verify each claim at the boundary it
names, such as a fresh process for restart behavior or the stated backup for
restore behavior. Inject the relevant disruption and record the environment,
observed state, external effects and result. Verify readiness and operator
messages where promised. A test that stops short of the claimed boundary
leaves a verification gap.
