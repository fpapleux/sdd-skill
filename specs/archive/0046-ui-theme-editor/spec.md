<!-- Spec Author: what changes in behavior. New requirements are untagged;
existing ones are restated in full as [MODIFIED] or listed as [REMOVED] with a
Reason line. Grammar: method/format.md. Get the next free ID with
`sdd.py next-req <PREFIX>`. Locked at the spec gate (mini: the plan gate). -->

## Requirements

### REQ-UIK-011 Install the default theme and editor

When SDD sets up the UI standard, it shall install one active theme file initialized from the bundled defaults and include the single-page theme editor with the UI standard.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an initialized project and an installed standard with the theme editor | the operator sets up the UI in `web` | setup exits 0 · `web/design/theme.css` holds the bundled default values in both display modes · the editor is installed in `web` |
| N1 | dependency | the packaged default theme file is missing | the operator sets up the UI in `web` | setup exits 1 and names the missing file · no UI files or UI record are written |
| B1 | boundary | the `web` folder exists and is empty | the operator sets up the UI in `web` | setup exits 0 · the theme file and editor are present |

- N/A validation: setup folder validation follows REQ-UIK-001.
- N/A state: setup refusal for an existing UI or uninitialized project follows REQ-UIK-001.
- N/A access: the existing local setup command runs with the operator's filesystem permissions.

### REQ-UIK-012 Adopt the new theme standard in an existing project

When an approved project updates to the theme-aware standard, SDD shall retain the settings in its active theme file, add the shipped defaults for missing theme keys, and deliver the editor through the existing UI update process.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an approved earlier UI with a custom light primary of `#FF6600`, a custom dark primary of `#A3E635`, and Georgia as the body font | the operator updates the UI | both colors and Georgia are retained in the active theme file · the new keys have shipped defaults · the editor is installed · status reports design drift |
| S2 | happy | an older theme with light `oklch(0.65 0.18 45)`, dark `rgb(163 230 53 / 90%)`, `--font-heading: var(--font-sans)`, an existing custom shadow, and an approved app font provider | the operator updates and opens the upgraded theme | existing values keep their scopes and render in the upgraded UI and editor · new defaults fill missing keys · the approved font provider is retained |
| S3 | happy | an earlier approved design whose customized stock button and project block use local `#0066FF` backgrounds | the operator updates and runs the theme compliance check | update succeeds and retains both customized files byte for byte · the existing approval remains and review reports design drift · the compliance check fails and names both files and overrides |
| N1 | dependency | the active theme becomes unreadable during update | the operator updates the UI | the update names the theme file in an error · the theme, app files, and UI record remain as they were before the update |
| N2 | validation | an approved earlier theme with an `@import` directive | the operator updates the UI | the update identifies the incompatible declaration · the theme, app files, and UI record remain as they were before the update |
| B1 | boundary | an approved UI already at the installed theme-aware standard with the same manifest and no missing keys | the operator runs UI update again | the CLI reports the UI is up to date · the theme, app files, and UI record retain their existing bytes |

- N/A state: missing UI and unapproved design refusal follow REQ-UIK-005.
- N/A access: the existing local update command runs with the operator's filesystem permissions.

For upgrade, retain valid declarations in the existing light, dark and shared scopes, including project-defined keys in the theme format below. Apply defaults only to absent required declarations. Previously configured font providers may continue to supply font resources. Theme values alone select the font family and appearance. Verify that retained values render after upgrade.

### REQ-UIK-013 Open the editor for the current project

When the operator runs `sdd ui theme`, SDD shall provide the local editor URL for the active theme in the configured UI folder after validating that file and binding the session to it.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a project with an SDD UI in `client` and a custom 16 px corner radius | the operator opens the editor through SDD | the CLI prints the editor URL · it opens one editor page with controls and sample showing the saved values from `client/design/theme.css`, including the 16 px radius |
| N1 | state | an initialized project with no configured UI | the operator opens the editor through SDD | exit 1 · SDD reports the missing UI setup · no editor URL · no theme file is created or edited |
| N2 | dependency | a configured UI whose theme file is missing or unreadable | the operator opens the editor through SDD | exit 1 · the error identifies the missing or unreadable file · no editor URL · the project is unchanged |
| N3 | access | an editor session for one project and a write request targeting a sibling project's theme | the request reaches the editor's theme operation | the request is refused · neither theme is changed |
| N4 | validation | a readable active theme whose light primary is `#FG6600` | the operator runs `sdd ui theme` | exit 1 · SDD names the file and invalid key · no editor URL or editable session · the file retains its bytes |
| B1 | boundary | a project with the default theme and zero customizations | the operator opens the editor through SDD | the editor displays the values in the active theme file · the theme bytes are unchanged |

### REQ-UIK-014 Save each theme edit automatically

When the operator completes a valid theme edit, SDD shall automatically save the change in the active theme file and report the save outcome.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an open editor and a dark primary color of `#111111` | the operator edits only the dark primary to `#FF6600` | the preview updates · the editor reports a successful save · the file holds the new dark primary and its previous light primary · reopening reads `#FF6600` |
| N1 | validation | an open editor with a saved name for the body font and a saved primary color | the operator enters `#FG6600` as the primary color | the editor identifies the invalid color · the active theme and sample retain the last valid color · no write is attempted |
| N2 | dependency | a theme file that becomes unwritable after the session starts | the operator completes a change from 16 px to 20 px | the editor shows the valid 20 px draft with a save error and unsaved status · the file retains its previous bytes |
| N3 | state | the editor loaded a theme and another process changed the file afterward | the editor attempts to save from its stale view | it reports a conflict and marks the draft unsaved · the intervening file bytes remain intact · further writes are refused until reload · reload shows the intervening file values |
| N4 | access | a write request outside the authorized editor session | the request tries to change the active primary value | the request is refused · no theme file changes |
| B1 | boundary | a saved primary of `#111111` | the operator rapidly completes edits to `#222222`, `#333333`, then `#444444` | the file and sample settle on `#444444` · any completion for an earlier revision leaves that value intact |
| S2 | state | an approved design | the operator saves a different primary color | the editor confirms the save · the design approval record retains its bytes · status names theme drift and check and SDD gates still apply REQ-UIK-003 and REQ-UIK-004 |

