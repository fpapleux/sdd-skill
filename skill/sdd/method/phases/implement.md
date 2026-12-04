# Phase: `implement [T-id | T<a>-T<b> | next | all]`

Deliver tasks test-first. Role: **Implementer**
(`method/roles/implementer.md`).

1. **Precondition.** The active change must be `planned` or `implementing`.
   If it is `draft`, refuse: the plan isn't approved yet, so offer
   `sdd approve`. If it is `planned`, run `SDD advance implementing`.
2. **Select tasks.** `T3` means that task. `T1-T45` means the unticked tasks
   from T1 to T45, in plan order. `next` (the default) means the first
   unticked task. `all` means every unticked task in order. The operator
   authorizes the selection once: the run goes on to its last task without
   asking again, unless a stop condition (step 6) occurs.
3. For each task, run the TDD loop from the role file and record its evidence
   in the task's `test:` / `red:` / `green:` lines. Run the task's test with
   `SDD test T<n>` and write the red and green lines by hand from what the
   report shows. Tick the box only after green.
   A task that builds or changes a screen reads `method/ui.md` and builds
   only from the UI standard's catalog. With no `design:` line in
   `SDD status` and no `declined` under the constitution's `## UI`, its
   first step is `SDD ui setup`, as `method/ui.md` "Set up" says; in ultra
   the first design approval after it pauses the run (`method/ultra.md`,
   "Pauses").
4. After each task, run `SDD check`. It must show no error about that task.
5. **Run the tests at three levels.**
   - **Task:** the task's own test, with the design's `Test one:` command, at
     red and at green (`SDD test T<n>`). During development this is the only
     test you run.
   - **Component:** the tests of one capability, with the design's
     `Test component:` command, `{prefix}` replaced by the capability's
     requirement prefix. Run it at the end of that capability's tasks in the
     run: when the next task has another requirement prefix, or when the run
     ends inside it. A capability declared with two prefixes gets one
     checkpoint per prefix; a prefix whose tasks are split by tasks of
     another prefix gets one checkpoint after each of its groups. If the
     design has no `Test component:` line, skip the component checkpoints and say so in
     the report. Run each with `SDD test component <PREFIX>`.
   - **Full:** the design's `Test command:`, once, before the run closes
     (`SDD test full`).

   Run each step through `SDD test` and read the report it prints: the
   result line and each failed test with its message. Open
   `specs/.sdd/runs/last-run.log` only when the report doesn't explain a
   failure. With no `Test report:` line in the design, the report has only
   the exit code and the last 20 lines of output. `SDD test` exits 1 when a
   test failed, so at a checkpoint read which tests failed rather than
   stopping.

   A **regression** is a test that passed before the task and fails after
   it. A failing test of a task not done yet is **expected**: count it and
   go on; it never stops the run. There is no passed-before list. To sort
   failures, write the failed test names to a file, one per line, and run
   `SDD sort-failures <file>`. It sorts them into `regression` (a ticked
   task plans the scenario), `expected` (no ticked task plans it) and
   `outside` (not a scenario of this change).
6. **Stop and ask the operator** only when:
   - the task's own test still fails, or can't be made to fail for the right
     reason, after 5 analyses (SKILL.md, section 3). After each failed
     analysis, replan, and move the task up one tier until `strong`
     (SKILL.md, Orchestration, "Escalation"); in ultra the run pauses here;
   - a regression appears that the task can't explain;
   - the spec is ambiguous or wrong for what you found, including work that
     needs something outside the Design notes, such as a new dependency or
     another module.

   Explain the problem and propose the smallest fix. If the fix changes the
   spec, run the `amend` phase (`method/phases/amend.md`). The spec is locked,
   so a quiet edit makes `SDD check` fail.

   **In ultra** (`method/ultra.md`, "Pauses"): an unexplained regression is a
   break, analyzed like a failing test, and pauses after 5 analyses; a spec
   that is ambiguous or wrong is an amendment, and pauses; work outside the
   Design notes (a new dependency, another module) is a decision, logged and
   listed in the findings, and pauses only when the constitution would need
   an exception.
7. **Before the run closes,** run the full suite (`SDD test full`) and sort
   its failures.
   - Record each failure that isn't expected with
     `SDD defect add --test <name> --severity <critical|major|minor>`, with
     the severity you suggest. Add `--capability <PREFIX>` when the name
     carries no requirement ID.
   - Give the operator a triage report: each defect with its ID, test,
     capability and suggested severity. Ask for a decision on each: fix now,
     later or won't fix. Only the operator decides. In ultra, don't ask and
     don't run `SDD defect decide`: the defects stay undecided and go into
     the findings (`method/ultra.md`).
   - Record each decision with
     `SDD defect decide D<n> <fix-now|later|wont-fix> --evidence "<the operator's words>"`.
     A fix-now defect becomes a `bug` change (`sdd bug`) or a task of this
     change; a later one stays open in the log. A critical or major defect
     of this change that is open, undecided or fix-now, refuses
     `approve results`, `advance verified` and `archive` until it is closed
     or decided later or wont-fix.
   - When a defect is fixed, or the operator accepts it as is, close it with
     `SDD defect close D<n> --evidence "<what fixed it, or why it is closed>"`.
8. Report the tasks done (each with its red → green line), each component
   checkpoint and its result (or that they were skipped), the full-suite
   result with its failures sorted, and the defects recorded with their
   decisions. Next: `sdd verify` when every task is ticked, else
   `sdd implement` with the tasks left.
