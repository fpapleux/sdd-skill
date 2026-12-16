# Remote workers: the whole solution, before the split

A working document for solutioning remote workers as a whole, as the operator
asked (chat, 2026-12-07): "We will split it but we need to keep solutioning
it as a whole first because we will uncover more things." It is not a spec.
Once the whole is settled, it is split into changes, each going through SDD
on its own. This repository is public: nothing here names an employer, a
client or an internal environment.

## Goal

Manage codebases of the size "we used to send 100 developers at" without one
machine's compute and memory being the limit. The orchestrator sends each
subagent's task to a worker in a separate environment and waits for the
result.

## The pieces

| # | Piece | What it does | Status |
| --- | --- | --- | --- |
| P1 | Configuration | The constitution names the worker target. None is the default: local subagents, as today. | proposed |
| P2 | Dispatcher | `dispatch`, `status` and `result` calls the orchestrator uses like a background subagent. One implementation per target. | proposed |
| P3 | Worker image | The project's toolchain, the Claude CLI and a pinned SDD skill. Clones, works on its own branch, pushes, reports. | proposed |
| P4 | Transport | Plain git: one clone and one branch per worker. The orchestrator merges. | proposed |
| P5 | Repository host adapter | Pull requests and merges behind one interface: GitHub (`gh`), Azure DevOps (`az repos`), others later. | proposed |
| P6 | Guardrail layers | Enterprise (image, managed settings, network policy), project (constitution, AGENTS.md, project settings), change (the brief and the change's files). A lower level may tighten, never loosen. | proposed |
| P7 | Central verification | The orchestrator re-runs replay and the full suite after each merge; a worker's evidence counts once reproduced. | proposed |
| P8 | Observability | Cluster (job state, logs, resources), agent (OpenTelemetry: tokens, cost, tool calls), SDD (execution-log entries from each report, merged in order). | proposed |
| P9 | Orchestrator in a container | The prime session runs on the cluster; the operator connects to it remotely. The laptop only holds the conversation. | proposed |
| P10 | Parallel scheduling | Tasks state their files and dependencies; the dispatcher runs together only tasks whose files don't overlap. | proposed |

## One task, end to end

1. The orchestrator picks the next task the plan allows (P10).
2. It dispatches the task brief with the base commit (P2).
3. A worker starts from the image (P3), with the enterprise layer applied and
   the project and change layers from its clone (P6).
4. It works test-first on its own branch, pushes it (P4) and returns its
   report, with its execution-log entries (P8).
5. The orchestrator merges the branch (P5), re-runs the checks (P7) and
   appends the log entries.
6. A merge conflict sends the task back with the new base commit.

## Decisions so far

- D1 Remote workers are optional; with no configuration SDD works as today.
- D2 Git is the only channel for work; no shared disk between workers.
- D3 Approvals and the conversation with the operator stay with the
  orchestrator; a worker never approves.
- D4 SDD itself uses plain git; anything host-specific goes behind P5.
- D5 The enterprise guardrail level wins over project and change levels.
- D6 Delivery order: workers (one at a time), guardrails, observability,
  orchestrator in a container and the host adapter. Parallel runs after.
- D7 The agent runtime is not fixed, for the workers or the orchestrator.
  SDD already runs on Claude Code and on Codex; a worker or orchestrator can
  equally be an agent on an agent platform (for example kagent) using a
  Claude model. What matters is how the agent is tasked and equipped: it
  reads the SDD skill files, has a shell and file tools (built in, or
  through MCP tool servers), git, the project's toolchain, and its own
  workspace for the task. (Operator, chat, 2026-12-07.)
- D8 The brief tells the agent how to start and finish a task: start in a
  new folder with a fresh clone at the base commit, and finish by
  committing, pushing the task's branch, deleting the folder and clearing
  its memory of the task (the conversation, and any session or long-term
  memory the platform keeps). A long-running agent can then take task after
  task without one task seeing another's files or context. Nothing needed
  is lost: SDD's files are the memory, so everything the next step needs
  is in the pushed branch and the report. Because a crashed task never reaches its cleanup, the
  agent also deletes any task folder left behind before it starts, and
  runs one task at a time unless each task has its own folder.
  (Operator, chat, 2026-12-07.)

## Candidate platforms

To check against the current releases before any is chosen.

- **Plain Kubernetes Jobs.** One short-lived container per task; the
  baseline the pieces above assume.
- **kagent** (CNCF). Agents declared as Kubernetes resources, with tools
  through MCP, agent-to-agent messaging (A2A) and OpenTelemetry tracing.
  Could host the workers and the orchestrator (D7). A kagent agent is a
  long-running service; D8 gives each task a fresh workspace and branch.
- **Kubernetes agent-sandbox** (kubernetes-sigs). Isolated, short-lived
  environments per agent task from a template, with warm pools. A
  candidate for the per-task workspace, alone or under kagent.
- **Argo Workflows.** Running tasks in dependency order (P10).

## Still to uncover

Grouped by piece. Each becomes a question for the operator, a decision
here, or a known gap of one of the changes.

- **Identity and access (P3, P5, P6).** Whose identity does a worker push
  with: one service identity, or one per operator? Can a worker push only
  to its own branch?
- **Secrets (P3, P6).** Where the Claude API key and repository credentials
  live, how they rotate, and whether each change gets its own key for cost
  tracking.
- **The operator's connection (P9).** How the operator reaches an
  orchestrator in a container, how approvals reach it, and what happens to a
  run when the operator is away for days.
- **Long-running state (P9).** The orchestrator's session memory beyond the
  files: what is lost on a restart, and whether SDD's "files are the memory"
  rule is enough.
- **Scheduling (P10).** Who declares a task's files: the Planner by guess,
  or measured from a first run? What happens when a task touches a file it
  did not declare?
- **Merging at scale (P4, P7).** With many branches, the order of merges,
  how often the full suite runs, and what a failing suite after a merge
  rolls back.
- **Cost (P2, P8).** Budgets per change and per day, who sets them, and what
  stops when one is reached.
- **Test environments.** Tasks whose tests need a database or a service:
  does each worker get its own, and who provides it?
- **Image life cycle (P3).** Who builds the image, how a new SDD version or
  toolchain reaches it, and how a change pins the image it was verified
  with.
- **Several orchestrators (P9).** Two changes run by two orchestrators on
  one repository: the one-writer rule across them.
- **Failure and retry (P2).** A worker that dies mid-task, a cluster that is
  full, a push that fails: who notices, and what is retried.
- **Data boundaries (P6).** Which code and data may leave the repository
  for the Claude API, and whether that differs per project.