### REQ-UIK-015 Download the complete theme

When the operator downloads the theme, SDD shall provide an import-compatible file for the complete valid theme then shown in the sample, including unsaved edits.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | an active theme with distinct light and dark palettes, font settings, a custom radius, and two customized component states | the operator selects Download | the single downloaded file contains each customized and default value in both modes · the active theme file is unchanged |
| N1 | state | the editor did not load a theme | the operator attempts to download | the editor reports the missing theme · no file is offered or written |
| S2 | state | a valid 20 px radius draft is shown while the write is pending, has failed, or has encountered a stale-file conflict | the operator selects Download | the file contains the shown 20 px radius and the rest of that complete valid revision · Download leaves the pending or unsaved indicator and repo file untouched |
| B1 | boundary | a default-only active theme | the operator selects Download | a complete theme file is downloaded and can be imported without adding missing values |

- N/A validation: the download action takes no user-entered filename or theme value.
- N/A dependency: the editor exports the current valid revision locally and the browser handles saving the downloaded file.
- N/A access: the editor can export only the values loaded for its project under REQ-UIK-013.

### REQ-UIK-016 Import a theme into the active file

When the operator uploads a complete compatible theme file, SDD shall save its values as the active theme automatically and show those values in the editor.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | one project's exported theme and another project using the same theme schema | the operator uploads the file to the second project's editor | the target retains all exported declarations, including light/dark colors, shared defaults, a custom length key, and a font-family alias · its reopened editor and UI render them · the source theme is unchanged |
| N1 | validation | a file missing dark `--primary`, containing `#FG6600`, a duplicate declaration, a broken alias, or an `@import` | the operator uploads it | the editor identifies the offending key or rule · the file, current draft and sample are unchanged |
| N2 | dependency | an uploaded file cannot be read, or writing to the active theme fails | the upload is attempted | the editor reports the failure · the file, previous draft and sample remain intact |
| N3 | state | the active file has been changed by another process since the editor loaded it | the operator uploads a compatible theme | the editor reports a conflict · the intervening file, prior draft and sample remain intact · further writes require reload |
| N4 | access | a theme write outside the authorized editor session | the request tries to upload a compatible file | the request is refused · no theme file changes |
| B1 | boundary | the downloaded theme matches the active theme | the operator uploads it | the editor reports that the values already match · the file retains its bytes |
| S2 | state | an approved design and a compatible file with a different value | the operator imports it | the editor confirms the save · the design approval record retains its bytes · status names theme drift and check and SDD gates still apply REQ-UIK-003 and REQ-UIK-004 |
| S3 | state | a completed edit to light primary `#FF6600` is saving | the operator imports a valid theme with light primary `#0066FF` | the operations settle in submission order · the file and sample finish at `#0066FF` · the earlier edit completion cannot change the imported values or status |

#### Theme file contract

- Setup, update, open, edit, import and download share the shipped starter's key definitions, scopes and value types. The active CSS file contains the project values. A complete file has every required light, dark and shared declaration in its starter-defined scope. Upgrade may fill missing required declarations. Open and import report them as errors.
- Accept declarations and comments in the starter's `:root`, `.dark` and shared `@theme` scopes. Each key occurs once per applicable scope. Values must be valid for their key type, including native CSS colors, font stacks, typed lengths and numbers, alignments, and shadows. Allow references to defined theme keys that resolve to the right type in every applicable mode, including `--font-heading: var(--font-sans)`. Reject missing or cyclic references, unrecognized rules, external loading directives and resource URLs.
- A project may add custom properties with declared, supported theme value types in the theme file. Export and import carry those definitions, their values and references. The editor uses the declared value type for these controls. Required key definitions come from the starter.
- Completed valid edits and uploads save in order of submission. Draft edits update the sample immediately. An import replaces the shown theme when its save succeeds. Status follows the newest shown revision. Download captures that revision without waiting for the repo write. After a conflict the valid draft stays available for download until reload reads the current active file and starts a fresh session.

## Foundation and editor design evidence

Before implementing the editor, record foundation review, sample build, lint and gallery evidence in a fresh UI setup and an upgraded project with an approved custom theme. Change the light primary to `#FF6600` once and inspect the Ecommerce product list and detail default buttons, a reused styled block, and stock components. Prove light and dark palette changes, Georgia and changed text weight, spacing, borders, corners, shadows and default, hover, focus and disabled roles reach their corresponding samples. Introduce a local `#0066FF` default-action background separately in a feature page and a reused styled block, plus a local hover color in the stock button. The compliance check must identify each location, fail while those declarations remain, and pass when the values use shared theme keys. Preserve approved project files during update, then migrate any diagnosed overrides through the existing design review process.

Review and dogfood one editor page with top-bar actions and status, a mouse-resizable split whose panes adapt to viewport and divider size, a collapsible control tree and live samples of SDD components in both modes. Expand and collapse a group, edit a color inline, and complete font family, weight and alignment changes in a dialog. Check the preview and save status after each, reopen to verify persistence, and transfer the file to another project. Confirm that design drift from an editor write clears after explicit operator design approval.

## Known gaps
<!-- Behavior deliberately not handled, one line each. Required at prototype
(write "- None" if there are none). -->
