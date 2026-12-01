---
id: 0012-ui-standard
title: Ship a UI standard that every SDD user interface is built from
type: feature
size: standard
assurance: production
status: archived
capabilities: ui=UIK
created: 2026-11-30
spec_hash: 2818d3585c7c
---

# 0012-ui-standard — Ship a UI standard that every SDD user interface is built from

<!-- A standard change is this folder: proposal.md (this file), spec-delta.md,
design.md, tasks.md and verification.md. sdd.py reads them as one spec.
Gates: spec (locks Intent, Defect, Scope, Requirements, Known gaps) → plan → results. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->

Operators who use SDD to build a user interface keep fighting agents over
borders, padding, page widths and font sizes, and every agent designs a UI its
own way. The operator wants all UIs built the same way, from a library of
approved components that come pre-configured and look right out of the box.
The person using SDD should only have to state which components go where on
each screen, not design the interface.

A project still has its own look, for example an online store with its own
brand, and may change components for that project. That is the operator's
choice, made as a recorded decision the operator approves: an agent can
propose a design change but never make one silently.

The outcome: agents produce good UIs predictably, and every UI in a project
looks like the rest of it.

## Scope
- In:
  - **The UI standard, shipped with the skill.** The stack is the operator's
    choice: Next.js, Base UI, the shadcn `base-nova` style, the `mist` base
    color and lucide icons. It contains:
    - all shadcn components, pre-configured;
    - a layout layer (page, section, stack, grid) with named steps for page
      width, spacing and type;
    - page templates built from the layout layer;
    - the rules for building a UI, and lint rules that enforce them;
    - a catalog agents read: every component, layout piece and template, with
      when to use it and when not to.
  - **The rules.** Page and feature code has no `className` and no `style`.
    Layout comes only from the layout layer. Every page uses one template.
    There is one way each to build a form, ask for confirmation, give
    feedback and show a data table. Every data view has loading, empty and
    error states.
  - **Setting up a UI in a project.** SDD creates a Next.js app with the
    standard already in place.
  - **The project's design profile.** It holds:
    - the theme: colors, fonts, radius, borders, shadows, and the values
      behind the named steps;
    - the project's own components and variants;
    - the record of which stock components the project changed.
    The method guides the agent in turning the operator's design inputs
    (colors, fonts, logo, screenshots) into the theme. A project has one
    design profile.
  - **A design gate.** SDD shows a gallery of every component and template in
    the project's theme. The operator approves it, and SDD records what was
    approved.
  - **A drift check.** SDD reports any change to the standard's files, the
    theme or the project's components that the operator hasn't approved.
    Until the drift is approved or reverted, every gate of the project
    refuses.
  - **Design changes after the gate** go through a change in the project and
    a new design approval.
  - **Refreshing shadcn.** The SDD release process refreshes the shipped
    components from upstream shadcn and records the upstream commit. When a
    project takes a new SDD version, stock components it never changed
    update, and the ones it changed are flagged for the operator to review.
  - Projects without a UI keep working as they do today.
  - Changes existing behavior: approve without --evidence exited 2 (argument
    error) → exits 1 with "approval needs --evidence", for every gate.
  - Extends REQ-ORC-004: next treats design drift like a changed constitution,
    after it (REQ-UIK-003).
  - The init interview asks whether the project has a UI and, if so, sets it
    up (method text, design work under constitution rule 1).
- Out:
  - Finding and upgrading the UI of an existing project. Change 0018.
  - This repository's constitution. Project rules 1 and 2 are amended and
    re-approved before specify, outside this change.
  - Screen specs: a screen format in the spec that SDD checks against the
    catalog. Change 0013.
  - Frameworks other than Next.js. Change 0014.
  - Domain template packs, such as commerce pages. Change 0015. Until then a
    project adds its own templates to its design profile.
  - Visual or screenshot testing of screens. Change 0016.
  - Importing a design automatically from a design tool. Change 0017.
  - Pulling the latest shadcn when SDD is cloned. Decided against: the
    shipped components are a reviewed snapshot, so no change is recorded.

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

- The skill now ships TypeScript checked with Node: amend constitution rules 1 and 2 before specify, or inside this change? → Before specify (operator, 2026-11-30)
- What does unapproved design drift block in a project? → Every gate (operator, 2026-11-30)
- One design profile per project, or one per app? → One per project (operator, 2026-11-30)
- Does sdd.py install the UI app's packages? → No: it writes the files and prints the install command; it never installs packages (operator, 2026-11-30)
- Does a UI that was set up but never approved block the gates? → Yes: it counts as drift, so every gate refuses until the first design approval; approving the design and new still work (operator, 2026-11-30)
- What happens to a project file whose shipped file a new standard no longer has? → The update keeps it and lists it as removed upstream for a design change; it is not deleted (operator, 2026-11-30)
- What records that a project has a UI? → A set-up record separate from the design profile, so a deleted profile is reported missing and gates refuse; where it lives is design (operator, 2026-11-30)
- Does updating the UI refuse while the design has drift? → Yes, with the drift error, writing nothing (operator, 2026-11-30)
- Does an update need a new design approval before gates pass? → Yes, the update counts as drift until the design is approved again (operator, 2026-11-30)
- Does design drift refuse approve constitution? → No (operator, 2026-11-30)
- A new shipped file's path is taken by a project file? → Keep the project's file, update the rest, flag the clash (operator, 2026-11-30)

## Amendments
<!-- Spec changes after the spec gate, one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->
- A1 2026-12-01: the design's failure-mode review found spec gaps, decided by the operator → REQ-UIK-003 defines project components as every UI-folder file except pages, build output, lock, packages and OS/editor junk, reports an unreadable UI record or approvals file as drift, and next shows drift (N9, N10, N11, S4, B3); REQ-UIK-001 and REQ-UIK-005 are all or nothing (N10, N7); REQ-UIK-002.N5 refuses with rows but no UI record; REQ-UIK-004.N8 refuses on an unreadable record; REQ-UIK-005 doesn't re-add an approved deletion (S5) and treats same version with new content as an update (B5); Scope notes the --evidence exit-code change and the REQ-ORC-004 extension

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-11-30 | Operator said "Approve spec" in Claude Code chat, 2026-11-30, after the review digest; Critic rounds 1 and 2 closed |
| amend | 2026-12-01 | Operator said "Approve amendment" in Claude Code chat, 2026-12-01, after the before/after review of A1 |
| plan | 2026-12-01 | Operator said "Approve plan" in Claude Code chat, 2026-12-01, after the plan review digest (63 tasks, 74 scenarios) |
| results | 2026-12-01 | Operator said "Approve results" in Claude Code chat, 2026-12-01, after the round-2 Verifier verdict PASS (667 tests, 75 mutations caught; T62 replay mismatch accepted; F4 settled under REQ-UIK-003.N10) |
