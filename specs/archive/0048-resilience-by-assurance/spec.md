<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Get the next free ID with
`sdd.py next-req <PREFIX>`. Locked at the spec gate (mini: the plan gate). -->

## Requirements

**Method contract**

This contract applies to new systems or executables and changes that materially
affect how existing systems behave under disruption. Review the method and
dogfood the cases below. The numbered requirements specify CLI behavior.

- **Constitution.** Record the default resilience model, its relationship to the approved assurance level, and the project's essential guardrails. Give each rule a stable reference and identify which rules are waivable. Mark applicable mandatory privacy rules as non-waivable. Existing projects can adopt this with constitution reapproval.
- **Interview.** In `propose` and `quick`, ask the product owner plain-language questions about a familiar task being interrupted. Include equivalent prompts in the generated interview file when an external stakeholder round is held. Ask what people need to preserve, what they still need to do, what they need to know before trying again, and when waiting or repeating work becomes a problem. Ask where saved or acknowledged work could go missing. Record the person's words and reconcile stakeholder input with the owner. Trace material answers to an observable requirement and its verification scenario. Technical terms and architecture decisions belong in subsequent phases.
- **Specification.** Derive observable behavior for applicable disruptions. Define the starting state, disruption, interruption behavior, recovery trigger, and end state. Cover prevention, detection, safe continuation, restart and return to normal service, data loss, and uncertain external effects as applicable. Define service windows and measurable recovery or data-loss limits when agreed. Trace the behavior to the interview or an approved guardrail.
- **Data loss.** Follow saved and acknowledged work from capture and acknowledgement through processing, storage, and recovery. Include incomplete writes, overwrites, silently missing records, and interrupted or failed recovery where applicable. For each relevant case, specify what survives, the allowable loss, how loss becomes visible, and the proof required at the effective assurance level.
- **Privacy.** When personal information can be affected, derive preventive controls from the applicable project obligations. Carry them through normal operation, backup, restore, replay, temporary copies, logging, and operator access as applicable. Specify that operator settings, emergency controls, and recovery entry points cannot disable mandatory safeguards. Applicable obligations remain binding through constitution reapproval. Specify that affected processing stops or stays unavailable if a required safeguard cannot operate. Resolve uncertainty about applicable obligations with the responsible privacy authority.
- **Clarification.** Before the existing spec or combined plan gate, review the whole workflow for omitted risks and open decisions, including interruption around acknowledged work and overlaps between recovery and privacy. Resolve product choices with the owner. Keep routine resilience review in the method and its existing review record, without adding a CLI gate for its presence.
- **Design and verification.** Derive architecture from approved behavior. Trace applicable failure modes and tests to scenario IDs. Verify the claims at the actual boundary, including process restart or backup restore when claimed. Record the environment, disruption, observed state, effects, and result. Treat a test that stops short of the claimed recovery boundary as a verification gap.

The effective assurance level is the minimum depth of review and proof, including when the constitution assigns different resilience models to different classes of work.

| Effective level | Minimum method evidence for an applicable change |
| --- | --- |
| `prototype` | Record what may be discarded, demonstrate recovery behavior the prototype claims, and record deferred cases as known gaps. |
| `internal` | Check representative state before and after a safe rerun or restart, and applicable dependency failures. Verify preserved work and avoid unintended repeat effects. |
| `production` | Use the normal entry point in a representative environment to exercise relevant disruptions. Verify durable state, data-loss and readiness limits, user and operator visibility, and restore where required. |
| `critical` | Verify critical invariants across applicable repeated and concurrent failures, including interruption during recovery and the safe outcome when recovery cannot proceed. |

Dogfood with a disposable demo, a file-writing CLI, a production worker with an uncertain external acknowledgement, and a critical workflow with interrupted recovery. Verify that the interview stays brief for a stateless utility. Trace a plain-language stakeholder answer through owner reconciliation to a requirement and a test. Give the reviewer a proposal that omits an in-flight recovery decision and confirm the reviewer flags it. For a change with no declared departure, confirm the CLI adds no approval condition for the routine review. Exercise an eight-hour production service window where an approved exception sets readiness by the next opening. During restore or replay, show that deleted personal data and stale access permissions remain unavailable. Try operator settings, emergency controls, and recovery entry points. Confirm that none can disable a mandatory safeguard and that affected processing stays blocked if the safeguard is unavailable.

