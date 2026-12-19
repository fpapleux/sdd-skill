<!-- Planner: one task per scenario (group triangulating happy/boundary
examples of one rule), each negative right after its happy path.

- [ ] T1 REQ-CHK-001.S1 Guest pays for a cart
  - tier: mid
  - test:
  - red:
  - green:

When the constitution asks for a mutation check, add a "## Mutations"
section after the tasks (format: method/format.md):
- M1 REQ-CHK-001.N1 src/cart.py
  - find: `if not items:`
  - replace: `if False:`
-->

## Tasks

- [x] T1 REQ-RES-001.S1 Record the exact exception and the stated product-owner role
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_S1_records_exact_decision
  - red: AssertionError: 2 != 0 · approve did not accept resilience-exception (1 failed)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T2 REQ-RES-001.N1 Refuse an exception missing its rationale
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N1_requires_rationale
  - red: pre-existing (after T1) — validates required fields
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T3 REQ-RES-001.N2 Refuse approval evidence without the product-owner role
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N2_requires_stated_owner_role
  - red: pre-existing (after T1) — checks the declared product-owner role
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T4 REQ-RES-001.N3 Keep the original record when the same decision is submitted twice
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N3_keeps_original_decision_on_repeat
  - red: pre-existing (after T1) — publishes to an exclusive record slot
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T5 REQ-RES-001.N4 Leave an interrupted first decision ineffective after a fresh invocation
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N4_ignores_interrupted_staging
  - red: AssertionError: 'missing or incomplete resilience approval' absent from fresh check (after T1)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T6 REQ-RES-001.N5 Keep an exception draft ineffective without an approved policy
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N5_requires_approved_policy
  - red: pre-existing (after T1) — requires an approved policy fingerprint
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T7 REQ-RES-001.N6 Refuse a draft that names an unidentified guardrail
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N6_refuses_unidentified_rule
  - red: pre-existing (after T1) — looks up exactly one approved rule
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T8 REQ-RES-001.N7 Refuse a waiver for a mandatory privacy obligation
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N7_privacy_cannot_be_waived
  - red: pre-existing (after T1) — accepts only waivable operational rules
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T9 REQ-RES-002.S1 REQ-RES-002.S2 REQ-RES-002.S3 REQ-RES-002.S4 REQ-RES-002.S5 REQ-RES-002.B1 Record the approved departure at both applicable gates, preserve legacy behavior, retain the archive reference, and keep readiness times separate from approval
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_S1_REQ_RES_002_S2_REQ_RES_002_S3_REQ_RES_002_S4_REQ_RES_002_S5_REQ_RES_002_B1_gate_and_archive
  - red: AssertionError: exact decision reference not found in spec approval (after T1)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T10 REQ-RES-002.N1 Refuse a departure with no matching approval record
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N1_refuses_missing_approval
  - red: pre-existing (after T5) — pending checks reject a reference without a committed record
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T11 REQ-RES-002.N2 Refuse changed terms while preserving the original approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N2_refuses_changed_terms
  - red: AssertionError: 0 != 1 · spec approved despite changed terms (after T9)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T12 REQ-RES-002.N3 Refuse a superseded decision at the pending gate
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N3_refuses_superseded_decision
  - red: AssertionError: 0 != 1 · spec approved despite a recorded successor (after T9)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T13 REQ-RES-002.N4 Refuse the old binding after constitution reapproval and preserve the intent approval
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N4_requires_current_constitution
  - red: AssertionError: 0 != 1 · spec approved after the policy was reapproved (after T9)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T14 REQ-RES-002.N5 Refuse an operator-approved departure from a non-waivable safeguard
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N5_refuses_nonwaivable_at_gate
  - red: pre-existing (after T13) — checks current constitutional rule eligibility
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T15 REQ-RES-002.N6 Refuse unreadable approval evidence without recording a gate approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N6_refuses_unreadable_record
  - red: pre-existing (after T5) — refuses unreadable committed records
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T16 REQ-RES-002.N8 Refuse a declared departure that omits its decision reference
  - tier: light
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N8_refuses_missing_reference
  - red: pre-existing (after T5) — requires a decision reference
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T17 REQ-RES-002.N9 Refuse an otherwise valid decision for another change
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N9_refuses_reference_from_another_change
  - red: pre-existing (after T5) — verifies the recorded change identity
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T18 REQ-RES-002.N10 Refuse an approval bound to a different guardrail
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N10_refuses_reference_for_a_different_rule
  - red: AssertionError: 0 != 1 · spec approved an exception bound to another rule (after T13)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T19 REQ-RES-002.N11 Refuse a declaration that exceeds the approved scope
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N11_refuses_scope_expansion
  - red: AssertionError: 0 != 1 · plan approved a departure exceeding the approved scope (after T9)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T20 REQ-RES-002.N12 Refuse a declaration that names an unidentified rule
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N12_requires_identified_rule
  - red: pre-existing (after T13) — identifies the rule in the approved constitution
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T21 REQ-RES-002.N13 Refuse copied approval evidence bound to a different decision
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N13_refuses_copied_approval_binding
  - red: pre-existing (after T5) — checks the exact recorded bindings
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T22 REQ-RES-002.N14 Refuse ambiguous decision history without changing it
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N14_refuses_ambiguous_decision_history
  - red: AssertionError: 0 != 1 · spec approved despite competing successors (after T12)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T23 REQ-RES-003.S1 Record an owner-approved successor and preserve the exact predecessor
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_S1_appends_approved_revision
  - red: AssertionError: 1 != 0 · attempted revision collided with initial slot (after T1)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T24 REQ-RES-003.N1 Refuse a revision whose predecessor cannot be found
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_N1_requires_existing_predecessor
  - red: pre-existing (after T23) — validates the referenced predecessor
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T25 REQ-RES-003.N2 Keep the prior decision effective without a new owner approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_N2_requires_new_owner_approval
  - red: pre-existing (after T1) — requires role and explicit evidence on every decision
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T26 REQ-RES-003.N3 Refuse a revision of an already superseded predecessor
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_N3_refuses_superseded_predecessor
  - red: pre-existing (after T23) — requires the predecessor to be active
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T27 REQ-RES-003.N4 Keep the original effective after an interrupted successor write
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_N4_ignores_interrupted_revision
  - red: pre-existing (after T5) — ignores staging and T23 preserves the prior decision
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T28 REQ-RES-003.B1 Allow at most one effective successor when authorized revisions compete
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_B1_concurrent_revisions_have_one_winner
  - red: pre-existing (after T23) — keys the T1 exclusive publication slot by predecessor
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T29 REQ-RES-001.N4 REQ-RES-001.N7 V2 Exercise interrupted storage and forbidden privacy departure with prior approved history present
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_001_N4_REQ_RES_001_N7_preserves_existing_approvals
  - red: pre-existing (after T5) — staging is ignored and T1 preserves unrelated approved decisions
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.6s

