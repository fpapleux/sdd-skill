---
id: 0048-resilience-by-assurance
title: Make resilience explicit at each assurance level
type: feature
size: standard
assurance: production
status: archived
capabilities: resilience=RES
created: 2026-12-16
spec_hash: 3f5a083f2402
---

# 0048-resilience-by-assurance — Make resilience explicit at each assurance level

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

Target release **SDD 1.8.4 — Resilience**, as directed by the operator.
Proposal interview complete. Ready for specification.

Make resilience explicit from the proposal interview through verification.
Every proposal for a new system or executable explores what can disrupt it,
including interruption and restart. The effective assurance level sets the
depth of the review and evidence. The product owner and relevant stakeholders
describe what they need to happen when their work is interrupted, in their own
words. Specification and clarification turn those expectations into behavior
the verifier can check. Architecture decides how to deliver it.

## Scope
- In:
  - Ask about resilience in `propose` and `quick` for new systems and executables, and when a change materially affects existing failure or recovery behavior. Use the project's approved assurance level or the change's higher level.
  - Include plain-language prompts in the product owner interview and in the interview file when an external stakeholder round is held. Reconcile stakeholder answers with the product owner through the existing round.
  - Explore where data or work could be lost, including during recovery itself. Carry applicable privacy and data-protection obligations into recovery requirements as non-waivable guardrails.
  - Define how a project's approved constitution records its resilience model and essential guardrails. Include owner-approved exceptions in 1.8.4. The CLI enforces owner approval for each exception, binding it to the policy it departs from and preserving its approval history.
  - Carry the proposal answers into observable requirements, scenarios, and known gaps. The reviewer checks resilience across the whole change before the spec gate, or the combined plan gate for `mini`, using the assurance level's review requirements.
  - Trace applicable scenarios through design, test-first tasks, and verification. Use the depth and evidence proposed below.
- Out:
  - Prescribing architecture, recovery mechanisms, or universal recovery targets.
  - A separate CLI gate for checking whether the routine resilience review is present.
  - The broader assurance tooling in 0022 and 0027, the `harden` command in 0023, and deployment or rollback tooling in 0021.

## Interview questions about interrupted work

Start with a task the person knows. Ask them to walk through being interrupted
partway through and coming back to it. Use the prompts that fit their role and
the consequences of interruption. The assurance level guides how far the
interviewer follows up. Use the respondent's words and ask one question at a
time in a live interview. Include the same kinds of prompts in the stakeholder
interview file so people outside the session can answer from their own experience.

- “Imagine you’re halfway through [task] and you have to close it, or it suddenly stops. When you come back, what do you expect to see?”
- “Which parts of your work would be easy to do again? Which would cause a problem if they were lost?”
- “Think about something you already saved or sent. If the tool stopped now, what would you expect to still be there, and what would tell you it was missing?”
- “You clicked [action], but the screen stopped before you saw what happened. What would you need to know before you tried again?”
- “If you couldn't finish [task] right now, what would you still need to do? When would the wait start to cause a problem for you or someone else?”
- “What would tell you it’s safe to carry on? If you still couldn’t finish, who would need to know, and what would they need to see?”
- “Has anything like this happened before? What did you do, and what would you have wanted to happen?”

For planned interruptions, ask whether timing matters in terms the respondent
uses, such as before opening, during checkout, or before orders are sent out.
Use those examples as evidence of impact. Confirm any exact time or amount of
work the spec treats as a limit. Capture conflicting expectations and questions
for the product owner. Ask about the experience and consequences using familiar
language. Keep technical terms such as resilience, recovery, uptime, and
failover in the SDD guidance for authors, architects, and verifiers.

## Proposed approach after the interview

