# Phase: `quick "<idea>"`

A whole `mini` change in one pass, ending at the single gate. Roles: **Spec
Author** (`method/roles/spec-author.md`), then **Planner**
(`method/roles/planner.md`).

1. **Size.** Apply the size ladder from the overview.
   - `inline`: say so, and do it directly, test-first if behavior changes. No
     spec files.
   - `standard`: `quick` is for `mini`. Say so, and continue with the
     `standard` path: `propose` → `specify`. Alternatively, offer a split
     into `mini` changes if the parts are truly independent.
2. **Capability.** Look in `specs/capabilities/` for the capability this
   belongs to, and reuse its `name=PREFIX`. Otherwise choose a short name and a
   2–6 letter prefix.
3. Run `SDD new <slug> --title "<title>" --capability <name>=<PREFIX>`. Add
   `--type defect` for a bug fix. If the change touches something more
   sensitive than the project level (money, auth, data deletion), propose
   raising it with `--assurance <level>`.
4. **As Spec Author:** run the proposal interview (`method/interview.md`)
   at `mini` depth: every core topic in a line or two, conditional topics
   only when one clearly applies. Record the `## Topics` table (and
   `## Terms` when the change uses domain terms) in `proposal.md`. A defect
   change uses its defect intake instead (`method/phases/bug.md`). Then
   write Intent and Scope (`proposal.md`), and Requirements (scenarios, N/A
   lines) and Known gaps (`spec.md`). Write `[NEEDS CLARIFICATION: …]` for anything that is a
   product decision you can't settle from the request or the code.
5. Run `SDD check --stage spec` and fix every error. An uncovered topic goes
   back to the operator as an interview question, not a guess. When the
   `stakeholders` topic names someone and the operator wants their input,
   run the stakeholder round first (`method/stakeholders.md`). A `mini`
   change already holds its Requirements and Known gaps from step 4: after
   the reconciliation, update them to the reconciled Intent and Scope (a
   merged or decided point becomes a requirement or a scenario, a drift
   point stays out) and run `SDD check --stage spec` again. Then ask for
   the intent approval as in `method/phases/propose.md` step 7
   (`SDD approve intent`). In ultra it is required and starts the run: steps
   6 to 9 then follow `method/ultra.md` (questions answered with the
   recommended option, the plan approval recorded with `--ultra`).
6. **Open questions:** ask them now, before planning, because answers change
   the plan. Ask the substantive ones (`method/overview.md`, "Asking
   questions"), each with options and your recommendation. Fold the answers
   in, remove the markers, and log them under
   `## Open questions`. Re-run `SDD check --stage spec`.
7. **As Planner:** write the Design notes (including the real test command)
   in `design.md` and the Tasks in `tasks.md`.
8. Run `SDD check` until it reports `result: OK`. At `production` and above,
   a Critic round is required before the gate: run `sdd clarify` now, in a
   fresh session.
9. **Gate: plan.** Show the review digest (overview, "Reporting") and ask:
   "Approve this spec and plan?" Then **stop**. Don't write tests or code in
   this turn.
