<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the spec gate of a standard change at internal and above,
and before the plan gate of a mini change at production and above. -->

## Clarifications

### Round 1 — 2026-12-10 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-009 | issues | F1, F2. Setup otherwise follows REQ-UIK-001, including atomic failure. |
| REQ-UIK-010 | issues | F1. The update, clash, missing-file and no-op cases agree with REQ-UIK-005. |

- F1 [coverage] REQ-UIK-009, REQ-UIK-010: An option omitted from both the shipped index and manifest would pass their consistency checks. The review baseline and UI design acceptance sit outside the sections SDD locks. Bind the reviewed option and block inventory and the design acceptance to approved Scope, then compare that baseline with the installed catalog, block files and runnable gallery examples during release verification. This checks all options across nine sections even when several reference routes use one composition. → fixed: Scope contains the three catalog snapshots and the design acceptance, including verification against the baseline for each composition and required block.
- F2 [ambiguity] REQ-UIK-009: N1 calls Product List Table a composition file. The inventory defines Product List Table as a block used by the Thumbnail table composition. Name the missing block or name its containing composition consistently. → fixed: N1 names a missing Product List Table block file, as in REQ-UIK-010.

The proposal settles the remaining choices. Ecommerce comes first, all nine sections ship, and project fields and actions occupy the chosen composition's allowed slots. The migration dogfood starts from an older approved SDD UI and preserves the migrated screen's data and actions. Detailed interaction contracts are design work under constitution rule 1. No operator question.

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (substantive only, any number): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->