- **Specification**. Trace material requirements and scenarios to the interview answers or reconciled stakeholder input. Use assurance and context to examine technical failure cases such as process interruption, dependency outages, overload, uncertain acknowledgements, partial writes, or storage loss. Cover prevention where it can be specified, how trouble becomes visible, what work can continue safely, what the system protects, and how normal service returns. Specify what persists, what users and operators see, and what happens to resumed or repeated work. Confirm any consequential behavior or quantitative target the answers leave open during clarification. Use existing categories such as `state`, `dependency`, and `invariant` where they fit.
- **Data loss and privacy in recovery**. Trace data from capture and acknowledgement through processing, storage, and recovery. Identify where it can be lost, overwritten, or silently omitted, including during a failed recovery. Specify what must survive, any permissible loss within the mandatory guardrails, and how missing or incomplete data becomes visible. When recovery can affect data or systems subject to GDPR or other privacy obligations, derive the applicable safeguards from the project's authoritative obligations. Carry them through backup, restore, replay, temporary copies, logging, and operator access as applicable. Resolve uncertain applicability with the responsible privacy authority as a requirements question. The proposal and clarification interviews may establish facts about the data and workflow. Applicable safeguards are mandatory and outside operator discretion and the exception mechanism.
- **Clarification**. Check the whole workflow for omitted risks, including interruptions around durable or external effects. Challenge weak applicability reasons and testable claims without a scenario. Ask the operator to resolve consequential choices, write the answers into the spec, and review added or affected requirements before the existing gate. Where a separate Critic round is optional, record the same applicability check at the assurance level's depth.
- **Design and test planning**. Choose how to meet the approved requirements, including how to preserve progress, resume work, or resolve an uncertain outcome as applicable. Map each disruption to its approved scenario and a test at a boundary capable of proving it. Use the normal amendment process if design exposes an unagreed behavior. Keep the tests with their scenario IDs.
- **Verification**. Record the scenario, disruption applied, environment, observed state and effects, and result. Start a fresh process to prove restart behavior. Recover from the stated backup to prove restore behavior. Use a test double where it can reproduce the relevant failure. Record unproved behavior as a gap and use the existing findings and approval process.

## Proposed constitutional guardrails

- **Project policy.** Record the project's resilience model and essential rules under `## Resilience` in `specs/constitution.md`. Start from the expectations associated with the approved assurance level and tailor them to the work. A model describes the operating behavior expected under disruption, such as safe rerun, continuation after interruption, or continued operation while a dependency is unavailable. A project may use different models for named classes of work.
- **Assurance and design.** Keep the existing four assurance levels. The effective level informs the resilience expectations and sets how deeply the change must specify, review, and prove them. The change spec makes the relevant policy concrete for its workflow. Those expectations guide architecture choices such as automated restart, redundant components, or load balancing where they help meet the agreed behavior.
- **Policy changes.** Apply project-wide changes through constitution reapproval. A rule can be declared non-waivable, in which case changing that rule requires constitution reapproval.
- **Non-bypassable privacy safeguards.** For systems that handle personal information, identify which preventive controls must remain active during normal operation and recovery. Record them as non-waivable constitutional guardrails and specify that operator-facing settings, emergency controls, and recovery entry points cannot disable or bypass them. If a required control is unavailable, the affected processing stays blocked until compliant operation is possible. Constitution reapproval cannot waive applicable privacy obligations.
- **Scoped exceptions.** An exception is an approved design decision for a specified change and scope. Bind it to the approved constitution fingerprint, change ID, exact rule and exception text, scope, rationale, risk, and approval evidence. Approval has no expiry or closure condition. A changed decision requires a new approval that supersedes the earlier record. Archive the record with the change or retain a reference to it. The change keeps its assurance level.
- **Owner control.** The operator is the product owner. At approval, ask “In what role are you approving?” and record the operator's answer and approval of the exact decision. The stated product-owner role is sufficient under SDD's existing approval trust model. The CLI checks the stated role and record binding. Retain the original approval when the owner approves a revision.
- **Example.** A production system serves users only during a defined eight-hour workday. If it goes down overnight, the product owner may approve a recovery target tied to the next opening time. The spec defines the service window and the condition for being ready at opening. The project keeps production assurance, and verification demonstrates the agreed overnight outcome.

## Proposed depth by assurance level

| Level | Proposal interview | Specification and clarification | Verification |
| --- | --- | --- | --- |
| `prototype` | “If the demo closes halfway through, what would you expect to still be there?” | Describe the intended restart or rerun where it is part of the demo. Record deferred failure and recovery behavior in Known gaps. Confirm any assumption about disposable data. | Demonstrate any recovery behavior the prototype claims. Retain the deferred cases as gaps. |
| `internal` | “If that job stops halfway through, what can you do again, and what would cause trouble if it happened twice?” | Decide how eligible work restarts, what happens to partial progress, and what a repeat invocation does. Review applicable dependency failures. Use the Critic for `standard` changes. | Demonstrate a safe rerun or restart with representative state. Check partial output, preserved data, and duplicate effects where applicable. |
| `production` | “If a customer gets stuck at this step, what should they be able to do? When does the wait become a problem, and who needs to know?” | Specify the important paths through interruption and recovery, including uncertain writes, readiness, and operator visibility where applicable. The Critic checks the boundaries and the assumptions behind recovery targets. | Exercise applicable failure and recovery in a representative environment through the normal entry point. Check persisted state, external effects, readiness, and agreed limits. Rehearse restore when recovery from storage loss is required. |
| `critical` | “If you can’t tell whether the action went through, what must never happen next? What would you need to see, or who would need to decide, before anyone carries on?” | Define invariants that must hold through failure and recovery. Challenge applicable combinations, concurrent recovery attempts, repeated interruptions, and the state when safe recovery cannot be established. | Demonstrate the invariants across the applicable sequences and combinations. Include interrupted recovery and external-effect reconciliation where relevant. Record the safe outcome when recovery cannot proceed. |

