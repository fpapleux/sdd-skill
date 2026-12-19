---
capability: resilience
prefix: RES
---

# Capability: resilience

<!-- Living spec: the current, approved behavior of this capability.
Maintained by `sdd.py archive`. Do not edit by hand. -->

## Known gaps
<!-- Behavior deliberately not handled yet, carried from archived changes. -->
- SDD checks declared exceptions and their approval evidence. The reviewer identifies departures that the change has omitted. (0048-resilience-by-assurance)
- The local CLI trusts the operator's stated approval role and the repository's existing access controls. A role declaration is not independent authentication, and coordinated rewriting of approval records and their references falls outside that trust model. (0048-resilience-by-assurance)

## Change history
- 0048-resilience-by-assurance — Make resilience explicit at each assurance level (2026-12-19): added REQ-RES-001, added REQ-RES-002, added REQ-RES-003

## Requirements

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