For exception approvals, ask the operator “In what role are you approving?”
Record the operator's stated product-owner role and explicit approval of the
exact decision. The CLI uses SDD's existing local trust model. It verifies the
role declaration and record binding. Operator identity and repository access
remain governed by the existing agent and repository rules.

An exception is an approved design decision for its change and scope. No date
or event ends it automatically. A service window or readiness deadline is
part of its design terms. An approved revision supersedes the earlier decision.
A pending gate must match the currently approved constitution. An amendment
that changes the declared departures checks the resulting declarations against
the approved policy. An unrelated amendment keeps the historical approval.
Historical approvals continue to identify the decision and policy used at that gate.

### REQ-RES-001 Record a scoped resilience exception

When the operator explicitly approves a complete exception to a waivable resilience guardrail in the stated role of product owner, SDD shall record the exception against the approved constitution fingerprint and change, preserving its exact rule and exception text, scope, rationale, risk, stated role, and approval evidence.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | approved production guardrail requiring checkout to return within one hour and the operator explicitly approves, as product owner, readiness by the next 09:00 opening after a failure outside the 09:00–17:00 Europe/Brussels service window, with scope, risk, and rationale | the exception is recorded | the record binds that exact exception, stated role, and approval to the change, rule, and approved constitution · expiry and closure fields are unnecessary |
| N1 | validation | a proposed exception with no rationale | recording is requested | SDD reports the missing rationale · no approved record is created |
| N2 | access | approval evidence is supplied with the stated role of change author, or with no stated role | recording is requested | SDD requires the product-owner role · no approved record is created |
| N3 | state | an approved and active exception | recording is requested again for the same decision | SDD identifies the existing record · the original record and approval history stay intact |
| N4 | dependency | recording is interrupted after a partial record is written | a fresh SDD invocation checks the proposed exception | SDD reports that the record is incomplete · the exception is ineffective and the previous active decision, approval history, and gate status stay intact |
| N5 | state | a complete proposal whose project has no approved resilience policy | recording is requested | SDD reports that the policy is unapproved or absent · the proposal confers no approval and may remain a draft |
| N6 | validation | a proposal naming a guardrail absent from the approved constitution | recording is requested | SDD reports the unidentified rule · the proposal confers no approval and may remain a draft |
| N7 | access | a guardrail identified as a mandatory privacy obligation but also marked waivable | recording is requested | SDD refuses the departure · the proposal confers no approval and prior history stays intact |

- N/A boundary: the approval has no time limit

### REQ-RES-002 Enforce the approved exception at the gate