## Proposed acceptance

- Walk the revised method through a disposable prototype, an internal file-writing CLI, a production worker that can lose an acknowledgement after an external write, and a critical workflow with a repeated or concurrent recovery attempt.
- Walk through a live operator interview and an external stakeholder return. Check that each can answer without technical vocabulary, and trace a material answer through reconciliation or clarification to a requirement and a test. Check that the design choices are made from the approved requirements.
- Confirm the interview can stay brief for a stateless executable, the Critic catches an omitted recovery decision, and the verifier identifies a test that cannot substantiate the claimed recovery.
- Walk through a policy reapproval and a proposed scoped exception. Check that an unapproved, superseded, or altered record cannot authorize a departure and that replacing a record preserves the original. Check that a service readiness deadline does not expire the approval.
- Walk through a failure that can lose acknowledged work and a restore that can reintroduce deleted personal data or stale access permissions. Verify the approved data-loss behavior and applicable privacy safeguards. Confirm the exception flow refuses a departure from a mandatory privacy requirement, operator-facing controls cannot disable the safeguard, and affected processing stays blocked if the safeguard is unavailable.
- Review and dogfood the method in the existing artifacts. Keep prior changes readable and verifiable under their existing approvals.

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | Resilience is tied to the assurance the project needs. Restart and recovery need to be explored during proposal, specified, and examined in clarification. | operator, 2026-12-16 |
| outcome | Make resilience explicit at each assurance level from the proposal interview through specifications, clarification, and verification. Ask the operator and external stakeholders about their experience in plain language. Specifications and architecture translate those expectations into requirements and system decisions. Release as SDD 1.8.4 — Resilience. | operator, 2026-12-16 |
| users | SDD operators and product owners, external stakeholders who describe their work, and the SDD roles that turn their answers into requirements, design, and verification. | operator direction, summarized from the conversation |
| today | The assurance scheme checks categories such as state and dependency failure. The interview and Critic checklist have no explicit resilience review. | current SDD method and checker, reviewed 2026-12-16 |
| scope | Cover resilience from proposal through verification, including constitutional models and owner-approved exceptions in 1.8.4. Apply the review to new systems or executables and, as a proposed default, to material changes in existing failure behavior. Use the existing stakeholder round when requested. | operator direction and draft scope, 2026-12-16 |
| priority | Include the resilience method in SDD 1.8.4. | operator, 2026-12-16 |
| must-never | Require respondents to understand technical terms or choose system mechanisms to describe what they need when work is interrupted. Give the operator discretion to waive applicable privacy or data-protection obligations in recovery. | operator direction, summarized from the conversation |
| unknowns | N/A: no open proposal decisions | proposal interview, 2026-12-16 |
| stakeholders | No separate stakeholder round has been requested for this change. | working assumption from the conversation |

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

- The operator clarified that an immutable exception means only the product owner can authorize it or change what was approved. The operator also clarified that the assurance level informs the resilience model and that approved exceptions can tailor an expectation, such as the overnight recovery target for a production system. Recorded from the proposal interview, 2026-12-16.
- Should the approval command also block a change when its routine resilience review is missing? → The reviewer checks and records routine resilience coverage. The CLI enforces product-owner approval for exceptions. The operator approved this option in the proposal interview on 2026-12-16.
- The operator is the product owner. Their stated approval role is sufficient. An approved exception affects the design and has no expiry or closure condition. Confirmed during clarification on 2026-12-19.

## Amendments
- A1 2026-12-19: Verification found that a later amendment could change declared exception terms under the original approval → require a matching owner-approved exception at amendment approval when the declared departures change, and preserve the original decision.
<!-- Spec changes after the spec gate (mini: the plan gate), one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-12-19 | Operator in Codex chat, 2026-12-19: "Approved." in response to the request to approve the SDD 1.8.4 resilience spec |
| plan | 2026-12-19 | Operator in Codex chat, 2026-12-19: "approved. Execute in ultra mode from here." in response to the implementation plan approval request. |
| amend | 2026-12-19 | Operator in Codex chat, 2026-12-19: "Ok" in response to approving the proposed extension to amendments that change a declared exception, requiring a matching product-owner approval. |
| results | 2026-12-19 | Operator in Codex chat, 2026-12-19: "Approved" in response to the SDD 1.8.4 results gate. |
