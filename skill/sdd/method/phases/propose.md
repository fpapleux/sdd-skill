# Phase: `propose "<idea>"`

Start a change (`mini` or `standard`) step by step: the proposal interview,
then intent and scope. Role: **Spec Author** (`method/roles/spec-author.md`).

1. Do steps 1–3 of `method/phases/quick.md`: size, capability, `SDD new`.
   For a `standard` change, add `--size standard`. Intent, Scope and the
   interview then go in `proposal.md`. A capability is a unit of coherent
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
5. **UI.** If the change adds screens and `SDD status` shows no `design:`
   line, ask whether the project should have a UI. If yes, run
   `SDD ui setup <folder>`, run the install command it prints (or ask the
   operator to), and follow `method/ui.md`. If the project already has a UI,
   the change builds screens from the catalog (`method/ui.md`), and any change
   to the theme or components is a design change that ends with
   `SDD approve design`.
6. **Intent approval.** Show the operator the documented intent: Intent,
   Scope, Topics and Terms (for a defect, the Defect section). Ask "Approve
   this intent?" and stop. On a clear yes, record it with
   `SDD approve intent --evidence "<the operator's words, where and when>"`;
   the status stays `draft` and the intent is locked. In a normal run the
   operator may go on without it. In ultra it is required, and it starts the
   run (`method/ultra.md`).
7. Report: the change ID, the intent in one sentence, the in/out list, the
   topics answered N/A with their reasons, and whether the intent is
   approved. Next: `sdd specify`; in ultra, the run continues on its own.
