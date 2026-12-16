---
id: 0009-retire-known-gaps
title: A change retires the known gaps it resolves
type: feature
size: mini
assurance: production
status: draft
capabilities: archive=ARC
created: 2026-11-02
---

# 0009-retire-known-gaps — A change retires the known gaps it resolves
> Mini change: one gate, where the plan approval covers the spec and the plan.

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. 2–5 lines. -->

`archive` adds known gaps to the living spec and never removes one, so a gap
that a later change resolves stays listed as if it were still open. After
0007 lands, the `evidence` and `defects` specs will still say a failing test
outside the change "needs a baseline (follow-up change)". For the operator,
who reads the living spec as the truth. The outcome: a change can name the
living gaps it resolves, and archiving it removes them, with a record of why.

## Scope
- In: a change lists the living known gaps it resolves, each by its capability and its text as the living spec has it. The list is part of the spec, so it is locked at approval like Known gaps.
- In: `archive` removes each listed gap from that capability's Known gaps and adds to the Change history line that the gap was retired by the change.
- In: a listed gap that isn't in the living spec as written [NEEDS CLARIFICATION: what happens to a listed gap the living spec doesn't have? A) check reports it as an error from the spec stage, and archive refuses or B) archive skips it with a warning]
- In: which capabilities a change may retire gaps from [NEEDS CLARIFICATION: may a change retire a gap from a capability it doesn't touch with a requirement? A) yes, any capability, since a gap can be resolved by work recorded elsewhere or B) only the capabilities the change touches]
- Existing changes (project rule 5): a change without the list archives exactly as before; archived changes and their gaps are unaffected.
- Out: retiring the stale gaps themselves: the gaps 0005 left ("needs a baseline", once 0007 lands) and those 0002 and 0003 copied into every capability (a 0004 known gap) are retired by a change archived with a pinned tool that has this rule (project rule 7), not by this change.
- Out: editing or rewording a living gap; removing one by hand.
- Out: detecting that a gap is resolved; the change says so and the operator approves it.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->

## Amendments
<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:
- A1 2026-10-07: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
