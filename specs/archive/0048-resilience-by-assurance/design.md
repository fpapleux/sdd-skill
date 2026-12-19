<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec.md; anything new goes back as a question. -->

## Approach

- Add an optional `## Resilience` policy to the constitution template. Reuse the constitution approval fingerprint and Markdown table parser for rule IDs and classifications. Existing projects can adopt the section through constitution reapproval.
- Put the resilience walkthrough into the existing interview, stakeholder, specification, Critic, and Verifier instructions. Use the existing change files for routine review and evidence.
- Extend `approve` to record the operator's product-owner role and evidence against the exact exception or revision. Use the existing local trust model. Store complete decisions in the change folder and let the existing archive move preserve them.
- Publish each complete record to a single file slot for the initial decision or predecessor. Write and flush a temporary file in the same directory, then publish it with an exclusive hard link. A second writer to the same slot receives a conflict. Ignore temporary files during reads and keep prior records. A multi-file transaction or new database would add machinery to a local decision record.
- Reuse a single departure check at standard spec approval and mini combined plan approval. Lock a present departure table with the spec, preserving fingerprints when absent. Record the accepted decision reference in the gate approval and preserve earlier approvals as history. Test the policy mismatch by reapproving the constitution after intent approval and before the pending standard spec gate.
- Preserve a normalized departure-table fingerprint with the existing gate evidence to recognize a changed declaration during `approve amend`. Reuse the same check before writing the new spec lock. Record the resulting references at that gate, and leave historical references available when a declaration is unchanged or removed.

## Components and interfaces
<!-- One line per new interface, e.g. "- interface: parse_duration". -->

- `sdd.py` approval, check, and archive paths and local decision records (REQ-RES-001, REQ-RES-002, REQ-RES-003).
- Constitution and change templates document policy and departure records (REQ-RES-001, REQ-RES-002).
- Interview and generated stakeholder interview, author and Critic guidance, design and verification guidance carry the approved method contract into normal and fast paths.
- interface: Resilience policy table
- interface: Resilience departure table
- interface: approve resilience-exception
- interface: Resilience decision record

## Test strategy
<!-- Unit/integration split, test doubles for each dependency scenario.
"Test component" runs the tests of one capability at a checkpoint; `{prefix}`
stands for its requirement prefix, e.g. `python3 -m unittest -k REQ_{prefix}_`.
"Test report" is the JUnit XML file the runner writes, git-ignored, e.g.
`build/junit.xml`. -->
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run {name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`
- Test policy and decision parsing with isolated fixtures. Test record creation and exact gate outcomes through the CLI against disposable projects. Simulate an interrupted write before publication, an unreadable record, and competing writers to one predecessor. Assert unchanged gate status, decision history, and prior records on refusals.
- Review the changed method and dogfood the cases in the approved spec, including stakeholder reconciliation, the overnight service window, and privacy controls during restore. Record observations alongside the CLI tests at verification. Run the required rule mutations after the new tests pass.

## Failure modes
<!-- One line per way the design can fail, answered by scenarios or N/A:
- FM1 <what fails> → REQ-ABC-001.N1
- FM2 <what fails> → N/A: <why this design rules it out>
or, when nothing new can fail, a single line:
- None — <reason>
At production and above, analyze reports an empty section as an error. -->

- FM1 Missing role, evidence for a different decision, or missing rationale → REQ-RES-001.N1, REQ-RES-001.N2, REQ-RES-002.N13, REQ-RES-003.N2
- FM2 Policy is absent, reapproved, or lacks the named rule → REQ-RES-001.N5, REQ-RES-001.N6, REQ-RES-002.N4, REQ-RES-002.N12
- FM3 A mandatory privacy or non-waivable rule is declared waivable → REQ-RES-001.N7, REQ-RES-002.N5
- FM4 A decision write fails before publication or leaves unreadable evidence → REQ-RES-001.N4, REQ-RES-002.N6, REQ-RES-003.N4
- FM5 A declaration has no matching reference or the terms, change, rule, or scope differ → REQ-RES-002.N1, REQ-RES-002.N2, REQ-RES-002.N8, REQ-RES-002.N9, REQ-RES-002.N10, REQ-RES-002.N11
- FM6 A duplicate, superseded record, competing revision, or conflicting history is presented → REQ-RES-001.N3, REQ-RES-002.N3, REQ-RES-002.N14, REQ-RES-003.N1, REQ-RES-003.N3, REQ-RES-003.B1
- FM7 The gate treats a service readiness deadline as expiry → REQ-RES-002.B1
- FM8 Historical records or changes without a departure are affected by adoption → REQ-RES-002.S2, REQ-RES-002.S4, REQ-RES-002.S5
- FM9 A post-approval amendment changes terms or adds an unapproved departure, or an unrelated amendment incorrectly revalidates the historical binding → REQ-RES-002.S6, REQ-RES-002.S7, REQ-RES-002.N15, REQ-RES-002.N16

## Contracts
<!-- One entry per interface line, with its inputs, outputs and errors:
### parse_duration
- Input: …
- Output: …
- Errors: …
-->

### Resilience policy table

- Input is the approved constitution's optional `## Resilience` model and table of rule ID, kind, waiver eligibility, and rule text. Mark mandatory privacy separately from waiver eligibility so the CLI can reject conflicting declarations.
- Output is the current approved rule and constitution fingerprint. An absent, unidentified, ambiguous, or ineligible policy cannot authorize a departure. A project with no declared departure uses its existing gates.

### Resilience departure table

- Input is an optional `## Resilience departures` table in the proposal with rule ID, exception terms, scope, and approved decision reference. The gate uses the recorded decision content to check the declaration and retains the chosen reference in its approval evidence. A present table is part of the spec lock. An absent table does not change existing spec fingerprints.
- Output is a matched decision for each declared departure, or a refusal naming the missing or mismatched field. The CLI has no routine-review presence check.

### approve resilience-exception

- Input is the active change, a complete decision draft with the exact terms shown to the operator, `--role product-owner`, recorded `--evidence`, and a predecessor reference for a revision. The skill asks for the role at approval as specified.
- Success records one decision and prints its reference. Refusal identifies the missing role, binding, policy, or decision problem. It cannot change an approved record or advance a gate.

### Resilience decision record

- Each slot contains one complete UTF-8 JSON decision, including change, rule, approved policy fingerprint, exact terms, scope, rationale, risk, declared role, evidence, and predecessor where present. Use the change, rule, and declared departure as the lineage and the predecessor to choose the revision slot. Competing terms use the same predecessor slot. The reference binds the canonical decision content using the existing fingerprint approach.
- A reader resolves its reference within the change, including after archive. It refuses a missing or incomplete record, a changed binding, or ambiguous history. If the expected slot has no committed record after an interrupted write, report that approval is incomplete and retain the prior effective record. Staging files carry no authority. The model trusts existing access to the repository and the operator's recorded role.
