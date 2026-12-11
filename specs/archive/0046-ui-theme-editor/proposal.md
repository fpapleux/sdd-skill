---
id: 0046-ui-theme-editor
title: Single project theme and theme editor
type: feature
size: standard
assurance: production
status: archived
capabilities: ui=UIK
created: 2026-12-10
intent_hash: eeea1fc9a40f
spec_hash: 94aa223c8a7e
---

# 0046-ui-theme-editor — Single project theme and theme editor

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

Ship SDD with one complete shadcn theme per project. Preset the visual choices that agents and users need to build consistent screens. After verifying the theme governs those screens, give the operator a single-page editor to change the project's current theme, see the result on sample components, and move the complete theme between projects as a file.

## Scope

- In: A complete default theme file shipped with SDD and one active theme file in each project. Cover the light and dark palettes, font families and typography, spacing and sizes, borders, corners, shadows, and the visual values used by component roles, variants, and interaction states.
- In: Put appearance changes at the theme key level across pages, blocks, and components. Picking a shared role such as a primary or destructive action uses that role's theme values. A theme change to the default button color reaches every default button.
- In: Verify the rule across representative SDD screens before building the editor. Cover new and existing SDD projects, retain project customizations during updates, and catch appearance overrides in a screen or component.
- In: One HTML page with project-wide controls in a top bar, a mouse-resizable split with responsive content, a collapsible tree of theme controls on the left, and a live sample of the SDD components on the right. Simple controls appear inline. Complex controls such as font and text styling use dialogs.
- In: Load the project's current theme. Save each valid edit automatically to the repo's active theme file. Download the complete theme with all current customizations. Uploading a compatible theme file automatically makes it the active theme.
- Out: A bundled catalog of alternate themes and independent per-page or per-component-instance themes.
- Changes existing behavior: The shipped theme covers a subset of appearance settings, and some values live in components or font-loading code → the active theme supplies all appearance values and defines the controls available for editing.
- Changes existing behavior: Operators edit the theme by hand → operators can also make and preview theme edits, download the theme, and import a theme file from the editor.

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | Every UI needs the same visual rules. The agent should have no font, color, or styling choices to make for individual screens. | product owner |
| outcome | One file contains all the presets. The operator can edit the repo's current theme in a single-page editor, see samples update, save each change automatically, download the whole theme, and import it for future SDD design work. | product owner |
| users | SDD users edit and share the theme. Agents use it to build and update UI. | product owner |
| today | SDD sets up a shadcn theme file with semantic colors and some typography and layout settings. Components and other files also supply appearance values. | UI standard audit |
| scope | The default theme and project-wide rule first, followed by the editor and theme-file transfer. | product owner |
| priority | Verify that the theme governs the UI before building the editor. | product owner |
| must-never | A screen or component instance can never override the shared appearance, such as giving one page's default button a different color. | product owner |
| unknowns | N/A: the operator decided to save each change automatically | product owner |
| stakeholders | N/A: no additional stakeholders identified | proposal draft |
| data | The project's single theme persists in the repo. Upload and download move all saved theme values and customizations in a file. | product owner |
| constraints | Build on the shadcn configuration that ships with SDD. The editor is a single-page HTML app. | product owner |
| ui | Use a top bar, resizable split, collapsible controls with inline inputs or dialogs, and a live sample panel. | product owner |
| impact | An existing project keeps its theme values and gains access to the shared controls. A theme change can update existing screens throughout the project. | proposal draft |

<!-- Terms: when the change uses or defines domain terms, add a `## Terms`
section here holding this table, one row per term:
    | Term | Meaning | Source |
    | --- | --- | --- |
Each meaning comes from the domain sources named in the constitution, never
from general knowledge; Source names where it came from. Archive merges the
rows into specs/lexicon.md. Format: method/format.md. -->

## Terms

| Term | Meaning | Source |
| --- | --- | --- |
| Active theme | The single theme file SDD uses to build UI in the current repository. | product owner |
| Theme key | A named setting in the active theme that controls a visual value wherever that setting is used. | product owner |

## Open questions
<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question]; log
answers here as "- <question> → <answer> (operator, <date>)". -->

- When should the editor write edits or an uploaded theme to the repo's active theme file? → Save each change automatically (operator, 2026-12-10).

## UI acceptance

- Change the primary button background to `#FF6600` once in the active theme. The default action buttons on the Ecommerce product list and product detail screens both use `#FF6600`. The same check applies to typography, spacing, shape, and component states. An attempt to give either page's default button a local `#0066FF` value fails the UI check.
- Review the theme foundation in a fresh project and in an upgraded project that already has custom colors and fonts. Verify the bundled standard through its build, lint, and gallery before implementing the editor.
- Open the editor in a project with an existing theme. The controls and sample reflect that project's saved values. Drag the divider and resize the browser to check both panes. Expand and collapse groups, change a color inline, and edit font family, weight, and alignment in a dialog.
- Complete a valid edit. The preview updates and the editor reports whether the repo file was saved. Reopen the editor to verify persistence. An invalid or incomplete entry leaves the saved file intact. Standard design drift reporting continues to detect changes until design approval.
- Download a theme with custom light and dark colors, fonts, and styling. Upload it in another SDD project and verify every value persists and appears in both the editor and that project's UI. An unreadable or incompatible upload leaves the active theme intact and reports the problem.

## Amendments
<!-- Spec changes after the spec gate (mini: the plan gate), one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| intent | 2026-12-10 | Operator, Codex chat, 2026-12-10: Yes, I approve the intent for change 0046. Go ahead in ultra mode, starting with the theme foundation. |
| spec (ultra) | 2026-12-10 | Operator, Codex chat, 2026-12-10: Yes, I approve the intent for change 0046. Go ahead in ultra mode, starting with the theme foundation. |
| plan (ultra) | 2026-12-10 | Operator, Codex chat, 2026-12-10: Yes, I approve the intent for change 0046. Go ahead in ultra mode, starting with the theme foundation. |
| results | 2026-12-11 | Operator in Codex chat, 2026-12-11: "OK, I validated the expanded preview and approve the results for change 0046. Go ahead and archive it, then commit, push, and open a PR. Keep it at 1.8.2." |
