<!-- Architect: how the change will be built. Every behavior mentioned here
must be a scenario in spec-delta.md; anything new goes back as a question. -->

## Approach
- **Ultra is a mark on two approval rows, nothing else in sdd.py.** `approve spec|plan --ultra` refuses a change with no exact "intent" row right after the branch's size and status checks, then runs the unmarked branch unchanged and writes the Gate cell "spec (ultra)" or "plan (ultra)"; "run in ultra" is read from those exact cells (trimmed), and the gate check maps them to "spec" and "plan". Rejected: a `mode: ultra` front-matter key (the spec defines ultra by the rows, and a key would be one more thing an agent hand-edits).
- **The operator-only gates refuse `--ultra` first**: one test in `cmd_approve`, right after `require_init()` and before the evidence check, for intent, results, amend, constitution and design. Rejected: a refusal inside each branch (N6 and N8 need it before the status and evidence errors).
- **A mini change run in ultra gains the standard results gate** through three small hooks: `cmd_advance` refuses `verified` from verifying, `cmd_approve results` lets it past the size check (then the standard checks, defect gate first), and `analyze()` requires a "results" row at verified. The blocked branch of `cmd_advance` comes first and is untouched, so a change blocked from verified returns as today (REQ-APR-007.B3).
- **The execution log is a file `new` writes and nothing reads.** A constant `EXECUTION_LOG_TEXT` (the header and separator rows only) is written into every new change folder, so no template file can be missing from an installed copy; it is not in `STANDARD_FILES`, so `change_text`, the lock, analyze and every gate never see it, and archive's folder move carries it. Rejected: adding it to `STANDARD_FILES` (it would enter the spec text, the hash and the size count).
- **The intent approval is a row plus a second fingerprint.** `approve intent` checks only the intent (its sections, the topics check, the Defect fields), writes an "intent" row and an `intent_hash` front-matter key, and leaves the status alone; `analyze()` compares `intent_hash` only while the change is open, so the spec lock takes over at the spec gate and the two errors never show together; `approve amend` gains an open-change path that relocks `intent_hash`. Rejected: setting `spec_hash` at the intent gate (the spec lock would then cover Requirements and Known gaps at draft, against REQ-APR-009.S1, and REQ-APR-008.S1 needs no `spec_hash`); rejected: a new `intent-approved` status (the spec keeps the status unchanged).
- **Everything else is method text** (project rule 1), with the agent rule as a template edit (`templates/agents-section.md`, REQ-ORC-014; `cmd_init` already replaces the marked block): a new `method/ultra.md` holds the ultra run, and SKILL.md, the phases, the roles and format.md point to it; the execution log entries, the replan rule and the per-analysis tier escalation are written once in SKILL.md and format.md and referred to elsewhere. Release 1.5.0 (rule 9).

