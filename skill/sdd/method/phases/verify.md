# Phase: `verify`

Check the delivered work against the spec. Role: **Verifier**
(`method/roles/verifier.md`).

1. **Precondition.** The change is `implementing` with every task ticked, or
   already `verifying`. If tasks remain, say which, and point to
   `sdd implement`.
2. **Independence.** At `prototype` and `internal`, verifying in the same
   session is fine. At `production` and `critical`, the Verifier must not be
   the session that implemented. Where the host has subagents, spawn a
   **strong read-only subagent** as Verifier (SKILL.md, Orchestration); its
   record says `Verifier: subagent (strong)`. Without subagents (Codex),
   recommend that the operator run `verify` in a **fresh session** (new
   chat), which works because all state is in files; continue here only if
   they say so.
3. If the status is `implementing`, run `SDD advance verifying`.
4. Follow the Verifier checklist and write `## Verification`. Its first
   step runs the full suite with `SDD test full` and records the `result:`
   line.
5. **Gaps found:**
   - The behavior is specified but untested, weakly tested, or failing:
     append a new task for each (next free `T` number, same scenario ref), run
     `SDD advance implementing`, and report. Next: `sdd implement`.
   - The behavior exists but isn't in the spec (a spec gap): don't add it
     silently. Describe it to the operator and ask: **A)** amend now, or
     **B)** accept it as a known gap. The verdict stays GAPS until they
     answer. See the Verifier role.
6. **No gaps:**
   - `mini`: run `SDD advance verified`. Next: `sdd archive`.
   - `standard`: **Gate: results.** Show the verdict, the scenario matrix
     summary and any accepted findings, then ask "Approve these results?"
     Stop. The operator's approval is recorded with `SDD approve results`.
7. **In ultra:**
   - A gap of untested, weakly tested or failing behavior goes back to
     `implement` as in step 5, without the operator, and verify runs again.
     Each such loop is logged and becomes a finding; after 5 rounds that still end in a gap, the run pauses (`method/ultra.md`, "Pauses").
   - A spec gap is not asked mid-run: it waits, as a finding, for the
     discussion at the end.
   - Once no gap is left to fix by a task, the run ends
     (`method/ultra.md`, "The end of verification"), whatever the verdict.
     `advance verified` is not run (a `mini` change run in ultra refuses
     it). Present the findings report and the process summary from the
     execution log, then go through each Verifier finding with the
     operator. When a disposition amends the spec or adds tasks, or the
     verdict is GAPS, run `implement` and `verify` again until the Verifier
     writes PASS. Their results approval, `SDD approve results` at any size,
     ends the run. A `mini` change with no "plan (ultra)" row (asked into ultra after its plan gate) has no results gate: after the discussion, the operator's yes is recorded with `SDD advance verified`, and that ends the run.
