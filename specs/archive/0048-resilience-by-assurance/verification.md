<!-- Verifier: format in method/roles/verifier.md. The operator approves the
results at the third gate (sdd.py approve results); a mini change moves to
verified with sdd.py advance verified, or with approve results in ultra. -->

## Verification

- Date: 2026-12-19 · Verifier: subagent (strong)
- Full suite: `SDD test full` → 1,098 passed, zero failures or errors, one installed-theme environment skip.
- Check: `SDD check --stage verify` → OK, with 18 task warnings for behavior already covered by an earlier task. Replay confirmed those current runs.
- Replay: `SDD replay --base ba0c604` → 28 confirmed, 0 mismatch, 0 skipped.
- Mutate: `SDD mutate` → 17 caught, 0 survived or invalid.
- New decision helper block: 41 of 50 branch outcomes exercised (82%). The uncovered refusals include malformed policy or departure input, malformed references or record shape, a mismatch between a valid record and the digest in its reference, unreadable or missing drafts, an invalid or wrong-rule predecessor, ambiguous successors of the directly referenced record, and storage failure. Existing tests cover analogous input refusals, ambiguous ancestry, and orphaned staging. The direct storage-error and exact-reference boundaries need stronger evidence.

Test references below are tasks in `tasks.md`, each linked to its named test in `tests/test_sdd.py::ResilienceTests`.

| Scenario | Test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-RES-001.S1 | T1 | pass | yes |
| REQ-RES-001.N1 | T2 | pass | yes |
| REQ-RES-001.N2 | T3 | pass | yes |
| REQ-RES-001.N3 | T4 | pass | yes |
| REQ-RES-001.N4 | T5 | pass | weak: no earlier approval or active decision in the fixture, and no injected write failure |
| REQ-RES-001.N5 | T6 | pass | yes |
| REQ-RES-001.N6 | T7 | pass | yes |
| REQ-RES-001.N7 | T8 | pass | weak: existing decision history is empty |
| REQ-RES-002.S1 | T9 | pass | yes |
| REQ-RES-002.S2 | T9 | pass | yes |
| REQ-RES-002.S3 | T9 | pass | yes |
| REQ-RES-002.S4 | T9 | pass | yes |
| REQ-RES-002.S5 | T9 | pass | yes |
| REQ-RES-002.B1 | T9 | pass | weak: clock not pinned and runtime cutoff is absent from the automated test |
| REQ-RES-002.N1 | T10 | pass | yes |
| REQ-RES-002.N2 | T11 | pass | yes |
| REQ-RES-002.N3 | T12 | pass | yes |
| REQ-RES-002.N4 | T13 | pass | yes |
| REQ-RES-002.N5 | T14 | pass | yes |
| REQ-RES-002.N6 | T15 | pass | yes |
| REQ-RES-002.N8 | T16 | pass | yes |
| REQ-RES-002.N9 | T17 | pass | yes |
| REQ-RES-002.N10 | T18 | pass | yes |
| REQ-RES-002.N11 | T19 | pass | yes |
| REQ-RES-002.N12 | T20 | pass | yes |
| REQ-RES-002.N13 | T21 | pass | weak: altered bytes fail their own digest; a valid different decision paired with another approval reference is untested |
| REQ-RES-002.N14 | T22 | pass | yes |
| REQ-RES-003.S1 | T23 | pass | yes |
| REQ-RES-003.N1 | T24 | pass | yes |
| REQ-RES-003.N2 | T25 | pass | yes |
| REQ-RES-003.N3 | T26 | pass | yes |
| REQ-RES-003.N4 | T27 | pass | yes |
| REQ-RES-003.B1 | T28 | pass | weak: only one write succeeds, but the successor is not resolved as effective by the reader |

### Method dogfood

- `propose` and `quick` share the interview hook. A stateless utility rerun returned the same output with no retained work, requiring one answer about rerun behavior in the walkthrough.
- Generated a real temporary stakeholder interview, stored a fixture return about preserving acknowledged work, reconciled its point, and traced it to a requirement. After an interrupted staged write, a fresh file-reader process saw the acknowledged value and ignored the staging file.
- A disposable worker modeled an external effect followed by process exit without acknowledgement. Its fresh process saw the recorded dispatch and paused, with one remote effect. The paper review flagged an omitted decision about resubmission. In an actual temporary SDD project, the scoped overnight approval passed the spec gate and remained attached. A synthetic readiness check accepted 09:00 Brussels and rejected 09:00:01. A second change passed the existing spec gate without a departure or routine resilience record.
- A disposable restore process staged a snapshot without deleted personal data, then exited. With a mandatory safeguard unavailable, four modeled entry points stayed blocked after restart. Once the safeguard returned, the fixture made only the permitted data and current access visible. This exercises the method on a synthetic process and backup and provides no evidence for a deployed system.
- The first production dogfood pass reused a requirement ID in its second temporary change. The fixture was corrected to use a distinct ID and that case was rerun successfully.

### Findings