- [x] T30 REQ-RES-002.B1 V3 Check the gate at and after the Brussels readiness deadline without expiring valid approval
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_B1_applies_at_and_after_brussels_cutoff
  - red: pre-existing (after T9) — accepts matching decisions without evaluating deadlines
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T31 REQ-RES-002.N13 V4 Pair one approved decision reference with another valid record and verify refusal and unchanged history
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N13_refuses_valid_record_with_another_reference
  - red: pre-existing (after T5) — compares the reference digest with valid stored content
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T32 REQ-RES-003.B1 V5 Resolve the committed winner as current after competing revisions
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_003_B1_committed_winner_is_effective
  - red: pre-existing (after T23) — records a current successor and the gate resolves it
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

- [x] T33 REQ-RES-002.S6 REQ-RES-002.S7 Record matching amended terms and preserve the historical exception on unrelated amendments
  - tier: strong
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_S6_REQ_RES_002_S7_amendment_preserves_decision_history
  - red: AssertionError: the approved 10:00 revision reference was absent from amendment evidence (after T23)
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.5s

- [x] T34 REQ-RES-002.N15 Refuse amended exception terms that retain the prior decision
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N15_refuses_changed_amended_terms
  - red: pre-existing (after T33) — amendment uses the same exception validation before updating approvals
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T35 REQ-RES-002.N16 Refuse a departure added after spec approval without a matching owner decision
  - tier: mid
  - test: tests/test_sdd.py::tests.test_sdd.ResilienceTests.test_REQ_RES_002_N16_refuses_unapproved_new_departure
  - red: pre-existing (after T33) — amendment uses the same exception validation before updating approvals
  - green: result: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.2s

## Method verification