When a change declares a departure at its spec or combined plan gate, or an amendment changes its departure declarations, SDD shall accept those declarations only when each rule is waivable and a current approved exception matches the constitution, change, rule, terms, and scope.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an otherwise ready standard change with an approved exception matching the production service window | the operator approves the spec | the resilience gate accepts the exception and the approval retains its reference |
| S2 | happy | an earlier spec-approved change with no declared departure or resilience section | `check --stage spec` runs | no new resilience error appears and the historical approval stays intact |
| S3 | happy | an otherwise ready mini change with a matching approved exception | the operator approves the combined plan | SDD records the plan approval and retains the exception reference |
| S4 | happy | an otherwise ready new change with no declared departure | the operator requests the applicable spec or combined plan gate | SDD applies the existing approval checks without requiring an exception |
| S5 | happy | a verified standard change whose gate recorded an approved exception | SDD archives the change | the archive retains the exact approved decision or a reference that resolves to it, including its scope and policy binding |
| S6 | happy | a spec-approved change declares 09:00 and the amended declaration names the current owner-approved revision to 10:00 | amendment approval is requested | SDD locks the new spec and records the matching 10:00 reference · the prior 09:00 decision and gate approval remain readable |
| S7 | happy | a spec-approved change has an unchanged declared departure and the constitution was subsequently reapproved | an unrelated specification amendment is approved | SDD locks the amended spec using the existing approval process · the historical exception reference stays intact |
| N1 | validation | a declared exception reference with no matching approval record | the applicable gate runs | SDD reports the missing approval · the gate does not advance |
| N2 | state | the owner approved a checkout readiness target of 09:00 and the declared target now says 10:00 | the applicable gate runs | SDD reports that the approved terms no longer match · prior evidence and gate status stay intact |
| N3 | state | a change still references a decision superseded by a newly approved exception | the applicable gate runs | SDD identifies the superseded decision · the gate does not advance |
| N4 | state | constitution reapproval changed the approved fingerprint after a prior gate recorded its approval and a pending gate still references the old exception | the pending gate runs | SDD reports the constitution mismatch · the pending gate does not advance and the prior decision and gate approval remain readable |
| N5 | access | the product owner requests permission to disable a non-waivable safeguard during a restore | the applicable gate runs | SDD identifies the non-waivable rule · the gate does not advance |
| N6 | dependency | SDD cannot read the referenced exception record | the applicable gate runs | SDD reports the unreadable approval · no approval is recorded |
| B1 | boundary | an otherwise valid exception requires checkout readiness by 09:00 Europe/Brussels and the spec gate runs at exactly 09:00 or later | the operator approves the spec | the gate accepts the matching exception regardless of the readiness deadline · its terms still require readiness by 09:00 |
| N8 | validation | a standard change declares a departure without naming any exception approval | spec approval is requested | SDD reports the missing reference · gate status and approval history stay intact |
| N9 | access | a mini change references a valid exception for another change against the same rule | combined plan approval is requested | SDD reports the wrong change · gate status and approval history stay intact |
| N10 | validation | a standard change references an exception for a different rule | spec approval is requested | SDD reports the wrong rule · gate status and approval history stay intact |
| N11 | validation | a mini change declares that checkout and dispatch may recover by opening, but its exception covers only dispatch | combined plan approval is requested | SDD reports that checkout is outside the approved scope · gate status and approval history stay intact |
| N12 | validation | a departure points to a rule identifier missing from the approved constitution | the applicable gate runs | SDD reports the unidentified rule · the gate does not advance |
| N13 | access | a new exception cites the operator's approval of a different exact decision | the applicable gate runs | SDD reports an approval binding mismatch · it records no gate approval |
| N14 | state | the available exception history presents competing effective successors to one decision | the applicable gate runs | SDD reports the ambiguity · it records no gate approval and preserves the history |
| N15 | state | a spec-approved change amends a 09:00 declaration to 10:00 while retaining the 09:00 decision reference | amendment approval is requested | SDD reports the terms mismatch · the approved spec fingerprint, status, and approval history stay intact |
| N16 | validation | a spec-approved change adds a departure without a matching owner-approved exception reference | amendment approval is requested | SDD reports the missing approval · the approved spec fingerprint, status, and approval history stay intact |

For the checkout example, verify that after an overnight outage, readiness at
09:00 Europe/Brussels meets the approved target and readiness after 09:00
misses it. Both observations are about runtime behavior and leave the approval
record in effect.

### REQ-RES-003 Preserve prior decisions when an exception changes

When a product owner approves a revision to an existing resilience exception, SDD shall record a new decision linked to the prior decision and retain the prior record and approval unchanged.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an active exception requiring readiness by 09:00 and the operator explicitly approves a revision to 08:00 in the stated product-owner role | the revision is recorded | the new record is effective and refers to the superseded record · both approvals and their exact terms remain readable |
| N1 | validation | a revision naming a prior decision that cannot be found | recording is requested | SDD reports the missing decision · no revision becomes effective |
| N2 | access | an agent proposes changing an approved exception without new approval in the stated product-owner role | recording is requested | SDD refuses the revision · the prior approved terms remain effective |
| N3 | state | a prior decision has already been superseded | a new revision attempts to replace the superseded decision without naming the active one | SDD reports the conflict · the active decision and full history remain intact |
| N4 | dependency | storing an owner-approved revision is interrupted after a partial successor record is written | a fresh SDD invocation checks the revision | SDD reports the incomplete successor · the original decision remains effective and its record, approval history, and gate status stay intact |
| B1 | boundary | two operator approvals in the stated product-owner role name the same active predecessor and specify different terms | both revisions are submitted concurrently | at most one becomes effective · the other reports a conflict and the predecessor and its approval remain intact |

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->

- SDD checks declared exceptions and their approval evidence. The reviewer identifies departures that the change has omitted.
- The local CLI trusts the operator's stated approval role and the repository's existing access controls. A role declaration is not independent authentication, and coordinated rewriting of approval records and their references falls outside that trust model.
