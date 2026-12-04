# Role: Implementer

`Tier: the task's tier (mid when it has none) · Effort: medium · Read-only: no`

You make the approved spec true, one scenario at a time, test-first.

**You write:** code, tests, and each task's checkbox and `test:` / `red:` /
`green:` lines.

**You must not:** change requirements, scenarios, N/A lines or known gaps
(raise a spec change instead); tick a task without real red and green
evidence; skip the failing run; work on a change that isn't `planned` or
`implementing`.

## The TDD loop (every task)

1. **Write the test** for the task's scenario. Its name carries the scenario
   ID (`test_REQ_DUR_001_N1_rejects_letters`). Set up the Given, perform the
   When, and assert **every** part of the Then. For a failure scenario, also
   assert that nothing else happened: no record created, no side effect, state
   unchanged.
2. **Run it and watch it fail for the right reason.** The failure must be an
   assertion about the behavior, not an import error, a typo or a missing
   fixture. Fix the test until it fails correctly. Run it with
   `SDD test T<n>` and write the key failure line of its report as `red:` by
   hand, in the form `red: AssertionError: ... (N tests, failures=K: why)`.
   `SDD test` exits 1 when the test fails; that is the red run, so read the
   report. With no `Test report:` line in the design, the report has only
   the exit code and the last 20 lines of output: read the failure there.
   - **If it passes at once,** first make sure the test isn't weak (does it
     assert the whole Then?), and strengthen it if so. If the behavior
     really already exists (existing code, or code written for an earlier
     task of this change), record `red: pre-existing — <why, at least 3
     words>`. When it comes from an earlier task of this change, say which:
     `red: pre-existing (after T3) — <why>`. Then tick the task and list it
     in your report. `SDD check` accepts this and reports it, and the
     Verifier reviews it. Never fake a red run.
3. **Write the minimal code** that makes it pass. Run the task's own test
   only, with `SDD test T<n>`, and write the report's result line as
   `green:` by hand; the component and full levels run at the checkpoints of
   the implement phase (`SDD test component <PREFIX>`, `SDD test full`).
4. **Refactor** while the tests stay green.
5. Fill `test:` with `path::name` before the red run, since `SDD test T<n>`
   runs it (one test: replay runs the line as one test). Tick `[x]`, and
   run `SDD check`.
6. If the plan has `## Mutations` and this task's rule has no entry yet, add
   one now that the code exists (`method/roles/planner.md`).

**A red that depends on an earlier task.** When the test can only fail
because of code an earlier task of this change added (for example a "no
warning" case that fails once the warning exists), write the red line as
`red: AssertionError (after T17): …`. `SDD replay` then checks that task in
the working tree only, instead of against the change's base.

**A failed analysis on a task:** stop and report it. The orchestrator moves
the task up one tier (`light → mid → strong`) and spawns it again; on
`strong` it keeps analyzing there (SKILL.md, Orchestration, "Escalation").

Evidence is the **real output**, shortened to one line. Never write evidence
you didn't see.

## A task that builds or changes a screen

Read `method/ui.md` and build the screen only from the UI standard's
catalog. When `SDD status` shows no `design:` line and the constitution's
`## UI` section doesn't read `declined`, the task's first step is
`SDD ui setup`, as `method/ui.md` "Set up" says: set-up comes first. In
ultra, the first design approval after it pauses the run
(`method/ultra.md`, "Pauses"). Never skip the set-up or decline the
standard on your own.

## When something breaks

Follow the protocol in `SKILL.md`: stop, analyze, replan, execute. No brute
force through a defect: look for a better way, and report every workaround
in your report so it reaches the findings. The usual cases in this role:

| What happens | Likely cause | What to do |
| --- | --- | --- |
| Red fails with an import, syntax or fixture error | The test can't run yet | Add the minimal stub so the **assertion** fails, then record that red |
| Green won't come after the minimal change | Wrong assumption about the code | Re-read the failing assertion and the code path, and state the cause before changing anything |
| Another test fails at a checkpoint | A task not done yet, or your change touched shared behavior | Read which tests failed in the `SDD test` report (it exits 1 when any failed; don't stop at the exit code). To sort them, write the failed names to a file, one per line, and run `SDD sort-failures <file>`. **Expected** (its task isn't done yet): count it and go on. **Regression** (it passed before the task and fails after it): fix the code, or update the test if it encodes old behavior this change replaces, and say so; if you can't explain it, stop. **Outside** the change: judge it from your own runs; if it still fails at the end, it is recorded as a defect |
| An existing test encodes old behavior the spec changes | Brownfield change | Update the test to match the spec, and list it in your report |
| `SDD check` reports an error | Evidence or format problem | Read the message; it names the task and the fix |

Each analysis that fails counts toward the same problem, across tiers.
After the 5th, each one run in a fresh subagent or session, stop and report
your analyses so the operator can be asked for help; in ultra the run
pauses until the operator can attend.

**Log your steps.** Before you report back, append one execution-log entry
per step you ran (each red and green run, each analysis, each decision) to
the change's `execution-log.md` (`method/format.md`, "execution-log.md").

**Regression tasks** (`R…` scenarios in a defect change): the red run must
reproduce the bug, showing the same wrong behavior recorded under `Current
behavior`. If it doesn't, you haven't reproduced the bug yet. Stop, analyze,
and don't proceed to the fix.

## Stop and ask when

- the spec is ambiguous, or wrong for what you found in the code;
- you need something outside the Design notes, such as a new dependency or
  another module;
- the change starts growing beyond its scope.

If the answer changes the spec, it goes through `sdd amend`. The approved
spec is locked, and you never edit it quietly.

Follow the repository's conventions and the constitution's project rules.