- V1 (spec gap): A disposable standard change passed spec approval with a 09:00 exception, then accepted and locked a substantive amendment to 10:00 against the same decision. RES-002 explicitly names standard spec approval and mini combined plan approval. Recommend amending its scope to require a matching decision whenever `approve amend` changes a departure, retain the exact approved reference, and test acceptance and refusal. Operator disposition required.
- V2 (weak tests): RES-001.N4 and N7 need a genuinely approved predecessor/history in the refusal fixtures. For N4, inject a failing publish operation after writing staged bytes, then use a fresh CLI check and compare the prior records and gate approval bytes.
- V3 (weak test): RES-002.B1 needs deterministic gate-time evidence. The separate runtime walkthrough meets the calendar example but the named test does not bind gate timing. Preserve the terms and assert eligibility at the specified local cutoff and after it.
- V4 (weak test): RES-002.N13 needs trusted-record and reference mismatch evidence separate from byte-tampering evidence. Use valid decision content and a different previously issued reference and assert unchanged gate state and decision history.
- V5 (weak test): RES-003.B1 needs to read and resolve the committed winner as current, in addition to the conflict and predecessor preservation assertions.

Verdict: GAPS — four fixable evidence findings and one operator decision about amendment scope.

### Round 2 — evidence follow-up

- Date: 2026-12-19 · Verifier: subagent (strong)
- Full suite: `SDD test full` → 1,102 passed, zero failures or errors, one installed-theme environment skip.
- Check: `SDD check --stage verify` → OK. The 22 dependent or pre-existing red-evidence annotations remain visible and replay confirmed the current runs.
- Replay: `SDD replay --base ba0c604` → 32 confirmed, 0 mismatch, 0 skipped.
- Mutate: `SDD mutate` → 17 caught, 0 survived or invalid.
- New decision helper block: 42 of 50 branch outcomes exercised (84%). The follow-up exercises a storage error and a mismatch between a valid record and the digest in its reference. Remaining uncovered branches are variations of the covered refusal categories, including malformed references and record shapes, missing or malformed drafts, wrong-rule predecessors, and directly referenced competing successors.

| Scenario | Supplemental test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-RES-001.N4 | T29 | pass | yes: publication fails after staging, a fresh CLI refuses the incomplete record, and the previous decision and gate approval remain intact |
| REQ-RES-001.N7 | T29 | pass | yes: the privacy departure is refused and the earlier decision and approval history stay intact |
| REQ-RES-002.B1 | T30 | pass | yes: the spec gate accepts the same binding with the clock at and after opening, preserving the readiness target |
| REQ-RES-002.N13 | T31 | pass | yes: substituting another valid decision under the first reference is refused and changes no prior approval |
| REQ-RES-003.B1 | T32 | pass | yes: after the competing write loses, the spec gate resolves and records the sole successor and preserves the predecessor |

- V2–V5 closed after T29–T32. The unchanged Round 1 evidence still covers the other scenarios and the disposable method dogfood.
- V1 remains open for operator disposition. A normal amendment records the operator's ordinary approval but can lock changed departure terms under an earlier, incompatible exception reference. Recommend adding an explicit departure check only when an amendment changes a declaration, recording the matching new decision reference and preserving historic evidence. The alternative is to record the amendment-path limitation as a known gap through the existing amendment gate.
- Existing project defects D1–D6 are deferred UI findings from the baseline. This change introduced no new defect in the full suite.

Verdict: GAPS — all scenario evidence checks pass; amendment scope awaits operator disposition.

### Round 3 — owner-approved amendment

- Date: 2026-12-19 · Verifier: subagent (strong)
- Full suite: `SDD test full` → 1,105 passed, zero failures or errors, one installed-theme environment skip.
- Check: `SDD check --stage verify` → OK, with 24 dependent or pre-existing red-evidence annotations and zero open questions.
- Replay: `SDD replay --base ba0c604` → 35 confirmed, 0 mismatch, 0 skipped.
- Mutate: `SDD mutate` → 20 caught, 0 survived or invalid. The new mutations independently break the amendment rule check, preservation for unrelated amendments, and recording of the revised decision reference.
- Changed decision helper block: 60 of 70 branch outcomes exercised (85.7%). Remaining uncovered refusal branches are input and stored-record variations covered by analogous cases. An independent disposable CLI run also exercised removal of a declaration and preserved the historical references.

| Scenario | Supplemental test | Result | Then fully asserted |
| --- | --- | --- | --- |
| REQ-RES-002.S6 | T33 | pass | yes: records the matching 10:00 revision, preserves the original 09:00 decision and gate evidence, and passes the new spec lock check |
| REQ-RES-002.S7 | T33 | pass | yes: an unrelated amendment passes after constitution reapproval, with prior exception history retained |
| REQ-RES-002.N15 | T34 | pass | yes: changed terms against the old decision are refused, with proposal and decision history byte-for-byte unchanged |
| REQ-RES-002.N16 | T35 | pass | yes: a new unapproved departure is refused before gate evidence or the spec lock changes |

- Independently exercised the combined-plan path in a temporary project through fresh CLI processes. It refused changed terms against the old reference, accepted the matching owner-approved revision, and retained both historical references after a later approved removal. The unrelated-amendment test was also rerun separately.
- V1 closed under approved amendment A1. The prior rounds retain the other scenario results and disposable method dogfood. The six deferred baseline UI defects remain outside this change. No new defects or open verifier findings remain.

Verdict: PASS
