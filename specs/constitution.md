---
assurance: production
approved: yes
fingerprint: 2403c37b2f5a
approved_level: production
---

# Constitution

Non-negotiable rules for this project. Every SDD phase checks against them.
The operator approves this file and every change to it.

## Vision
SDD's vision is to be a comprehensive AI Native software development skill
that takes a product owner from idea to deployment in one seamless
agent-executed process.

## Domain
Spec-driven software development with AI coding agents (Claude Code,
Codex): specs, approvals, test-first delivery and verification.
- Source: the SDD method files (`skill/sdd/method/`)
- Source: the design study (`sdd-skill-study.md`)
- Source: `specs/lexicon.md`

## Assurance level: `production`

External users or business data that must persist. The six core failure categories are covered, and review and verification are independent.

This is set once for the project. A single change may raise its own level
(for example, payment code inside an internal tool). Lowering it needs a
recorded operator waiver.

## Article 1 — Test-first

No production code without a failing test that names the scenario it proves
(e.g. `test_REQ_CHK_007_S1_guest_pays`). Every task records its failing (red)
run and its passing (green) run. At `prototype`, this applies to happy-path
scenarios.

## Article 2 — Negative coverage

Every requirement covers the failure categories its assurance level requires,
or records `N/A <category>: <reason>`. At `prototype`, every change keeps a
Known gaps list instead.

## Article 3 — The spec is the contract

Behavior changes only through an approved change in `specs/changes/`. If
implementation shows the spec is wrong or incomplete, work stops and the
operator decides.

## Project rules
<!-- Add project-specific rules here: stack, dependency policy, supported
platforms, naming. Keep this file under one page. -->

1. **What gets specified.** Requirements describe the observable behavior of
   `sdd.py`: CLI output, exit codes and the files it writes. Changes to
   `SKILL.md`, `method/` and `templates/` are design work, verified by review
   and a dogfood run until evals exist. So is the content of the UI standard
   (its components, layout, templates, rules, lint configuration, catalog and
   gallery), which is also verified by building and linting a sample app
   made from it.
2. **Stack.** `sdd.py` uses the Python 3.8+ standard library only, with no
   third-party dependencies. Test command: `python3 -m unittest tests.test_sdd`.
   The UI standard is TypeScript for Next.js, shipped as files that `sdd.py`
   copies; its dependencies are declared in the app it sets up. `sdd.py`
   never runs Node or installs packages. The standard's own checks (build
   and lint of the sample app) need Node and run before each release.
3. **Portability.** `SKILL.md` frontmatter is limited to name, description,
   license and metadata. No host-specific prompt preprocessing; all state in
   files; it must work in Claude Code and Codex.
4. **Mutation check.** Before merge, every new or changed `sdd.py` rule is
   broken on purpose once, and the test suite must catch it.
5. **Backward compatibility.** Specs written by earlier versions keep working.
   A change to the spec grammar states how existing specs are handled.
6. **Public repository hygiene.** No private hosts, IP addresses, personal
   names, local paths or internal process names in any committed file.
7. **Pinned tool.** The installed skill is a pinned checkout of `main`,
   separate from the development checkout. A change is never developed with
   the tool pointing at the code being changed.
8. **Delivery.** One PR per increment, from `v1` into `main`. The operator
   decides when to merge.
9. **Versioning.** `MAJOR.MINOR.BUILD`, recorded in `SKILL.md`
   (`metadata.version`).
   - A small functional change raises MINOR and resets BUILD to 0. Each
     MINOR is tagged on GitHub (`v<MAJOR>.<MINOR>.0`).
   - Every build raises BUILD, pushed or not. Every push raises it at
     least once, so no two pushes carry the same version.
   - MAJOR became 1 when v1 was complete.

   History: v0 = 0.1, and v1 increments 1–3 = 0.2–0.4. From 0.5.0 to
   1.1.0 every push raised MINOR. 1.2.0 is the first MINOR under this
   rule.

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| constitution | 2026-10-09 | Operator in Claude Code chat, 2026-10-09: "/sdd approve" (constitution at production with project rules 1–8 as proposed) |
| constitution (re-approval) | 2026-10-12 | Operator in Claude Code chat, 2026-10-12: "/sdd approve" (re-approval after adding project rule 9, versioning, in b90d74f) |
| constitution (re-approval) | 2026-11-30 | Operator in Claude Code chat, 2026-11-30: "Approve constitution" (after review of the amended rules 1 and 2 covering the UI standard) · fingerprint 39f43ebe6281 · level production |
| constitution (re-approval) | 2026-12-01 | Operator in Claude Code chat, 2026-12-01: "Approve constitution" (after review of amended rule 9, versioning: MINOR per small functional change, tagged on GitHub; BUILD on every build and at least once per push) · fingerprint 32bdb57b8844 · level production |
| constitution (re-approval) | 2026-12-02 | Operator in Claude Code chat, 2026-12-02: "Approve constitution" (after adding the Vision in the operator's words and the Domain with three sources, approved by the operator) · fingerprint 2403c37b2f5a · level production |
