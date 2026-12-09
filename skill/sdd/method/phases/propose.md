# Phase: `propose "<idea>"`

Start a change (`mini` or `standard`) step by step: the proposal interview,
then intent and scope. Role: **Spec Author** (`method/roles/spec-author.md`).

1. Do steps 1–3 of `method/phases/quick.md`: size, capability, `SDD new`.
   For a `standard` change, add `--size standard`. At either size, Intent,
   Scope and the interview then go in `proposal.md`. A capability is a unit of coherent
   functional purpose (for example checkout, catalog or accounts), small
   enough to test as one component; propose the ones the change needs, and
   the operator confirms them at the spec gate.
2. **Interview.** Run the proposal interview (`method/interview.md`) with
   the operator, at the depth for the change's size: every core topic, and
   each conditional topic an answer points to. Record it before writing
   Scope: the `## Topics` table, and a `## Terms` table when the change uses
   domain terms. A defect change uses its defect intake instead
   (`method/phases/bug.md`).
3. Write `## Intent` (a short paragraph) and `## Scope` (In / Out) from the
   answers. Use the operator's words, and make no technology choices.
4. Run `SDD check --stage spec`. Errors about requirements are expected at
   this point; fix every Topics and Terms error. `SDD next` lists
   `sdd propose: finish the interview (missing: …)` while a core topic is
   not covered.
5. **UI.** The UI standard is the default for every screen
   (`method/ui.md`). If the change adds or changes a screen and
   `SDD status` shows no `design:` line, set up the standard first: agree on
   a folder, run `SDD ui setup <folder>`, run the install command it prints
   (or ask the operator to), and follow `method/ui.md` to the design
   approval. Skip the set-up only when the constitution's `## UI` section
   reads `declined` (or the text output of `SDD status` shows
   `ui: declined in the constitution …`; never read it from
   `status --json`). Only the operator declines; never decline on your own.
   A change with no screen asks nothing about a UI.
   - If the project already has its own hand-made UI and no `design:` line,
     tell the operator the standard is the default and ask which to keep:
     set up the standard (the recommended choice), or record `declined`
     (`method/ui.md`). Upgrading
     such a UI is change 0018.

   If the project already has the UI standard, the change builds screens
   from the catalog (`method/ui.md`), and any change to the theme or
   components is a design change that ends with `SDD approve design`.
6. **Stakeholder round (optional).** When the `stakeholders` topic names
   someone and the operator wants their input, run the round before the
   intent approval (`method/stakeholders.md`): `SDD stakeholders interview`,
   the file emailed by the operator, each return loaded with
   `SDD stakeholders return <file>`, the round closed with
   `SDD stakeholders close --evidence "…"` when the operator says every
   return is in, and every point reconciled with the operator in the
   `## Stakeholder input` table. Never start one on your
   own. A change without a round goes straight to step 7.
7. **Intent approval.** Show the operator the documented intent: Intent,
   Scope, Topics and Terms, and the Stakeholder input table after a round
   (for a defect, the Defect section). Ask "Approve
   this intent?" and stop. On a clear yes, record it with
   `SDD approve intent --evidence "<the operator's words, where and when>"`;
   the status stays `draft` and the intent is locked. In a normal run the
   operator may go on without it. In ultra it is required, and it starts the
   run (`method/ultra.md`). After a stakeholder round it is required:
   `approve spec` (`approve plan` for a `mini`) refuses the change without
   it.
8. Report: the change ID, the intent in one sentence, the in/out list, the
   topics answered N/A with their reasons, the stakeholder round if there
   was one (who replied, who did not, the conflicts decided and the drift
   drafts created), and whether the intent is approved. Next: `sdd specify`; in ultra, the run continues on its own.
