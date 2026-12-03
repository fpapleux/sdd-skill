<!-- sdd:begin -->
## Spec-driven development (SDD)

This repository uses SDD. Specs in `specs/` are the contract for behavior.

- Don't change behavior without an approved change in `specs/changes/`
  (status `planned` or later). Tiny fixes are the exception, but a behavior
  change still needs a failing test first.
- Tests name the scenario they prove, e.g. `test_REQ_CHK_007_N1_invalid_email`.
- Current behavior: `specs/capabilities/`. Project rules and assurance level:
  `specs/constitution.md`.
- When something breaks: stop, analyze, replan, execute. No blind retries and
  no brute force through a defect. After 5 analyses of the same problem, ask
  the operator for help. Report every workaround in the findings.
- Work on changes with the `sdd` skill: `/sdd` in Claude Code, `$sdd` in Codex.
<!-- sdd:end -->
