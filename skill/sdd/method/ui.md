# Working on a UI

SDD ships a UI standard: a Next.js app with every shadcn component
pre-configured (Base UI, style `base-nova`, base color `mist`, lucide icons),
a layout layer, page templates, the rules and lint that enforce them, and a
catalog. Every screen is built from it, so each UI in a project looks like
the rest. The operator states which components go where; nobody designs the
interface from scratch.

## Set up

The UI standard is the default for every screen. When a change adds or
changes a screen and `SDD status` shows no `design:` line, set up the
standard before any screen is built, unless the operator has declined it
(below). Don't ask whether the project should have a UI or a UI standard.

Agree on a folder with the operator (for example `web`) and run
`SDD ui setup <folder>`. It writes the app, the design profile
`<folder>/design/theme.css` and the UI record `specs/ui.json`, then prints a
line `install: cd <folder> && npm install`. `SDD` never installs packages:
run that command yourself, or ask the operator to run it. Then set the theme
and get the design approval (below).

**The opt-out.** Only the operator declines the standard, for the whole
project. It is recorded in the constitution's `## UI` section, which is
empty by default. When it reads `declined`, `SDD status` prints
`ui: declined in the constitution (screens are not built from the UI standard)`,
and screens follow the project's own conventions. Read the opt-out from the
`## UI` section or from the text output of `SDD status`, never from
`SDD status --json`, which does not report it. A constitution without the
`## UI` heading (written before 1.6.0) has no opt-out.
- If the operator says the project's screens should not use the standard,
  write `declined` under `## UI` (add the heading after `## Domain` if it is
  missing) and ask for the constitution approval. `SDD approve constitution`
  refuses any other text there.
- Never write `declined`, or skip the set-up, on your own judgment.
- A project with no screens (a CLI, a library) is never asked about a UI,
  and its `## UI` section stays empty.

**A project that already has its own UI.** When the project has hand-made
screens and `SDD status` shows no `design:` line, tell the operator that the
UI standard is the default and ask which to keep: set up the standard (the
recommended choice), or record `declined`. Upgrading an existing UI to the standard is change 0018,
not built yet. `SDD ui setup` refuses a folder that is not empty, and a
project whose UI is already set up, so it never replaces an approved theme
or components; changing them takes a design approval (below).

A UI that was set up but never approved counts as drift: every gate refuses
until the first design approval (below). `SDD new` and
`SDD approve constitution` still work.

## The theme

The project's look lives in one file, `<folder>/design/theme.css`: light
and dark colors, shared fonts, spacing, type, borders, corners, shadows and
component states. Run `SDD ui theme` from the project and open the printed
local URL. Use the controls and Light or Dark preview to review the design.
The editor saves each valid change automatically. Upload replaces the active
values with compatible complete CSS. Download captures the complete valid
theme currently in the preview, including a draft with an unsaved change.
If the file changes separately, use Reload to pick up the current values.
Each saved change is subject to the existing design approval flow.

Turn the operator's design inputs into that file:
- **Colors:** map brand colors to the semantic tokens (`--primary`,
  `--accent`, `--destructive` and the rest), with enough contrast for text
  on each. Set the dark values too.
- **Fonts:** select the family with `--font-sans`, `--font-heading` or
  `--font-mono`. An approved provider in `app/layout.tsx` can load the
  resource with `next/font`. The editor uses installed browser fonts.
- **Logo:** put the file in `<folder>/public/`. It is part of the design.
- **Screenshots:** read radius, density, borders and shadows from them, and
  set the matching values and steps. Don't copy their layout: screens still
  come from the templates.

Components, reused blocks and feature code take visual values from theme
keys. Wire components to the shared roles and named scales, and set their
values in `theme.css`. If an input can't be expressed there
(a new variant, a component the catalog lacks), say so to the operator and
propose it as a project component.

## Build screens

Read `<folder>/UI-RULES.md` and `<folder>/CATALOG.md` before building or
changing a screen. Build only from what the catalog lists:
- each page uses exactly one template and fills its slots;
- layout comes only from the layout layer (`Page`, `Section`, `Stack`,
  `Grid`, `Heading`, `Text`) and its named steps;
- page and feature code has no `className`, no `style` and no raw HTML
  elements;
- forms, confirmations, feedback and tables each have one way, and every data
  view has loading, empty and error states.

`npm run lint` in `<folder>` enforces most of these. When nothing in the
catalog fits, don't improvise: propose a design change.

## Approve the design

1. Start the app (`npm run dev` in `<folder>`) and show the operator the
   gallery page, `/gallery`. It shows every component and template in the
   project's theme.
2. When the operator approves what they saw, run
   `SDD approve design --evidence "<the operator's words, where, date>"`.

The approval fingerprints the UI record, the theme, every project component
and every stock file that differs from what was shipped, and appends a row to
`specs/design-approvals.md`. Approval needs the operator's own words, like
every gate.

## Design changes

After the first approval, any change to the design goes through a change in
`specs/changes/` and a new design approval. The design is:
- the theme (`design/theme.css`);
- the shipped files: the stock components in `components/`, the templates,
  the rules, the catalog and the lint configuration;
- the project's own components and variants (put them in
  `design/components/` and add each one to the gallery), and any other file
  in the UI folder that is not a page, build output, the package lock or
  installed packages.

Never change any of these silently, not even to fix a page. Propose the
design change, build it when the plan is approved, show the gallery, then
`SDD approve design`. Page files (`app/**/page.*`) are not part of the
design: they change through ordinary changes.

## Drift

`SDD status` shows `design: <folder> · standard <version> · approved` when
the design matches its last approval. Otherwise it prints
`the design has unapproved changes: <items>: review the gallery, then sdd approve design`,
naming each changed item. While that line shows, every gate (approve spec,
plan, results and amend, advance verified, archive) refuses, and so does
`SDD ui update`. `SDD check` reports it as an error, even with no active
change.

Clear drift in one of two ways:
- the operator approves it: show the gallery, then `SDD approve design`;
- revert the files to their approved content.

A missing design profile or UI record is drift too. Never delete them to get
past the check.

## Taking a new SDD version

After the operator installs a new SDD version, run `SDD ui update` (it
refuses while the design has drift). For each shipped file it prints the
outcome:
- `replaced` or `added`: a stock file the project never changed, or a new
  one, now holds the new version's content;
- `kept … (changed: review it)`: a stock file the project changed;
- `not re-added … (deleted: review it)`: a stock file whose deletion was
  approved;
- `kept … (clash: review it)` or `(removed upstream: review it)`: a project
  file at a new shipped file's path, or a file the new version no longer
  ships. It stays and from then on counts as a project component.

`SDD status` then shows `to review: <files> (<reason>)`, and the design has
drift. Go through each listed file with the operator: keep the project's
version, take the new one, or merge them. Then show the gallery and
`SDD approve design`, which clears the list.

## Admin screen choices

Open the installed `ADMIN-CATALOG.md` and present the choices for the screen
purpose with their preview links. Record the operator's choice and the project
data, actions and labels for its named slots in the page spec. The page owns
the named template. Verify the resulting page against the selected preview in
both ready and exceptional states. When no option fits, record the missing
purpose or slot and propose a design change.

For an existing SDD app, capture the page's fields, links and interactions
before UI update. Review kept files and clashes with the operator, bind the
same project data and handlers to the selected slots, and compare the migrated
page with the captured behavior before requesting design approval.
