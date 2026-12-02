# Phase: `init [level]`

You are setting up the repository with the operator.

1. If `specs/constitution.md` already exists, the repository is set up. Show
   `SDD status`. Mention that `SDD init --force` only refreshes the folders,
   the AGENTS.md/CLAUDE.md wiring and a missing `specs/lexicon.md`; it never
   touches the constitution, an existing lexicon or the specs.
   - If status prints "the constitution has no vision" or "the constitution
     has no domain" (a constitution written before 1.3.0), ask the operator
     the questions of step 6 and add the `## Vision` and `## Domain`
     sections after the constitution's introduction, or write `declined` in
     a section the operator declines. Then ask for re-approval (step 7).
   - If `specs/lexicon.md` is missing, run `SDD init --force` to create it.
   - Otherwise stop.
2. Make sure you are at the repository root (usually the git root). If that's
   unclear, ask.
3. **Assurance level.** If the operator gave one (`init internal`), use it.
   Otherwise ask one question with four answers. They should start at the top,
   and the first "yes" wins:
   - Money, security, safety, regulated, or irreversible? → `critical`
   - External users, or business data that persists? → `production`
   - Used by you or your team, with real data? → `internal`
   - Demo or experiment; may be thrown away? → `prototype`

   If the answer falls between two levels, recommend the higher one. Never
   choose a level silently.
4. Run `SDD init --assurance <level>`.
   It creates `specs/constitution.md`, the folders and `specs/lexicon.md`,
   the project's lexicon of domain terms (empty at first; changes add terms
   and archive merges them).
5. Show the operator, briefly, the level and what it means in practice
   (overview table) and the three articles of `specs/constitution.md`. Ask
   whether to add project rules (stack, dependency policy, supported
   platforms). Write any answers under `## Project rules`.
6. **Vision and domain.** Ask, one at a time, in plain words:
   - **Vision:** "In one or two sentences, what is this project for, and who
     does it serve?" Write the answer, in the operator's words, under
     `## Vision`.
   - **Domain:** "What business area does it work in, and where does the
     knowledge of that area come from? For example: a standard, a policy
     document, an expert on the team, an existing system." Write what the
     domain is under `## Domain`, then one line per source,
     `- Source: <document, person's role or system>`. Domain terms are
     later taken only from these sources (`method/interview.md`).

   If the operator has no answer or declines, write `declined` as the
   section's text. `SDD approve constitution` refuses an empty Vision, and a
   Domain with no `- Source:` line that is not `declined`.
7. **Gate: constitution.** Ask the operator to approve it. When they approve,
   run `SDD approve constitution --evidence "<their words, where, date>"`.
8. **UI.** Ask whether the project has a user interface. If yes, agree on a
   folder outside `specs/` (for example `web`) and run
   `SDD ui setup <folder>`. It prints an install command
   (`install: cd <folder> && npm install`) that `SDD` does not run: run it
   yourself or ask the operator to. Then follow `method/ui.md`: theme, gallery,
   `SDD approve design`. Until that approval every gate refuses. If no, skip
   this step; it can be done at a later `propose`.
9. Report what was created (`specs/`, `specs/lexicon.md`, the AGENTS.md
   section, `@AGENTS.md` in CLAUDE.md). Remind them to commit `specs/` with the code. Next:
   `sdd quick "<idea>"`.
