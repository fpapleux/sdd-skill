# The proposal interview

How to capture the operator's intent at the start of a change: a fixed set
of topics, asked in order, each taken only as deep as a proposal needs.
`propose` and `quick` run it; `specify` turns the answers into requirements
later. The person you interview is the **product owner**: whoever is behind
the keyboard.

The interview records intent, not a specification. Stop each topic once you
know what the person wants and why. Rules, scenarios, data shapes and
designs come later, in `specify` and `design`.

## Core topics

Every feature and hardening change covers these 9 topics, in this order.
Each gets an answer, or `N/A: <reason>`. `SDD check` refuses the spec gate
(the plan gate for a `mini`) while one is missing, and `SDD next` lists
`sdd propose: finish the interview (missing: …)` until they are covered.

| # | Topic | Ask | Enough at proposal time |
| --- | --- | --- | --- |
| 1 | `why` | Why this change? It may be a problem to fix or an improvement to make. Don't push the person to frame it as a problem. | The reason, in one or two sentences, in their words. |
| 2 | `outcome` | What does success look like when it is done? | Every success point they give, each recorded. Not yet measurable criteria or scenarios. |
| 3 | `users` | Who uses it or is affected by it? | The groups of people (or systems) and what each needs from the change. |
| 4 | `today` | How does it work today, or what do people do instead? | A short description. For a change to an existing system this can be brief, or obvious from the code. |
| 5 | `scope` | What is in, and what is explicitly out? | The in and out lists, as for `## Scope`. Not the rules inside each item. |
| 6 | `priority` | How important or urgent is it, compared with other work? | A plain statement: "needed before the release", "nice to have". |
| 7 | `must-never` | What must never happen, whatever else goes wrong? | The few things that would be unacceptable: data lost, money charged twice, a private record shown. |
| 8 | `unknowns` | What don't we know yet? | Each unknown as one line. Each also becomes an open question (see below). |
| 9 | `stakeholders` | Who else has a say, or must be told? | Names of roles or teams whose input the intent needs ("finance", "support"). Not personal details. When it names someone, ask whether the product owner wants their input before the intent approval: that is a stakeholder round (`method/stakeholders.md`). |

## Conditional topics

Ask these only when an answer points to them. Record one only when it was
asked.

| Topic | Ask it when | Enough at proposal time |
| --- | --- | --- |
| `terms` | The conversation shows a domain with its own vocabulary ("a booking is held, then confirmed"). | Each term with its meaning and the source it came from, in the change's Terms table (see below). |
| `data` | The change creates, keeps, moves or deletes information. | What information, roughly, and whether it must persist. Not the fields or the schema. |
| `systems` | Another system, service or file format is involved. | Which systems, and in which direction information flows. Not the API. |
| `constraints` | Something is fixed: a deadline, a platform, a law, a budget, a technology already chosen by the project. | The constraint as stated, and who set it. |
| `quality` | The person cares about speed, availability, accessibility, security or similar. | The expectation in their words ("search answers within a second"). Never a design ("add a cache"). |
| `ui` | The change adds or changes screens. | Which screens, and what the person does on them. Also run the UI step of `propose` (`method/ui.md`): it sets up the UI standard before any screen is built, unless the constitution declines it. Never ask whether the project wants a UI standard. |
| `risk` | The change touches money, security, personal data, safety or anything irreversible. | What could go wrong, and a suggested assurance level for the change (`SDD new --assurance <level>` when it is higher than the project's). |
| `impact` | The change alters something that already exists. | What changes for existing users, data or behavior. Each change in behavior also becomes a `- Changes existing behavior: <old> → <new>` line in Scope. |

## How to interview

For new systems or executables and material changes to behavior under
disruption, use the [resilience interview](resilience.md#interview) in both
`propose` and `quick`. Ask about the person's work in plain language.

- **One topic at a time.** Ask, listen, record, then move on. Don't send a
  questionnaire.
- **Plain words, with an example.** "Who will use this? For example: only
  you, your team, or customers." Never quote a topic name as the question.
- **Stop at proposal depth.** When the answer is enough (the tables above),
  move on. Detail the person volunteers is welcome; write it down, but don't
  ask for more.
- **Keep their words.** Record what they said, shortened if needed, not your
  rewording. If you suggest an answer, say so and let them confirm it.
- **No technology choices.** Don't propose a language, library, database or
  design. If the person states one as a constraint, record it under
  `constraints`.
- **Unknowns become open questions.** Each unknown goes in the `unknowns`
  answer and as a `[NEEDS CLARIFICATION: …]` marker where it matters, so it
  is answered before the plan gate.
- **A skipped topic says why.** When a topic doesn't apply, record
  `N/A: <reason>` with a reason of at least 3 words ("N/A: no other team
  involved"). A bare "N/A" is refused.
- **Stakeholders not in the session.** Their input comes through a
  stakeholder round (`method/stakeholders.md`), never by asking the product
  owner to answer for them. The interview file sent to them carries the
  Intent, Scope, Topics and Terms, but never the sources or the
  `stakeholders` answer.
- **Answers already given count.** If the request or an earlier answer
  already covers a topic, record it and confirm it in one line instead of
  asking again.

## Recording the answers

In the main change file, `proposal.md`, at every size (`spec.md` for a
mini change still in the earlier layout):

1. `## Intent`: a short paragraph, in the person's words: why, for whom, and
   the outcome.
2. `## Topics`: one row per topic, `| Topic | Answer | Source |`. The
   template lists the 9 core topics; add a row for each conditional topic
   asked. Source is who gave the answer: `product owner` for the person in
   the session.
3. `## Terms`, when the change uses or defines domain terms:
   `| Term | Meaning | Source |`, one row per term. The meaning comes from
   the domain sources named in the constitution's `## Domain` section, or
   from the product owner, and Source says which. Never fill a meaning from
   your general knowledge. A term already in `specs/lexicon.md` is reused as
   it is; a different meaning there is a warning, to settle with the person.
   Archive merges the change's terms into the lexicon.

```markdown
## Topics
| Topic | Answer | Source |
| --- | --- | --- |
| why | Guests give up when asked to create an account | product owner |
| outcome | A guest can pay; the order shows in the admin list | product owner |
| must-never | N/A: no payment data is stored here | product owner |
```

Grammar of the tables: `method/format.md`.

## Scaling by size and type

- **`standard`:** every core topic, and each conditional topic an answer
  points to.
- **`mini`:** every core topic, briefly: a line or two each. Conditional
  topics only when one clearly applies.
- **`defect`** (`sdd bug`): the defect intake of `method/phases/bug.md`
  replaces the interview. The Topics table stays in the file, unfilled; the
  check does not read it for a defect.
- **`inline`:** no interview.

## The vision

The product vision is captured once, at `init`, in the constitution's
`## Vision` section (`method/phases/init.md`). It is not a topic of each
change. When an answer conflicts with the vision, say so and let the person
decide.