## Components and interfaces
All in `skill/sdd/scripts/sdd.py` unless named otherwise.
- interface: approve --ultra
- interface: ultra approval rows
- interface: mini results gate in ultra
- interface: execution-log.md
- interface: AGENTS.md rule
- interface: approve intent
- interface: intent lock
- interface: approve amend on an open change
- **Constants:** `ULTRA_GATES = {"spec (ultra)": "spec", "plan (ultra)": "plan"}`, `OPERATOR_GATES = ("intent", "results", "amend", "constitution", "design")`, `EXECUTION_LOG = "execution-log.md"`, `INTENT_LOCK_ERROR` (the REQ-APR-009 text, starting with `LOCK_ERROR`).
- **`intent_hash(main: str) -> str`**: the fingerprint of the approved intent, read from the main file (where Intent, Defect, Scope, Topics and Terms live): Intent, Defect with its `Root cause:` field line dropped, Scope, then Topics and Terms each only when it holds text, comments stripped and whitespace normalized as `spec_hash` does (REQ-APR-009.N1-N3, N8, N9, B1, B2, B4).
- **`intent_problems(path, fm) -> (lines, error)`**: the REQ-APR-008 refusals, all printed, the first one raised, in this order: Intent with no text (`the Intent section is empty`), Scope with no text (`the Scope section is empty`), for a defect each empty `DEFECT_FIELDS` field but Root cause, or a missing Defect section (`the Defect section is incomplete`), for a feature or hardening change the errors `check_topics` gives on a scratch `Report` (`the interview is not covered`; its warnings dropped), then open-question markers (the NEEDS-CLARIFICATION form) counted in Intent and Scope only (`<n> open question(s) in the intent must be answered first`) (REQ-APR-008.N2-N5, S3, B1, B2).
- **`run_in_ultra(text) -> bool`**: true when `approvals(text)` holds a cell, trimmed, that is a key of `ULTRA_GATES` (REQ-APR-005, REQ-APR-007).
- **`analyze()` approval check** (around `recorded = approvals(text)`): `recorded` maps each marked cell to its gate; for a mini change with `run_in_ultra`, the required list is `REQUIRED_APPROVALS["mini"] + [("verified", "results")]`, so the standard error and the effective status of a blocked change apply as they do for standard (REQ-APR-005.S4, B1, B3; REQ-APR-006.N7; REQ-APR-007.N3, N8, B2).
- **`cmd_approve`**: the `--ultra` refusal for `OPERATOR_GATES` before the evidence check (REQ-APR-006, N9); in the spec and plan branches, right after their size and status checks, `if args.ultra and "intent" not in approvals(path.read_text())` raises the REQ-APR-005.N6 error (exact cell, so "Intent" doesn't count: B4; an unmarked approval never asks: B2); the spec and plan branches pass `"spec (ultra)"`/`"plan (ultra)"` to `append_approval` when `args.ultra` (REQ-APR-005); the results branch raises the mini error only when `not run_in_ultra(path.read_text())` (REQ-APR-007, REQ-DEF-007 [MODIFIED]).
- **`cmd_approve intent`** (new branch after `project.current`): status not draft or clarifying → the N6 error; an "intent" row already present → the N7 error; `intent_problems` → print its lines, raise `intent approval refused: <error>`; else `append_approval(path, "intent", evidence)`, set `intent_hash`, print `<id>: intent approved; the intent is locked (status stays '<status>')`. It runs no `analyze()`: requirements, a marker outside the intent and an unknown topic don't block it (REQ-APR-008).
- **`analyze()` intent lock**, after the spec lock: `effective in UNLOCKED_STATUSES and "intent" in recorded and fm.get("intent_hash") and intent_hash(path.read_text()) != fm["intent_hash"]` → `INTENT_LOCK_ERROR`. Every gate runs `analyze()`, so `approve spec` and `approve plan` refuse it (REQ-APR-009.N1-N4, N8, N9, B3). `next` shows it at draft as a check error (Known gaps), since its draft branches come before the `LOCK_ERROR` test.
- **`cmd_approve amend`**: when the status is draft or clarifying and the change holds an "intent" row, it compares `intent_hash` (`nothing to amend` when equal), requires `amendment_logged`, writes the new `intent_hash`, runs `analyze()` and restores the file when it fails, appends the "amend" row and prints `<id>: amendment approved; the intent is locked again (status stays '<status>')`; without an "intent" row an open change keeps today's AMENDABLE error (REQ-APR-009.S2, S3, N5-N7).
- **`cmd_advance`**: after the `size == "standard" and target == "verified"` branch, a branch for `status == "verifying" and target == "verified" and run_in_ultra(text)` raising the REQ-APR-007.N1 error, before `defect_gate` (REQ-APR-007.N1, REQ-DEF-007.N9).
- **Parser**: `approve` gains `--ultra` (`action="store_true"`) and the gate `intent`.
- **`cmd_new`**: writes `EXECUTION_LOG` from its template after the change's files, for both sizes and every type, and names it in the `created` line (REQ-ORC-013).
- **Templates:** `templates/agents-section.md` (REQ-ORC-014); the gate comments of `templates/mini-spec.md` and `templates/standard/proposal.md` name the intent gate and the ultra rows.

## Test strategy
- Integration through `sdd.main()` with `Repo` and `snapshot()`, as the existing classes: `UltraApproveTests` (REQ-APR-005, REQ-APR-006), `UltraResultsTests` (REQ-APR-007), new rows in `DefectBlockTests` (REQ-DEF-007.N8, N9), `ExecutionLogTests` (REQ-ORC-013), `AgentsRuleTests` (REQ-ORC-014), `IntentApproveTests` (REQ-APR-008) and `IntentLockTests` (REQ-APR-009); REQ-APR-005.N6, N7, B4 join `UltraApproveTests`, REQ-APR-006.N9 the operator-gate tests. "No file changed" and "byte-for-byte unchanged" compare snapshots.
- Fixtures: "covered topics" reuses `topics_table` and `covered_except` (TopicsBase); "the S1 change after its intent approval" comes from a real `approve intent`; "an intent row" for the ultra tests from a real `approve intent` where the change allows it, a written row otherwise. "Run in ultra" comes from a real `approve spec|plan --ultra` where the scenario allows, or a written row for the hand-edited cases (APR-005.B3, APR-006.N7); "verify-ready" mini and standard reuse `mini_verifying` and the standard verifying helpers of `DefectGateBase` and `NextTests`. "Created before this version" (ORC-013.B1) deletes the log of a new change. "Written by 1.4.0" (ORC-014.S2, N1) writes the 1.4.0 section text, copied into the test. No other test double: nothing outside the temporary repository is read.
- Existing tests: none reads the new-change output line or lists a new change's files exactly; `AGENTS.md` text is not asserted on "two failed fixes".
- Mutation check (rule 4): one `## Mutations` entry per new rule (the marked-row mapping, the operator-gate refusal, the ultra intent-row refusal, each intent refusal, the intent lock, the open-change amend path, the advance refusal, the results size check, the mini results requirement, the log write), run with the pinned `SDD mutate` (rule 7).
- Test command: `python3 -m tests.junit_run tests.test_sdd`
- Test one: `python3 -m tests.junit_run tests.test_sdd.{name}`
- Test component: `python3 -m tests.junit_run tests.test_sdd -k REQ_{prefix}_`
- Test report: `build/junit.xml`

## Method changes (design work, project rule 1)
- **`method/ultra.md` (new), the ultra run:**
  - *Starting.* The operator asks for ultra in any words (`/sdd ultra`, `/sdd <phase or idea> ultra mode`, "run this in ultra"); the word ultra marks the run and is not a phase, and the rest of the invocation is parsed as usual. The agent never suggests, offers or mentions ultra as an option. Any size, type and assurance level, critical included.
  - *The interview stays with the operator* (`method/interview.md`, unchanged), and ends with the operator's approval of the documented intent: the agent shows Intent, Scope, Topics and Terms (a defect's Defect section) and records `SDD approve intent --evidence "<the operator's words, where and when>"`. From then to the end of verification the agent runs every phase without the operator, `next` style: specify, clarify, design, tasks, analyze, implement, verify.
  - *The prime session is the orchestrator only* (operator: "the main session stays as orchestrator only"). In ultra every role runs as a background subagent; the prime session operates SDD, starts each subagent, reads its report, records the gates and the log, and stays free to talk with the operator while the work runs. Without subagents (Codex), ultra runs each role in turn in the session, as `next` does.
  - *Resuming.* The ultra request is the first execution-log entry of the run (Action "ultra requested", Result the operator's words); a session that takes up a change reads its execution log, and an "ultra requested" entry with no later end of the run means it continues in ultra, under the intent approval already recorded.
  - *Gates.* The intent approval is the tacit approval of every later step until verification is complete: the spec and plan approvals are recorded with `SDD approve spec|plan --ultra --evidence "<the intent row's evidence, quoted, where and when>"`; the ultra request itself is not their evidence, and sdd.py refuses `--ultra` without an "intent" row. A request made mid-change applies to the gates still ahead, once the intent is approved; an earlier unmarked gate stays as it is. A change already past clarifying with no "intent" row can't get one (REQ-APR-008): its remaining spec or plan gate stays the operator's.
  - *Questions and decisions.* The agent answers each Critic question with the Critic's recommended option, `- Answer: <option> — assumption (ultra: the recommended option)`; every answer and every other decision the agent takes during clarify is logged as a decision (Action "decision: …", Result the choice and why) and listed in the findings.
  - *Pauses* (the run stops, asks, and resumes in ultra after the operator's answer): an amendment or a constitution change after the intent approval should not happen, and if one is needed the process stops until the operator decides; a UI design approval (Article 3); a problem still unsolved after 5 analyses, each one re-thought in a different session (a fresh subagent), is a valid reason to stop. The agent never runs `defect decide`: open defects stay undecided and go into the findings. A change the run would make to the approved intent or scope is raised as a finding, not amended.
  - *Progress.* The operator can ask at any time for progress or for the decisions taken; the prime session answers by reading the execution log, without stopping the run.
  - *The end of verification*, whatever the verdict: the agent presents the findings (every assumption and decision, every workaround, every Verifier finding and gap, every open defect, every intent or scope change raised, every pause with the operator's answer; each with its ID, one line, and the proposed disposition), summarizes the process from the execution log, then goes through each Verifier finding with the operator. The operator's results approval (`SDD approve results`, the operator's words; a mini change run in ultra too) makes the change ready to archive and deploy. Ultra ends there: nothing is archived, merged, pushed or tagged before that approval.
- **`SKILL.md`:** section 1 says how an ultra request is recognized and points to `method/ultra.md`, and the approve row names `--ultra`; section 3 "Only the operator approves" names the intent approval and the ultra exception (spec and plan only, the intent approval as evidence); Orchestration says that in ultra the prime session only orchestrates and every role runs as a background subagent; "When something breaks" becomes stop, analyze, replan, execute, no blind retries and no brute force through a defect, every workaround reported in the findings, and after 5 analyses of the same problem, each in a fresh session or subagent, ask the operator for help (in ultra the run pauses until the operator can attend); a new rule "Keep the execution log"; section 4 "Escalation": after every failed analysis of a task the Implementer moves up one tier (`light → mid → strong`), then keeps analyzing on strong; the count runs across tiers, and the 5th failed analysis goes to the operator. Version 1.5.0.
- **Execution log** (`format.md`, a new "execution-log.md" section, and the files table), for audit: every step, action, decision, task, test and result, and defect is an entry; the agent mines it to answer the operator's questions on progress and decisions. One row per agent step, appended at the end of the table, written when the step ends: `Timestamp` (UTC, `YYYY-MM-DDTHH:MM:SSZ`), `Agent model` (the model ID the host reports), `Effort level` (the effort it ran at, or `default`), `Action` (the role, then the step: a phase run, a command, a decision and why, a test run, a plan, an approval recorded, a pause), `Result` (one line: the exit code, the red or green line, the verdict, the answer). Pipes escaped. In both modes. The prime model writes the entries for its own steps; each subagent appends its own before it reports back (one writer at a time). A change with no log (created before 1.5.0) gets the header when logging starts. SKILL.md section 3 and Orchestration point to it.
- **`format.md`:** also the "intent" and ultra Gate cells under Approvals, the intent lock, the ultra Answer form, and the tier line: "escalated after each failed analysis".
- **Phases:** `propose.md` and `quick.md` (the interview ends with `approve intent`; in ultra it starts the run); `next.md` (step 2: a phase that pauses or asks for help; step 4: in ultra, record the spec and plan gates with `--ultra`, stop at the results gate, or at a mini change's review gate, for the findings report); `approve.md` (the intent gate, the ultra rows and the operator-only gates); `clarify.md` (ultra answers); `tasks.md` (in ultra, the plan approval continues the run); `implement.md` (step 6: replan and escalation in place of "after two planned fixes"); `verify.md` (in ultra: no `advance verified` for a mini, the findings, the process summary and the walk through each Verifier finding); `amend.md` (an amendment at draft or clarifying after the intent approval; in ultra, pause); `archive.md` (in ultra, only after the results approval and the discussion).
- **Roles:** `implementer.md` (the replan rule, the escalation per failed analysis, log entries, in place of "two failed attempts" and "two planned fixes"); `planner.md` (the tier line); `overview.md` (the intent gate, ultra and the log in the lifecycle; "Asking questions" names the ultra answer).
- **Release:** README (status 1.5.0, the agent rule text, the escalation and stop lines, the roadmap row 0040 done (1.5.0), counts), `RELEASE_NOTES.md` 1.5.0. This repository's own `AGENTS.md` is refreshed with `init --force` once the pinned skill carries 1.5.0 (rule 7).

## Decisions settled without the operator
Edge cases the Architect raised, settled by the prime model under the operator's standing ruling (record out-of-scope edge cases as accepted):
- A hand-written "intent" row with no stored `intent_hash` never triggers the intent lock, as the spec lock behaves without `spec_hash`: the plain-text limit the operator already accepted ("we cannot do anything against tampering").
- A Scope holding only the template labels "- In:" and "- Out:" counts as text, read literally; the topics check still requires the scope topic, so an empty scope cannot pass in practice. The refusal reads `the Scope section is empty`.
- `approve intent` runs only its own checks (REQ-APR-008), not `analyze()`; a changed constitution or design drift is caught at the spec gate.
- A change past clarifying without an "intent" row cannot get one, so a switch to ultra mid-change leaves its remaining gates with the operator; this matches the operator's model, in which ultra starts with the intent approval.
- The amend message on an open change reads `amendment approved; the intent is locked again (status stays '<status>')`.

## Failure modes
- FM1 a marked row not counted as its gate → REQ-APR-005.S4, REQ-APR-005.B1
- FM2 `--ultra` skips a check of the unmarked approval → REQ-APR-005.N1, REQ-APR-005.N2, REQ-APR-005.N3, REQ-APR-005.N4, REQ-APR-005.N5
- FM3 the approval writes the unmarked row, both rows, or doesn't lock → REQ-APR-005.S1, REQ-APR-005.S2, REQ-APR-005.S3
- FM4 a case or spacing variant of the Gate cell read as marked → REQ-APR-005.B3
- FM5 an unmarked approval changes → REQ-APR-005.B2
- FM6 `--ultra` accepted on an operator-only gate → REQ-APR-006.N1, REQ-APR-006.N2, REQ-APR-006.N3, REQ-APR-006.N4, REQ-APR-006.N5
- FM7 the ultra refusal comes after the status or evidence error → REQ-APR-006.N6, REQ-APR-006.N8
- FM8 a hand-written "results (ultra)" row passes the results gate → REQ-APR-006.N7
- FM9 a mini change run in ultra reaches verified with `advance verified`, or shows a defect line first → REQ-APR-007.N1, REQ-DEF-007.N9
- FM10 its `approve results` refused as mini, or skipping a standard check → REQ-APR-007.S1, REQ-APR-007.N4, REQ-APR-007.N5, REQ-DEF-007.N8
- FM11 a mini change not run in ultra loses its single gate → REQ-APR-007.N7, REQ-APR-007.B1
- FM12 a standard change run in ultra gets the new error, or its results gate changes → REQ-APR-007.N9, REQ-APR-007.S3
- FM13 a hand-set verified mini change run in ultra passes check or archives → REQ-APR-007.N8, REQ-APR-007.N3, REQ-APR-007.N2
- FM14 a change blocked from verified can't return → REQ-APR-007.B3
- FM15 the results row required before verified → REQ-APR-007.B2
- FM16 archive refuses a mini change run in ultra after its results approval → REQ-APR-007.S2
- FM17 `new` omits the log for a size or type, or doesn't name it → REQ-ORC-013.S1, REQ-ORC-013.S2, REQ-ORC-013.S4
- FM18 the log is entered in the spec text: an entry breaks the lock or is checked → REQ-ORC-013.N1, REQ-ORC-013.N2
- FM19 a missing log fails a gate or is recreated → REQ-ORC-013.N3, REQ-ORC-013.B1
- FM20 archive drops or rewrites the log → REQ-ORC-013.S3
- FM21 a refused `new` leaves a log behind → REQ-ORC-013.N4
- FM22 init writes the old rule, or touches lines outside the section → REQ-ORC-014.S1, REQ-ORC-014.S2, REQ-ORC-014.B1
- FM23 init without `--force` writes → REQ-ORC-014.N1
- FM24 the amend count reads a marked row → N/A: amend approvals are never marked ultra
- FM25 `next-req` reads an ID written in an execution-log entry → N/A: accepted by the operator's standing ruling on reviewer edge cases; such an ID can only make next-req skip a number, never reuse one
- FM26 a mini change run in ultra, blocked from verified with no "results" row, returns with `advance verified` → REQ-APR-007.N10
- FM27 the ultra refusal in `cmd_advance` fires on a move from verifying other than to verified (the way back to implementing) → REQ-APR-007.B4
- FM28 `new` fails part-way because the log template is missing from an installed copy → N/A: the log is written from a constant, there is no template file to miss
- FM29 a session restarted before the first marked gate loses the ultra request → N/A: method text (rule 1): the request is the first execution-log entry and a resuming session reads the log (method/ultra.md, "Resuming")
- FM30 in ultra the agent approves the intent, amends the intent or scope, or decides a defect, in the operator's name → N/A: the plain-text limit of every approval row (Known gaps: sdd.py cannot tell who ran a command); method/ultra.md forbids these and the run pauses at an amendment
- FM31 a hand-written "results (ultra)" row passes a mini change run in ultra at verified → N/A: the row is not a key of ULTRA_GATES and the analyze check needs an exact "results" row (as REQ-APR-006.N7 shows for a standard change)
- FM32 `--ultra` accepted with no "intent" row, or with a case variant of it → REQ-APR-005.N6, REQ-APR-005.N7, REQ-APR-005.B4
- FM33 the unmarked spec gate starts asking for an "intent" row → REQ-APR-005.B2
- FM34 `--ultra` accepted on the intent gate → REQ-APR-006.N9
- FM35 approve intent records a row for an empty Intent, an uncovered interview, an open marker in the intent or an incomplete Defect → REQ-APR-008.N2, REQ-APR-008.N3, REQ-APR-008.N4, REQ-APR-008.N5
- FM36 approve intent writes a file without evidence, past clarifying, or a second time → REQ-APR-008.N1, REQ-APR-008.N6, REQ-APR-008.N7
- FM37 approve intent moves the status or sets spec_hash → REQ-APR-008.S1, REQ-APR-008.S4
- FM38 approve intent refused for something outside the intent (no requirements, a marker in spec-delta.md, an unknown topic, a defect's missing Topics, a mini change) → REQ-APR-008.S1, REQ-APR-008.B1, REQ-APR-008.B2, REQ-APR-008.S3, REQ-APR-008.S2
- FM39 an edit to the approved intent goes unreported, or a gate passes it → REQ-APR-009.N1, REQ-APR-009.N2, REQ-APR-009.N3, REQ-APR-009.N8, REQ-APR-009.N9, REQ-APR-009.N4
- FM40 the intent lock fires on edits outside the intent, on comments or wrapping, on Root cause, or after an exact undo → REQ-APR-009.S1, REQ-APR-009.B1, REQ-APR-009.B2, REQ-APR-009.B4
- FM41 both lock errors show after the spec gate → REQ-APR-009.B3
- FM42 approve amend on an open change refused, unlogged, with nothing changed, or without an "intent" row → REQ-APR-009.S2, REQ-APR-009.N5, REQ-APR-009.N6, REQ-APR-009.N7
- FM43 after an intent amendment the spec gate still refuses → REQ-APR-009.S3
- FM44 `intent_hash` or the "intent" row enters the spec text, the spec lock or the amend count → N/A: front matter is outside every section spec_hash reads, and amendment_logged counts exact "amend" cells only

## Contracts
### approve --ultra
- Input: `sdd.py approve <gate> --ultra --evidence "<text>"`; a flag, default off.
- Output (spec, plan): the unmarked gate's checks, output and moves, with the Gate cell `spec (ultra)` or `plan (ultra)`.
- Errors: for intent, results, amend, constitution, design, right after the init check: `the <gate> approval is the operator's own: it cannot be marked ultra`, exit 1, no file written. For spec and plan with no exact `intent` cell, right after the size and status checks: `an ultra approval needs the operator's intent approval first (sdd.py approve intent)`, exit 1, no file written. Otherwise the unmarked gate's errors, in its order.
### ultra approval rows
- Input: the first cell of each `## Approvals` row of the main file, trimmed. Exactly `spec (ultra)` or `plan (ultra)` is marked; any other spelling is an ordinary cell.
- Output: a marked cell counts as its gate in the approval check; a change with one is run in ultra.
### mini results gate in ultra
- `advance verified` on a mini change run in ultra at verifying: exit 1, `this change ran in ultra: the operator approves the results (sdd.py approve results)`, before the defect gate; from blocked, unchanged.
- `approve results` on it: the standard results branch (status, defect gate, verify check, verdict); on a mini change not run in ultra, `mini changes have no results gate: use sdd.py advance verified` as today.
- check at verified, or blocked from verified, with no `results` row: `status is '<status>' but no results approval is recorded in ## Approvals (only `sdd.py approve results` may pass that gate)`.
### execution-log.md
- Written by `new` in the change folder: `| Timestamp | Agent model | Effort level | Action | Result |`, then `| --- | --- | --- | --- | --- |`, nothing else. `created` line: standard `specs/changes/<id>/ (proposal.md, …, verification.md, execution-log.md)`, mini `specs/changes/<id>/ (spec.md, execution-log.md)`.
- Never read by check, analyze, the lock or a gate; carried by archive's folder move.
### AGENTS.md rule
- `templates/agents-section.md` holds the REQ-ORC-014 rule in place of the two-failed-fixes rule; init writes it between `<!-- sdd:begin -->` and `<!-- sdd:end -->`, or appends the section when the markers are missing, as today.
### approve intent
- Input: `sdd.py approve intent --evidence "<text>"` on the active change, any size and type.
- Output: one row `| intent | <date> | <evidence> |`, front matter `intent_hash: <12 hex>`, status unchanged, `<id>: intent approved; the intent is locked (status stays '<status>')`, exit 0.
- Errors (exit 1, no file changed): the missing-evidence error; `change is '<status>': intent approval applies to an open change (draft or clarifying)`; `the intent is already approved: change it through an amendment (sdd amend)`; after printing every problem found, `intent approval refused: ` + one of `the Intent section is empty`, `the Scope section is empty`, `the Defect section is incomplete`, `the interview is not covered`, `<n> open question(s) in the intent must be answered first`, the first in that order.
### intent lock
- Input: front matter `intent_hash`, an exact `intent` cell, the main file's Intent, Defect (no Root cause line), Scope, Topics, Terms; applies while the effective status is draft or clarifying.
- Output: check error `the spec changed since it was approved (the approved intent: Intent, Defect, Scope, Topics or Terms): log it under ## Amendments and get the operator's approval (sdd amend)`; none once the spec gate has locked the spec.
### approve amend on an open change
- Input: `sdd.py approve amend --evidence "<text>"` at draft or clarifying with an `intent` cell.
- Output: `intent_hash` rewritten, one "amend" row, status unchanged, `<id>: amendment approved; the intent is locked again (status stays '<status>')`.
- Errors: `nothing to amend: the spec hasn't changed since it was last approved`; the log-the-amendment error; `amendment refused: fix the check errors first (nothing was recorded)`; with no `intent` cell, today's `change is '<status>': amendments apply to an approved, unfinished change`.
