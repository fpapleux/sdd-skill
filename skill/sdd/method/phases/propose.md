# Phase: `propose "<idea>"`

Start a change (`mini` or `standard`) step by step: intent and scope only. Role: **Spec
Author** (`method/roles/spec-author.md`).

1. Do steps 1–3 of `method/phases/quick.md`: size, capability, `SDD new`.
   For a `standard` change, add `--size standard`. Intent and Scope then go
   in `proposal.md`. A capability is a unit of coherent functional purpose
   (for example checkout, catalog or accounts), small enough to test as one
   component; propose the ones the change needs, and the operator confirms
   them at the spec gate.
2. Write `## Intent` and `## Scope` (In / Out). Use the operator's words, and
   make no technology choices.
3. If the scope is ambiguous, ask up to 3 questions now.
4. **UI.** If the change adds screens and `SDD status` shows no `design:`
   line, ask whether the project should have a UI. If yes, run
   `SDD ui setup <folder>`, run the install command it prints (or ask the
   operator to), and follow `method/ui.md`. If the project already has a UI,
   the change builds screens from the catalog (`method/ui.md`), and any change
   to the theme or components is a design change that ends with
   `SDD approve design`.
5. Report: the change ID, the intent in one sentence, and the in/out list.
   Next: `sdd specify`.
