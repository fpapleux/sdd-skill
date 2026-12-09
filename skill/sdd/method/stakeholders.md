# The stakeholder round

How the product owner gathers input from stakeholders who are not in the
session, before the intent approval. The product owner is the operator:
whoever is behind the keyboard. Role: **Spec Author**
(`method/roles/spec-author.md`).

The round has four parts: one interview file the product owner emails to
every stakeholder; the interview each stakeholder runs in their own Claude
or Codex chat, which ends with a return file; the returns loaded back into
the change until the product owner closes the round; and the reconciliation
with the product owner, point by point, ending with the updated intent and
its approval. The product owner is the
final decision maker throughout.

Must never happen in the round:

- a stakeholder point dropped without the product owner seeing it;
- a conflict merged without the product owner deciding it;
- the intent changed before the product owner approves the final version;
- private details in the emailed file (code, local paths, other people's
  details);
- a return file edited or deleted: each one is kept as it was given.

## When

- After `propose` steps 2–4 (the interview, Intent and Scope, a clean
  `SDD check --stage spec` on Topics and Terms) and before the intent
  approval (`method/phases/propose.md`).
- When the `stakeholders` topic names someone ("finance", "support") and
  the product owner wants their input. Ask: "The interview names finance
  and support. Do you want their input before you approve the intent? I
  would write one file you email to each of them." Never start a round on
  your own; when the topic is `N/A`, don't offer one.
- For `feature` and `hardening` changes, of any size. A defect change has
  no round. The change must be open (`draft` or `clarifying`) and hold no
  `intent` row.
- In ultra, the round is part of the interview and runs with the operator
  before the intent approval (`method/ultra.md`).
- The round is optional. A change without one goes to the intent approval
  as before.
- A `mini` change writes its Requirements and Known gaps before the round
  (`method/phases/quick.md`, steps 4–5). After the reconciliation, update
  them to the reconciled Intent and Scope, so no merged or decided point is
  missing from the spec the plan gate locks, and run
  `SDD check --stage spec` again before the intent approval.

## 1. The interview file

1. Run `SDD stakeholders interview`. It writes
   `specs/changes/<id>/stakeholders/interview.md`: the interview
   instructions (`templates/stakeholder-interview.md`, the same for every
   stakeholder), then the change's Intent, Scope, Topics and Terms, then
   the app's context from the project's specs: the constitution's Vision
   (left out when empty or declined) and, for each capability the change
   names whose living spec holds a requirement, a `Current behavior (<name>)`
   part listing the requirement titles. Sources and the `stakeholders`
   answer are never carried, nor Open questions, Approvals or the front
   matter, nor requirement IDs or statements.
