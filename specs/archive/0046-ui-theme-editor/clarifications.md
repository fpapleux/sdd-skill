<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:
method/format.md. Required before the spec gate of a standard change at internal and above,
and before the plan gate of a mini change at production and above. -->

## Clarifications

### Round 1 — 2026-12-10 · Critic: subagent (strong)

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-UIK-011 | issues | F1 |
| REQ-UIK-012 | issues | F1, F2, F3 |
| REQ-UIK-013 | issues | F4, F5 |
| REQ-UIK-014 | issues | F6, F7 |
| REQ-UIK-015 | issues | F7, F8 |
| REQ-UIK-016 | issues | F6, F7, F8 |

<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | rejected: <reason> | Q1
Questions (substantive only, any number): - Q1 <question> A) … B) … — recommended: …
  - Answer: pending -->

- F1 [coverage] REQ-UIK-011, REQ-UIK-012: Installing or merging values proves file delivery. The theme-only foundation also needs a recorded design acceptance check before editor implementation. Under constitution project rule 1, use review, sample build, lint, and gallery checks on fresh and upgraded projects. Exercise shared appearance across pages, blocks, and components, including default and interaction-state values, and show that a forbidden override fails in a styled block or component as well as a feature page. → fixed: recorded pre-editor foundation evidence for fresh and upgraded projects and three prohibited local override placements.
- F2 [conflict] REQ-UIK-012: An approved modified stock component or project block can retain a local appearance value after REQ-UIK-005 preserves the file. State that update preserves and identifies incompatible project code, and that the project passes the theme-only foundation check only after those values are migrated. Exercise an approved customization that contains an override, including the files and review state retained by update. → fixed: added an update scenario preserving both approved files and requiring the compliance check to identify their overrides.
- F3 [ambiguity] REQ-UIK-012: The older project's theme can contain native shadcn values such as OKLCH colors and `var(--font-sans)` aliases. Define which earlier values and scopes migrate, how missing values get defaults without changing retained values, and what happens to previously supported font loading outside the theme. Include an upgrade and reopen example that proves the supported values still render. → fixed: covered legacy values, aliases, scopes and font resource providers with an upgrade and reopen example.
- F4 [untestable] REQ-UIK-013: The open scenarios check one radius and omit the operator-visible editor acceptance criteria. Give the CLI entry point and observable success and refusal outcomes. Specify the design checks for the single page, top bar, dragging and viewport resizing, expanding and collapsing controls, an inline color edit, and a font/text dialog edit with live samples. → fixed: specified the CLI entry point, URL and refusal behavior and added editor design checks for the layout and interactions.
- F5 [coverage] REQ-UIK-013: A readable but malformed or unsupported active theme can reach the load path. No stated result covers opening it or distinguishes it from the missing-file path. Define the error and ensure opening never replaces it with defaults or enables unintended writes. → fixed: added the invalid active file refusal, including file/key diagnostic and unchanged bytes.
- F6 [coverage] REQ-UIK-014, REQ-UIK-016: The draft records status drift after update only. Verify that successful autosaves and uploads change the active theme without recording design approval, and that the existing design drift and gate behavior still applies until the operator approves. Successful autosave and design approval are separate events. → fixed: added save and upload scenarios proving design approval records, drift and gate behavior.
- F7 [ambiguity] REQ-UIK-014, REQ-UIK-015, REQ-UIK-016: Consecutive edits alone leave ordering undefined when an upload races an edit, or export is requested while a save is pending, failed, or stale. Define which complete revision can be exported, what preview and save status show after a failed write, and how the session recovers from a conflict. Exercise an in-flight edit followed by import so an earlier response cannot overwrite the imported theme. → fixed: specified submission order, draft export, preview and status after failure, conflict recovery and edit/import ordering.
- F8 [untestable] REQ-UIK-015, REQ-UIK-016: “Complete” and “compatible” lack a shared format contract. Identify how required light, dark, and shared keys and accepted value forms are determined, what happens to project-defined keys, and how incompatible content is recognized before applying it. Verify a round trip preserves customized values and their references alongside defaults, and that a rejected upload preserves the file and preview. → fixed: defined a common theme file contract, typed project keys and references, and strengthened import and round-trip scenarios.
