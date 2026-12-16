---
id: 0047-system-discovery
title: System discovery: a sister skill and a roadmap track for discovering what an existing system holds
type: feature
size: standard
assurance: production
status: draft
capabilities: 
created: 2026-12-16
---

# 0047-system-discovery — System discovery: a sister skill and a roadmap track for discovering what an existing system holds

<!-- Every change is this folder: proposal.md (this file), spec.md,
clarifications.md, design.md, tasks.md, verification.md and execution-log.md.
sdd.py reads them as one document.
Gates of a standard change: intent (optional, after the interview; locks Intent,
Defect, Scope, Topics, Terms) → spec (locks Intent, Defect, Scope, Requirements,
Known gaps, Topics, Terms) → plan → results. In ultra the spec and plan rows read
"spec (ultra)" and "plan (ultra)".
Gates of a mini change: intent (optional) → plan (locks the spec as well) →
verified with sdd.py advance verified. In ultra the plan row reads "plan (ultra)",
and the operator's results approval (sdd.py approve results) replaces advance
verified. -->

## Intent
<!-- Spec Author: why this change, for whom, and the outcome. Use the operator's
words. No technology choices. -->
Draft, from the operator's words (chat, 2026-12-16), before the proposal
interview; to evaluate further. Baselining (0025) records what existing code
does. System discovery is the wider job: "the analysis of the current state of
a system to document its contents, capabilities, assets and configurations in
order to build the knowledge required to operate and develop it further."
Decisions so far: call it system discovery; keep `baseline` as the command; give
it a roadmap track next to the SDD roadmap, so people can see which capability
is available now and when the next piece comes; consider a sister skill bundled
with SDD that focuses on discovery, so that in larger systems the agents that
discover are distinct from the agents that specify and build, with SDD as the
orchestrator.

## Scope
<!-- Draft, before the proposal interview. Discussed in chat on 2026-12-16, to
settle in the interview, possibly as several changes:

The 14 areas discovery could cover (status as of 1.8.3):
1. Behavior: features, flows, rules, APIs, commands, jobs, events, errors (built, as baseline requirements and scenarios)
2. Test evidence: scenario coverage, test types, failing or flaky tests, code coverage, test strength (partly built: coverage count, links, hold)
3. Gaps and risks: missing tests, unclear behavior, docs that disagree with code, single points of failure (partly built: findings report, known gaps)
4. Code structure: languages, frameworks, modules and their dependencies, entry points, dead code, hotspots
5. Domain and data: terms, entities, stores, schemas, migrations, data flows, sensitive data, retention
6. Interfaces and integrations: APIs offered, outside services called, webhooks, queues, file exchanges
7. Dependencies: libraries and versions, licenses, known vulnerabilities, end-of-life runtimes, SBOM
8. Configuration: environment variables, config files, feature flags, where secrets are referenced (never values), environment differences
9. Infrastructure and delivery: environments, hosting, infrastructure as code, containers, CI, release process
10. Operations: monitoring, logs, alerts, runbooks, backup and restore, incidents, service levels, cost
11. Security and compliance: sign-in and permissions, roles, exposed surface, encryption, audit logs, regulatory duties
12. UI: screens, navigation, components, design tokens, accessibility, languages
13. Measured qualities: response times, load limits, availability (needs a running system, read-only)
14. People and history: owners, teams, stakeholders, past decisions, docs, git history (partly built: stakeholder interviews)

For every area: each statement names its evidence and a confidence level; read-only;
scope by area, path or repository; re-runs report drift; results go to specs, lexicon,
constitution, findings and a new inventory; each gap ends in an operator decision.

When discovery runs: adoption (0000), catch-up after work outside SDD, before a large
change (its area only), on a schedule for drift, after an incident, before a handover,
audit, acquisition or migration.

Staging discussed: (1) a "System discovery" roadmap section in the README next to the
SDD roadmap, listing the 14 areas and their status; (2) a handoff format with its own
spec, and the sister skill with areas 4-9, read from the repository, which `baseline`
consumes; (3) areas 10-14, which need a running system or people. Both skills live in
this repository and share one version. -->
- In:
- Out:

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | | |
| outcome | | |
| users | | |
| today | | |
| scope | | |
| priority | | |
| must-never | | |
| unknowns | | |
| stakeholders | | |

<!-- Terms: when the change uses or defines domain terms, add a `## Terms`
section here holding this table, one row per term:
    | Term | Meaning | Source |
    | --- | --- | --- |
Each meaning comes from the domain sources named in the constitution, never
from general knowledge; Source names where it came from. Archive merges the
rows into specs/lexicon.md. Format: method/format.md. -->

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

- [NEEDS CLARIFICATION: is the sister skill one change, or the roadmap section first and the skill later?]
- [NEEDS CLARIFICATION: the sister skill's name; "Writ" and "Assay" were dropped because of existing projects]
- [NEEDS CLARIFICATION: the handoff format between discovery and baseline, and where its files live]

## Amendments
<!-- Spec changes after the spec gate (mini: the plan gate), one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