2. On a refusal, fix the cause with the product owner and run it again:
   - an empty Intent or Scope, or an uncovered interview: finish
     `propose` steps 2–3 first;
   - `private detail in <Section>: <text>`: show the product owner each
     line and agree on other words ("the order logs" for a log path, "the
     finance lead" for an email address). Never drop a private detail
     silently: the reworded text is what the stakeholders read.
     A private detail in the Vision is reworded through a constitution
     change the operator approves; one in a requirement title needs a
     change that rewords it: never edit a living spec or the constitution
     by hand for this.
   - `capability name '<x>' must use lowercase letters, digits and hyphens`
     (or the prefix and `name=PREFIX` errors): fix the change's
     `capabilities:` line.
   - `interview file not written: cannot read <path>`: the constitution or
     a living spec the change names cannot be read; fix the file's access
     and run it again.
3. **The product owner reads the whole file before sending it,** the
   Vision and Current behavior parts included: the Vision may have changed
   since the constitution was approved. The scan finds absolute paths of two
   or more segments, home and drive paths, email addresses and fenced code
   blocks. It does not find people's
   names, relative paths, inline code, a one-segment path such as
   `/checkout`, or a path inside a word: a Markdown link target,
   `file:///…`, `dir=/…`, `C:/…`, `\\server\…`. Open the file, show it,
   and ask: "Read the whole file: anything here that should not leave the
   repository?" Reword anything they name in the change, then write the
   file again.
4. The product owner emails the file. Sending it is theirs. Ask whom it was
   sent to, as roles or teams ("finance", "support"), for the list of
   replies. Keep that list in the conversation, not in the file.
5. If the Intent, Scope, Topics or Terms change after sending, run
   `SDD stakeholders interview` again: it writes the file from the current
   text. The product owner decides whether to send it again. A return to
   the earlier version is taken in like any other.

The stakeholder's chat runs the interview from the file alone, with no SDD
installed: it asks for a label for their team or role (lowercase letters,
digits and hyphens, such as `finance`), opens with behaviors drawn from the
Vision and Current behavior parts, offers follow-ups at the depth the
stakeholder chooses, records a topic left aside as a `Left open: <topic>`
point, reads the points back, and writes the return file for them to send
back. The file recommends the most capable model with extended thinking or
the highest reasoning effort; sdd.py cannot see or enforce the model.

## 2. Loading the returns

For each return file the product owner gives you, run
`SDD stakeholders return <file>`. It copies the file byte for byte to
`stakeholders/returns/<label>.md` and records it in the front matter
(`stakeholder_returns`). Each return is kept with the change from then on.

Never edit a return file, before or after storing it. On a refusal, show
the product owner the error and the line it names, and ask them to get a
corrected file from that stakeholder:

- **A line that looks like a point** (`line <n> looks like a point but is
  not written '- P<n> <text>'`), no point, a point listed twice, a wrong
  change or no label: the stakeholder's chat writes the file again in the
  layout of the interview file.
- **A label already taken** (`a return from <label> is already stored: a
  corrected return needs its own label`): either the same stakeholder sent
  a correction, or another stakeholder chose the same label. Ask the
  product owner which. A correction comes back under its own label, such as
  `finance-2`, and both returns are reconciled. Another stakeholder chooses
  another label, such as `finance-ops`, and their chat writes the file
  again.
- **An unrecorded file** (`stakeholders/returns/<label>.md exists but is
  not a recorded return`): an earlier `stakeholders return` was interrupted
  after the copy and before the front matter was written, or the file was
  put there by hand. Tell the product owner: they remove that file, then
  the return is stored again with the same command.
- The same file given twice is reported as already stored, unchanged.

### The cut-off

After the product owner has the interview file, wait. The change stays open
while the returns come in; load each one as it arrives. Do not start the
reconciliation on your own.

When the product owner says every return is in and to start the
reconciliation, record their words:
`SDD stakeholders close --evidence "<their words, where and when>"`. It adds
a `returns closed` row to `## Approvals`. That is the cut-off: from then on
`SDD stakeholders return` refuses every file, even one already stored, and
`SDD stakeholders interview` refuses too. Then reconcile (section 3).

A file that arrives after the close is not stored. Tell the product owner;
its content can only start a new draft change (`SDD new <slug>`, then at
once `SDD use <this change>`), evaluated later like any other draft. Never
close the round without the product owner's word. `SDD approve intent`
refuses while the round is open.

## 3. Reconciliation

Go through the returns with the product owner, one point at a time.

**First, read every stored return in full.** sdd.py takes only the
`Change:` line, the `Stakeholder:` line and the lines written exactly
`- P<n> <text>`. Show the product owner every other line of each return
that is not the title, the `## Points` heading or a blank line: text a
stakeholder's chat wrote outside the layout, or a point in another form
(`- **P1** …`, `-P1 …`, `1. P1 …`, a tab). Such a line can hold input that
sdd.py does not count. It reaches the change only through a corrected
return under its own label, never by editing the stored one.

**Then record each point** in a `## Stakeholder input` table in the main
file (`proposal.md`; `spec.md` for a mini change in the earlier layout), after `## Terms`, or after `## Topics`
when there is no Terms section (`method/format.md`):

```markdown
## Stakeholder input
| Point | Input | Disposition |
| --- | --- | --- |
| finance.P1 | Refunds for guest orders must work like member refunds | merged |
| finance.P2 | Guests pay by card only | decided: guests pay by card only; cash on delivery stays out |
| support.P1 | Gift cards at checkout | drift: 0051-gift-cards |
```

The Point is `<label>.P<n>`; the Input is the point in the stakeholder's
words. Each point gets exactly one disposition:

- **`merged`**: the point fits the ask and conflicts with nothing. Add it
  to the Intent, the Scope or a topic's answer, with the label added to
  that topic's Source, and show the product owner the edit. A point the
  intent already says is `merged` with nothing to add; say so.
- **`conflict`**, then **`decided: <decision>`**: the point disagrees with
  the intent, a must-never, the scope or another stakeholder's point. Show
  both sides with a concrete example ("finance wants card only; the Scope
  has cash on delivery in. A guest at the door with cash would be turned
  away."). Record `conflict` while it is open; the product owner decides,
  and the row becomes `decided: <their decision, in their words>`. Apply
  the decision to the Intent, Scope or Topics. A point they reject is
  `decided: not taken — <their reason>`.
- **`drift: <change id>`**: the point goes beyond the original ask. Say so
  and ask the product owner whether it is drift. Once they agree, create a
  draft for it: `SDD new <slug> --title "<the point, shortened>"`, then
  **at once** `SDD use <this change>`, because `SDD new` makes the new draft
  active and the reconciliation goes on in this change. Write the new
  draft's Intent in one or two lines: the point, the stakeholder label and
  this change's ID. Record `drift: <the new id>`. Several points may share
  one draft. A drift draft is evaluated later, like any other draft.

- **A `Left open: <topic>` point** is reconciled like any other: usually
  `merged` into the `unknowns` topic's answer, or
  `decided: not taken — <reason>` when the product owner drops it.

**Restating a point.** You may restate a point as a behavior ("when X
happens, the app should Y") beside the stakeholder's words, to affirm it
with the product owner: the restatement affirms a point, it never chooses
between readings. When a point is ambiguous, take it to the product owner
as written and let them decide the reading. Nothing stores or checks a
restatement.

Rules:

- Never decide a conflict, never mark a point `merged` that you did not
  merge, and never leave a point without a row. `SDD check` reports a
  missing row, an open `conflict`, a missing return or a changed one.
- Run `SDD check` until it reports no stakeholder error.

## 4. Stakeholders who did not reply

The product owner may go on without every return. When some are missing,
ask whether to wait or move on; it is their call. Moving on is the cut-off:
close the round with their words first (section 2, "The cut-off"). End the
Intent with one line:

```text
Stakeholder round: input from finance, support; no reply from legal.
```

The labels are those of the stored returns; the roles without a reply come
from the product owner's list of recipients (sdd.py does not know who was
sent the file). When everyone replied, write
`Stakeholder round: input from finance, support; every stakeholder replied.`
A round with no return at all needs no `## Stakeholder input` table.

## 5. The updated intent and its approval

Show the product owner the updated intent: the Intent, Scope, Topics and
Terms as they now read, and the `## Stakeholder input` table with each
stakeholder's points and their dispositions, grouped by stakeholder. Ask
"Approve this intent?" and stop until they answer. On a clear yes, record it
with `SDD approve intent --evidence "<their words, where and when>"`.

`approve intent` refuses while the round is open (no `stakeholders close`)
or the stakeholder input is not reconciled, and
`approve spec` (`approve plan` for a `mini` change) refuses a change that
had a round and has no `intent` row. The intent approval then locks the
Intent, Scope, Topics, Terms and the Stakeholder input table together
(`method/format.md`, "The intent lock").
