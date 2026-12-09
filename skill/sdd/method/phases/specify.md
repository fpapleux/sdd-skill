# Phase: `specify`

Write the requirements of the active change. Role: **Spec Author**
(`method/roles/spec-author.md`). Grammar: `method/format.md`.

1. The active change must be `draft` (or `clarifying`). If it isn't, say why
   (show `SDD status`) and stop. Specify starts only when the interview is
   covered: if `SDD next` lists `sdd propose: finish the interview
   (missing: …)`, ask the operator those topics first (`method/interview.md`)
   and record them in `## Topics`. If Intent or Scope is empty, write them
   first. Requirements and known gaps go in `spec.md`, at every size
   (Intent, Scope and Topics are in `proposal.md`).
2. Build the requirements from the interview: `outcome` and `scope` give the
   happy paths, `must-never` the failure scenarios, `unknowns` the open
   questions, and the conditional topics (data, systems, quality, risk,
   impact) the categories and constraints to cover. Use the terms of the
   change's Terms table and `specs/lexicon.md` as they are defined.
3. Write the requirements, with their scenarios and N/A lines, and the Known
   gaps list. Do the coverage walk from the role file for every requirement, at
   the change's assurance level.
4. Run `SDD check --stage spec` and fix every error. Read the warnings, and
   fix them unless you have a reason not to; if so, say it in the report.
5. Ask any open questions (substantive ones only, per `method/overview.md`
   "Asking questions", with options and your recommendation).
6. Report: the requirements as one line each, scenario counts (happy /
   negative / boundary), the N/A reasons, known gaps, and open questions.
   - `mini`: next is `sdd tasks`.
   - `standard`: next is `sdd clarify`, which is required at `internal` and
     above. Then comes **Gate: spec**: once the check is OK, the latest
     Critic round is complete and no questions are open, show the review
     digest and ask "Approve this spec?" Then **stop**. Approval locks the
     spec, and next comes `sdd design`.