- Update the skill, phase and role guidance, and interview and constitution templates alongside the CLI work. Review them against the approved method contract.
- Dogfood both interview entry points and the generated stakeholder interview. Trace a reconciled answer to a requirement and a test. Exercise disposable, internal, production, and critical examples from the spec and record the Critic and Verifier outcomes.
- Verify checkout readiness against the service window and privacy safeguards on recovery paths, including an unavailable safeguard. Record observed state and effects alongside the actual failure exercised.

## Mutations

The Implementer adds the executable mutation entries once each new CLI rule
passes its test. Cover recording, the gate, and revision history with the
constitution-required mutation evidence before merge.

- M1 REQ-RES-001.S1 skill/sdd/scripts/sdd.py
  - find: `role=args.role, evidence=evidence`
  - replace: `role="author", evidence=evidence`
- M2 REQ-RES-001.N1 skill/sdd/scripts/sdd.py
  - find: `if not isinstance(draft.get(field), str) or not draft[field].strip():`
  - replace: `if field != 'rationale' and (not isinstance(draft.get(field), str) or not draft[field].strip()):`
- M3 REQ-RES-001.N2 skill/sdd/scripts/sdd.py
  - find: `if args.role != "product-owner":`
  - replace: `if False:`
- M4 REQ-RES-001.N3 skill/sdd/scripts/sdd.py
  - find: `os.link(staged, folder / f"{slot}.json")`
  - replace: `os.replace(staged, folder / f"{slot}.json")`
- M5 REQ-RES-001.N4 skill/sdd/scripts/sdd.py
  - find: `if effective in UNLOCKED_STATUSES:`
  - replace: `if False:`
- M6 REQ-RES-001.N5 skill/sdd/scripts/sdd.py
  - find: `if not state["reference"] or state["changed"] or not rules:`
  - replace: `if not state["reference"] or not rules:`
- M7 REQ-RES-001.N7 skill/sdd/scripts/sdd.py
  - find: `if kind != "operational" or waiver != "waivable":`
  - replace: `if waiver != "waivable":`
- M8 REQ-RES-002.S1 skill/sdd/scripts/sdd.py
  - find: `append_approval(path, "spec (ultra)" if args.ultra else "spec", resilience_gate_evidence(path, evidence))`
  - replace: `append_approval(path, "spec (ultra)" if args.ultra else "spec", evidence)`
- M9 REQ-RES-002.N2 skill/sdd/scripts/sdd.py
  - find: `if decision.get("terms") != terms:`
  - replace: `if False:`
- M10 REQ-RES-002.N3 skill/sdd/scripts/sdd.py
  - find: `if reference in successors:`
  - replace: `if False:`
- M11 REQ-RES-002.N4 skill/sdd/scripts/sdd.py
  - find: `if decision.get("constitution") != fingerprint:`
  - replace: `if False:`
- M12 REQ-RES-002.N10 skill/sdd/scripts/sdd.py
  - find: `if decision.get("rule") != rule:`
  - replace: `if False:`
- M13 REQ-RES-002.N11 skill/sdd/scripts/sdd.py
  - find: `if decision.get("scope") != scope:`
  - replace: `if False:`
- M14 REQ-RES-002.N13 skill/sdd/scripts/sdd.py
  - find: `if resilience_digest(record) != digest:`
  - replace: `if False:`
- M15 REQ-RES-002.N14 skill/sdd/scripts/sdd.py
  - find: `if reference in visited or reference not in history or successors.get(reference, 0) > 1:`
  - replace: `if reference in visited or reference not in history:`
- M16 REQ-RES-003.S1 skill/sdd/scripts/sdd.py
  - find: `record["predecessor"] = predecessor`
  - replace: `record["predecessor"] = None`
- M17 REQ-RES-003.B1 skill/sdd/scripts/sdd.py
  - find: `slot = resilience_digest({"predecessor": predecessor})`
  - replace: `slot = resilience_digest({"predecessor": predecessor, "terms": record["terms"]})`
- M18 REQ-RES-002.N15 skill/sdd/scripts/sdd.py
  - find: `validate_resilience_departures(project, path, departures)`
  - replace: `pass`
- M19 REQ-RES-002.S7 skill/sdd/scripts/sdd.py
  - find: `if resilience_digest({"departures": departures}) != approved_resilience_fingerprint(text):`
  - replace: `if departures:`
- M20 REQ-RES-002.S6 skill/sdd/scripts/sdd.py
  - find: `evidence = resilience_gate_evidence(path, evidence, include_empty=True)`
  - replace: `pass`
