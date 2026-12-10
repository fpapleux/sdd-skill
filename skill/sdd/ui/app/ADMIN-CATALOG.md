# Admin screen catalog

Choose a screen purpose, review its options in the gallery, and record the selected composition and project slots.

## AI Chat App · Agents

### Agent canvas

Explore the agent relationship graph and edit its selected node.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/agents/agent-canvas/index.tsx`
- Gallery: [Agent canvas](/gallery/admin/ai-chat-app/agents/agent-canvas)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: canvas, inspector
- Cards: Source, agent and output nodes linked across the canvas, Selected node identity and note field
- Fields: Source, agent and output nodes linked across the canvas, Selected node identity and note field
- Actions: Select a graph node and update its inspector note.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: canvas, inspector
- States: ready, loading, empty, error
- Interactions: Select a graph node and update its inspector note.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Agent editor

Edit agent instructions, integrations and skills beside a test surface.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/agents/agent-editor/index.tsx`
- Gallery: [Agent editor](/gallery/admin/ai-chat-app/agents/agent-editor)
- Blocks: shared/detail-navigation, shared/composer, shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/labelled-switch-field
- Regions: settings, test, output
- Cards: Section tabs for Instructions, Integrations, Skills, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Fields: Section tabs for Instructions, Integrations, Skills, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Actions: Edit an instruction and submit a test prompt with that context.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: settings, test, output
- States: ready, loading, empty, error
- Interactions: Edit an instruction and submit a test prompt with that context.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Agent operations

Inspect execution activity, its selected trace and event timeline.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/agents/agent-operations/index.tsx`
- Gallery: [Agent operations](/gallery/admin/ai-chat-app/agents/agent-operations)
- Blocks: shared/run-and-approval-status, shared/tool-result-or-trace-panel, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: activity, trace, timeline
- Cards: Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail, Timestamp and result for the selected activity
- Fields: Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail, Timestamp and result for the selected activity
- Actions: Select a stage to inspect its trace and timestamped activity.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: activity, trace, timeline
- States: ready, loading, empty, error
- Interactions: Select a stage to inspect its trace and timestamped activity.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Agent workspace

Review an agent’s availability, configuration and recent activity.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/agents/agent-workspace/index.tsx`
- Gallery: [Agent workspace](/gallery/admin/ai-chat-app/agents/agent-workspace)
- Blocks: shared/detail-navigation, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/labelled-switch-field
- Regions: identity, settings, activity
- Cards: Agent identity and availability control, Section tabs for Configuration, Skills, Recent execution timestamps and results
- Fields: Agent identity and availability control, Section tabs for Configuration, Skills, Recent execution timestamps and results
- Actions: Update availability and switch configuration tabs.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: identity, settings, activity
- States: ready, loading, empty, error
- Interactions: Update availability and switch configuration tabs.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Api Platform

### Catalog and documentation

Compare model capabilities and inspect the selected model reference.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/api-platform/catalog-and-documentation/index.tsx`
- Gallery: [Catalog and documentation](/gallery/admin/ai-chat-app/api-platform/catalog-and-documentation)
- Blocks: shared/detail-navigation, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: models, documentation
- Cards: Search above model, context window and intended use columns, Section tabs for Quick start, Reference
- Fields: Search above model, context window and intended use columns, Section tabs for Quick start, Reference
- Actions: Search the comparison table, choose a model, and open its reference.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: models, documentation
- States: ready, loading, empty, error
- Interactions: Search the comparison table, choose a model, and open its reference.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Operations and review

Inspect a filtered request list and review its selected payload.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/api-platform/operations-and-review/index.tsx`
- Gallery: [Operations and review](/gallery/admin/ai-chat-app/api-platform/operations-and-review)
- Blocks: shared/asset-library-and-preview, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: requests
- Cards: Search and select requests beside the active preview
- Fields: Search and select requests beside the active preview
- Actions: Filter requests, select a row and inspect its payload.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: requests
- States: ready, loading, empty, error
- Interactions: Filter requests, select a row and inspect its payload.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Platform settings

Manage platform configuration by section.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/api-platform/platform-settings/index.tsx`
- Gallery: [Platform settings](/gallery/admin/ai-chat-app/api-platform/platform-settings)
- Blocks: shared/detail-navigation, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/labelled-switch-field
- Regions: settings
- Cards: Section tabs for Project, Organization, Credentials, Integrations
- Fields: Section tabs for Project, Organization, Credentials, Integrations
- Actions: Open project, organization, credential and integration tabs and edit local preferences.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: settings
- States: ready, loading, empty, error
- Interactions: Open project, organization, credential and integration tabs and edit local preferences.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Playground

Try a configured input beside the local output preview.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/api-platform/playground/index.tsx`
- Gallery: [Playground](/gallery/admin/ai-chat-app/api-platform/playground)
- Blocks: shared/composer, shared/artifact-pane, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: input, output
- Cards: Prompt followed by model, context and submit controls, Output preview with Receipt, Input representations
- Fields: Prompt followed by model, context and submit controls, Output preview with Receipt, Input representations
- Actions: Choose a model and send input to update the fixture output.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: input, output
- States: ready, loading, empty, error
- Interactions: Choose a model and send input to update the fixture output.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Usage and billing

Compare usage periods and inspect request activity and credits.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/api-platform/usage-and-billing/index.tsx`
- Gallery: [Usage and billing](/gallery/admin/ai-chat-app/api-platform/usage-and-billing)
- Blocks: shared/kpi-strip, shared/breakdown-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: period, metrics, activity
- Cards: Period selection above the active content, Period request count and credit spend, Request activity by purpose
- Fields: Period selection above the active content, Period request count and credit spend, Request activity by purpose
- Actions: Change the period to refresh totals and activity.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: period, metrics, activity
- States: ready, loading, empty, error
- Interactions: Change the period to refresh totals and activity.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Applications

### Generation pipeline

Review generation input, execution stages and selectable output drafts.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/applications/generation-pipeline/index.tsx`
- Gallery: [Generation pipeline](/gallery/admin/ai-chat-app/applications/generation-pipeline)
- Blocks: shared/composer, shared/run-and-approval-status, shared/asset-library-and-preview, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: prompt, stages, outputs
- Cards: Prompt followed by model, context and submit controls, Stage sequence with selected result and approval action, Search and select output drafts beside the active preview
- Fields: Prompt followed by model, context and submit controls, Stage sequence with selected result and approval action, Search and select output drafts beside the active preview
- Actions: Submit a local prompt, approve the run and select an output draft.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: prompt, stages, outputs
- States: ready, loading, empty, error
- Interactions: Submit a local prompt, approve the run and select an output draft.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Inspection or copilot

Inspect a customer record beside contextual observations.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/applications/inspection-or-copilot/index.tsx`
- Gallery: [Inspection or copilot](/gallery/admin/ai-chat-app/applications/inspection-or-copilot)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: record, observation
- Cards: Customer identity and renewal context, Observation and acknowledgement beside the record
- Fields: Customer identity and renewal context, Observation and acknowledgement beside the record
- Actions: Review the record and acknowledge its observation.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: record, observation
- States: ready, loading, empty, error
- Interactions: Review the record and acknowledge its observation.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Preview workspace

Preview mobile content beside its copy controls.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/applications/preview-workspace/index.tsx`
- Gallery: [Preview workspace](/gallery/admin/ai-chat-app/applications/preview-workspace)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: preview, controls
- Cards: Mobile frame and live headline, Editable headline beside preview
- Fields: Mobile frame and live headline, Editable headline beside preview
- Actions: Edit the heading to update the mobile preview.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: preview, controls
- States: ready, loading, empty, error
- Interactions: Edit the heading to update the mobile preview.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Composers

### General composer

Start a conversation with a model and optional context.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/composers/general-composer/index.tsx`
- Gallery: [General composer](/gallery/admin/ai-chat-app/composers/general-composer)
- Blocks: shared/composer, shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: prompt, receipt
- Cards: Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Fields: Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Actions: Send a prompt and read its local receipt.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: prompt, receipt
- States: ready, loading, empty, error
- Interactions: Send a prompt and read its local receipt.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Reference-led composer

Draft a prompt alongside selected research material.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/composers/reference-led-composer/index.tsx`
- Gallery: [Reference-led composer](/gallery/admin/ai-chat-app/composers/reference-led-composer)
- Blocks: shared/composer, shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: reference, prompt, receipt
- Cards: Reference selector and source excerpt, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Fields: Reference selector and source excerpt, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Actions: Switch source and submit a prompt with the chosen context.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: reference, prompt, receipt
- States: ready, loading, empty, error
- Interactions: Switch source and submit a prompt with the chosen context.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Task or workflow entry

Start from a task mode and editable starter prompt.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/composers/task-or-workflow-entry/index.tsx`
- Gallery: [Task or workflow entry](/gallery/admin/ai-chat-app/composers/task-or-workflow-entry)
- Blocks: shared/composer, shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: mode, prompt, transcript
- Cards: Task mode above its matching starter action, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Fields: Task mode above its matching starter action, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Actions: Select a task, apply its starter and send the prompt.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: mode, prompt, transcript
- States: ready, loading, empty, error
- Interactions: Select a task, apply its starter and send the prompt.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Conversations

### Artifact workspace

Work on a document alongside the conversation.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/conversations/artifact-workspace/index.tsx`
- Gallery: [Artifact workspace](/gallery/admin/ai-chat-app/conversations/artifact-workspace)
- Blocks: shared/message-thread, shared/composer, shared/artifact-pane, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: transcript, followUp, artifact
- Cards: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls, Draft artifact with Document, Markdown representations
- Fields: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls, Draft artifact with Document, Markdown representations
- Actions: Send a message and switch or expand the artifact representation.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: transcript, followUp, artifact
- States: ready, loading, empty, error
- Interactions: Send a message and switch or expand the artifact representation.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Conversation

Continue a transcript with a follow-up prompt.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/conversations/conversation/index.tsx`
- Gallery: [Conversation](/gallery/admin/ai-chat-app/conversations/conversation)
- Blocks: shared/message-thread, shared/composer, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: transcript, followUp
- Cards: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls
- Fields: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls
- Actions: Send a follow-up below the transcript.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: transcript, followUp
- States: ready, loading, empty, error
- Interactions: Send a follow-up below the transcript.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Execution conversation

Review tool results and approvals inline before queuing a follow-up.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/conversations/execution-conversation/index.tsx`
- Gallery: [Execution conversation](/gallery/admin/ai-chat-app/conversations/execution-conversation)
- Blocks: shared/message-thread, shared/run-and-approval-status, shared/tool-result-or-trace-panel, shared/composer, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: transcript, stages, result, followUp
- Cards: Chronological author, timestamp and message transcript, Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail, Prompt followed by model, context and submit controls
- Fields: Chronological author, timestamp and message transcript, Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail, Prompt followed by model, context and submit controls
- Actions: Inspect a stage, approve the draft or queue a follow-up.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: transcript, stages, result, followUp
- States: ready, loading, empty, error
- Interactions: Inspect a stage, approve the draft or queue a follow-up.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Review and continuation

Review versions at the affected draft and continue from the selected text.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/conversations/review-and-continuation/index.tsx`
- Gallery: [Review and continuation](/gallery/admin/ai-chat-app/conversations/review-and-continuation)
- Blocks: shared/artifact-pane, shared/version-and-change-review, shared/composer, shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: draft, revisions, followUp, transcript
- Cards: Current draft with Document representations, Revision picker, previous and current text, restore action, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Fields: Current draft with Document representations, Revision picker, previous and current text, restore action, Prompt followed by model, context and submit controls, Chronological author, timestamp and message transcript
- Actions: Restore a revision and continue the conversation with it as context.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: draft, revisions, followUp, transcript
- States: ready, loading, empty, error
- Interactions: Restore a revision and continue the conversation with it as context.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Documents And Research

### Authoring workspace

Write with conversation context and review draft versions.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/documents-and-research/authoring-workspace/index.tsx`
- Gallery: [Authoring workspace](/gallery/admin/ai-chat-app/documents-and-research/authoring-workspace)
- Blocks: shared/version-and-change-review, shared/message-thread, shared/composer, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: editor, revisions, transcript, prompt
- Cards: Editable document body, Revision picker, previous and current text, restore action, Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls
- Fields: Editable document body, Revision picker, previous and current text, restore action, Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls
- Actions: Edit the document, restore a revision or ask a follow-up.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: editor, revisions, transcript, prompt
- States: ready, loading, empty, error
- Interactions: Edit the document, restore a revision or ask a follow-up.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Evidence matrix

Compare claims against multiple sources and open a citation.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/documents-and-research/evidence-matrix/index.tsx`
- Gallery: [Evidence matrix](/gallery/admin/ai-chat-app/documents-and-research/evidence-matrix)
- Blocks: shared/evidence-comparison, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: matrix
- Cards: Claim rows, findings in source columns and selected reference
- Fields: Claim rows, findings in source columns and selected reference
- Actions: Select a finding to inspect its source reference.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: matrix
- States: ready, loading, empty, error
- Interactions: Select a finding to inspect its source reference.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Evidence reader

Read source evidence alongside its conversation.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/documents-and-research/evidence-reader/index.tsx`
- Gallery: [Evidence reader](/gallery/admin/ai-chat-app/documents-and-research/evidence-reader)
- Blocks: shared/message-thread, shared/composer, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: transcript, prompt, source
- Cards: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls, Document selector, source passage and citation
- Fields: Chronological author, timestamp and message transcript, Prompt followed by model, context and submit controls, Document selector, source passage and citation
- Actions: Choose a source and ask a question about its cited passage.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: transcript, prompt, source
- States: ready, loading, empty, error
- Interactions: Choose a source and ask a question about its cited passage.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Library

Search the document library and read the selected item.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/documents-and-research/library/index.tsx`
- Gallery: [Library](/gallery/admin/ai-chat-app/documents-and-research/library)
- Blocks: shared/asset-library-and-preview, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: library
- Cards: Search and select documents beside the active preview
- Fields: Search and select documents beside the active preview
- Actions: Search and select a document to read its source excerpt.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: library
- States: ready, loading, empty, error
- Interactions: Search and select a document to read its source excerpt.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Research brief

Write a research brief beside its ordered plan.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/documents-and-research/research-brief/index.tsx`
- Gallery: [Research brief](/gallery/admin/ai-chat-app/documents-and-research/research-brief)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: brief, plan
- Cards: Editable research question, Ordered research steps and add-step control
- Fields: Editable research question, Ordered research steps and add-step control
- Actions: Edit the brief and add a question to the ordered plan.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: brief, plan
- States: ready, loading, empty, error
- Interactions: Edit the brief and add a question to the ordered plan.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Skills

### Skill library

Find a skill and read its metadata and instructions.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/skills/skill-library/index.tsx`
- Gallery: [Skill library](/gallery/admin/ai-chat-app/skills/skill-library)
- Blocks: shared/asset-library-and-preview, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: skills
- Cards: Search and select skills beside the active preview
- Fields: Search and select skills beside the active preview
- Actions: Filter skills and select one to inspect its instructions.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: skills
- States: ready, loading, empty, error
- Interactions: Filter skills and select one to inspect its instructions.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Skills manager

Manage installed skills and recent additions.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/skills/skills-manager/index.tsx`
- Gallery: [Skills manager](/gallery/admin/ai-chat-app/skills/skills-manager)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu, shared/labelled-switch-field
- Regions: installed, recent
- Cards: Installed skill card with enablement switch, Recent skill card with enablement switch
- Fields: Installed skill card with enablement switch, Recent skill card with enablement switch
- Actions: Toggle a skill using its labelled enablement switch.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: installed, recent
- States: ready, loading, empty, error
- Interactions: Toggle a skill using its labelled enablement switch.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## AI Chat App · Workflows And Automations

### configuration form

Set the trigger and action for an automation.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/workflows-and-automations/configuration-form/index.tsx`
- Gallery: [configuration form](/gallery/admin/ai-chat-app/workflows-and-automations/configuration-form)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: trigger, action, save
- Cards: Trigger event, Action performed after the trigger, Save action and saved trigger/action summary
- Fields: Trigger event, Action performed after the trigger, Save action and saved trigger/action summary
- Actions: Select a trigger and an action, then save the local configuration.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: trigger, action, save
- States: ready, loading, empty, error
- Interactions: Select a trigger and an action, then save the local configuration.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### run history

Review automation runs by status and read their event trails.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/workflows-and-automations/run-history/index.tsx`
- Gallery: [run history](/gallery/admin/ai-chat-app/workflows-and-automations/run-history)
- Blocks: shared/detail-navigation, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: history
- Cards: Section tabs for Completed, Pending
- Fields: Section tabs for Completed, Pending
- Actions: Switch status tabs and inspect a run event.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: history
- States: ready, loading, empty, error
- Interactions: Switch status tabs and inspect a run event.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Run monitor

Monitor execution stages alongside the selected trace.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/workflows-and-automations/run-monitor/index.tsx`
- Gallery: [Run monitor](/gallery/admin/ai-chat-app/workflows-and-automations/run-monitor)
- Blocks: shared/run-and-approval-status, shared/tool-result-or-trace-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: stages, trace
- Cards: Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail
- Fields: Stage sequence with selected result and approval action, Selected stage input, result, duration and execution detail
- Actions: Select a stage to inspect its input, result and timing.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: stages, trace
- States: ready, loading, empty, error
- Interactions: Select a stage to inspect its input, result and timing.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Run review

Review agent output and make the editorial decision for a run.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/workflows-and-automations/run-review/index.tsx`
- Gallery: [Run review](/gallery/admin/ai-chat-app/workflows-and-automations/run-review)
- Blocks: shared/artifact-pane, shared/run-and-approval-status, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: results, decision
- Cards: Agent results with Draft, Citations representations, Stage sequence with selected result and approval action
- Fields: Agent results with Draft, Citations representations, Stage sequence with selected result and approval action
- Actions: Inspect the agent result and approve the pending draft.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: results, decision
- States: ready, loading, empty, error
- Interactions: Inspect the agent result and approve the pending draft.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Workflow builder

Configure a workflow step while its ordered workspace stays visible.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ai-chat-app/workflows-and-automations/workflow-builder/index.tsx`
- Gallery: [Workflow builder](/gallery/admin/ai-chat-app/workflows-and-automations/workflow-builder)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: steps, configuration
- Cards: Step selection above the active content, Selected step label and editable instruction
- Fields: Step selection above the active content, Selected step label and editable instruction
- Actions: Choose a step and update its saved instruction.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: steps, configuration
- States: ready, loading, empty, error
- Interactions: Choose a step and update its saved instruction.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Developers · Dev Tools

### Credential management

Manage API versions and masked keys for an environment.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/developers/dev-tools/credential-management/index.tsx`
- Gallery: [Credential management](/gallery/admin/developers/dev-tools/credential-management)
- Blocks: shared/form-section-card, shared/credential-summary, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: environment, credential
- Cards: Environment and API version controls above keys, Masked key suffix, active version, environment, state and revoke action
- Fields: Environment and API version controls above keys, Masked key suffix, active version, environment, state and revoke action
- Actions: Switch environment or revoke its gallery credential.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: environment, credential
- States: ready, loading, empty, error
- Interactions: Switch environment or revoke its gallery credential.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Event and log explorer

Filter developer events and inspect selected event details.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/developers/dev-tools/event-and-log-explorer/index.tsx`
- Gallery: [Event and log explorer](/gallery/admin/developers/dev-tools/event-and-log-explorer)
- Blocks: shared/filter-sidebar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: filters, events, details
- Cards: Severity and identity filters beside the event table, Time-stamped event table with selectable IDs, Separate selected-event details below the table
- Fields: Severity and identity filters beside the event table, Time-stamped event table with selectable IDs, Separate selected-event details below the table
- Actions: Filter by severity or event ID, then select an event to inspect its message.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: filters, events, details
- States: ready, loading, empty, error
- Interactions: Filter by severity or event ID, then select an event to inspect its message.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Usage overview

Review API traffic and endpoint usage for a selected period.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/developers/dev-tools/usage-overview/index.tsx`
- Gallery: [Usage overview](/gallery/admin/developers/dev-tools/usage-overview)
- Blocks: shared/kpi-strip, shared/breakdown-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: period, metrics, breakdown
- Cards: Date window control above usage metrics, Traffic, success and latency KPI cards, Endpoint traffic shares for the active period
- Fields: Date window control above usage metrics, Traffic, success and latency KPI cards, Endpoint traffic shares for the active period
- Actions: Select a period to update totals and the endpoint breakdown together.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: period, metrics, breakdown
- States: ready, loading, empty, error
- Interactions: Select a period to update totals and the endpoint breakdown together.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Webhook management

Inspect webhook endpoints, event subscriptions and delivery state.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/developers/dev-tools/webhook-management/index.tsx`
- Gallery: [Webhook management](/gallery/admin/developers/dev-tools/webhook-management)
- Blocks: shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: events, endpoints
- Cards: Subscription event filter above the endpoint table, Endpoint identity, URL, event, status and row control
- Fields: Subscription event filter above the endpoint table, Endpoint identity, URL, event, status and row control
- Actions: Filter by subscribed event and pause or resume an endpoint.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: events, endpoints
- States: ready, loading, empty, error
- Interactions: Filter by subscribed event and pause or resume an endpoint.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Ecommerce · Customers

### Customer editor

Edit identity, contact preferences, multiple addresses and masked payment methods.

- Template: `FormPage`
- Implementation: `components/compositions/admin/ecommerce/customers/customer-editor/index.tsx`
- Gallery: [Customer editor](/gallery/admin/ecommerce/customers/customer-editor)
- Blocks: ecommerce/customers/customer-account-and-contact-form, ecommerce/customers/customer-address-editor, ecommerce/customers/customer-saved-payment-methods, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/form-section-card, shared/labelled-switch-field, shared/repeating-field-group, shared/record-row-actions
- Regions: account, addresses, payment
- Cards: Separate identity, contacts, billing, repeated shipping and payment cards inside the form.
- Fields: Switch before its preference label, repeatable labelled address inputs and masked card numbers.
- Actions: Add and remove shipping addresses, change the default method and submit validated fields.
- Variants: Project-specific values and labels in the named regions.
- Slots: account, addresses, payment, action, submitLabel, receipt
- States: ready, loading, empty, error
- Interactions: Add and remove shipping addresses, change the default method and submit validated fields.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Customer list

Compare customer segments, lifetime value and recent purchases.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/customers/customer-list/index.tsx`
- Gallery: [Customer list](/gallery/admin/ecommerce/customers/customer-list)
- Blocks: shared/kpi-strip, ecommerce/customers/customer-filter-controls, ecommerce/customers/customer-summary-card, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/list-toolbar, shared/record-card
- Regions: metrics, controls, cards
- Cards: Metric strip above collection controls and account cards with identity first.
- Fields: Linked customer identity above contact, count, average and latest order.
- Actions: Combine segment, date and spend filters, then open a customer.
- Variants: Project-specific values and labels in the named regions.
- Slots: metrics, controls, cards
- States: ready, loading, empty, error
- Interactions: Combine segment, date and spend filters, then open a customer.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Customer record

Review purchase history, feedback and activity beside account and shipping details.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/customers/customer-record/index.tsx`
- Gallery: [Customer record](/gallery/admin/ecommerce/customers/customer-record)
- Blocks: shared/detail-navigation, ecommerce/dashboard/recent-orders, ecommerce/dashboard/activity-feed, ecommerce/customers/customer-details-panel, shared/record-detail-header, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/list-toolbar, shared/results-table, shared/event-timeline
- Regions: history with secondary account
- Cards: One active tab panel beside stacked account, contact and shipping cards.
- Fields: Labeled account details and contact values in the sidebar; tabs own history.
- Actions: Switch between purchases, reviews and activity; open a purchase.
- Variants: Project-specific values and labels in the named regions.
- Slots: history, account
- States: ready, loading, empty, error
- Interactions: Switch between purchases, reviews and activity; open a purchase.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

## Ecommerce · Dashboard

### Operational overview

Review period performance, fulfillment queues and the latest orders.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/ecommerce/dashboard/operational-overview/index.tsx`
- Gallery: [Operational overview](/gallery/admin/ecommerce/dashboard/operational-overview)
- Blocks: ecommerce/dashboard/kpi-summary, ecommerce/dashboard/fulfillment-breakdown, ecommerce/dashboard/recent-orders, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/kpi-strip, shared/breakdown-card, shared/list-toolbar, shared/results-table
- Regions: summary, fulfillment beside orders
- Cards: Period summary above sibling fulfillment and recent-order cards.
- Fields: Stage counts pair with progress and orders show linked ID before customer and amount.
- Actions: Search, page through recent orders and open an order.
- Variants: Project-specific values and labels in the named regions.
- Slots: summary, fulfillment, orders
- States: ready, loading, empty, error
- Interactions: Search, page through recent orders and open an order.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Performance and activity

Monitor changes in order flow alongside transactions and store events.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/ecommerce/dashboard/performance-and-activity/index.tsx`
- Gallery: [Performance and activity](/gallery/admin/ecommerce/dashboard/performance-and-activity)
- Blocks: ecommerce/dashboard/metric-sparkline-card, ecommerce/dashboard/fulfillment-breakdown, ecommerce/dashboard/recent-orders, ecommerce/dashboard/activity-feed, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/metric-card, shared/breakdown-card, shared/list-toolbar, shared/results-table, shared/event-timeline
- Regions: trend beside pipeline, transactions with secondary activity
- Cards: Trend and pipeline cards above transaction and activity cards.
- Fields: Transaction amounts stay at row end and timestamp precedes event context.
- Actions: Search transactions and open the linked sales record.
- Variants: Project-specific values and labels in the named regions.
- Slots: trend, pipeline, transactions, activity
- States: ready, loading, empty, error
- Interactions: Search transactions and open the linked sales record.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Revenue analysis

Compare sales across periods, channels and categories.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/ecommerce/dashboard/revenue-analysis/index.tsx`
- Gallery: [Revenue analysis](/gallery/admin/ecommerce/dashboard/revenue-analysis)
- Blocks: ecommerce/dashboard/kpi-summary, ecommerce/dashboard/comparison-chart, ecommerce/dashboard/channel-performance, ecommerce/dashboard/metric-sparkline-card, ecommerce/dashboard/category-breakdown, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/kpi-strip, shared/comparison-chart-card, shared/ranked-comparison, shared/metric-card, shared/breakdown-card
- Regions: metrics, comparison beside channels, trend beside categories
- Cards: Headline metric cards precede the comparison and ranked channel cards; compact trend and mix cards close the view.
- Fields: Compare current and prior values in grouped bars; quantities follow ranked channel names.
- Actions: Select a comparison period to update bars and total.
- Variants: Project-specific values and labels in the named regions.
- Slots: metrics, comparison, channels, trend, categories
- States: ready, loading, empty, error
- Interactions: Select a comparison period to update bars and total.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

## Ecommerce · Orders

### Fulfillment tracking

Review the current order stage before following its shipment.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/orders/fulfillment-tracking/index.tsx`
- Gallery: [Fulfillment tracking](/gallery/admin/ecommerce/orders/fulfillment-tracking)
- Blocks: ecommerce/orders/order-fulfillment-progress, ecommerce/orders/order-detail-summary, ecommerce/orders/order-context-panel, shared/record-detail-header, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/progress-milestones
- Regions: progress, summary with secondary context
- Cards: Progress card above order summary and linked record cards.
- Fields: Current milestone, identifiers, settlement, related customer and ship-to address.
- Actions: Follow the customer or shipment from the context card.
- Variants: Project-specific values and labels in the named regions.
- Slots: progress, summary, context
- States: ready, loading, empty, error
- Interactions: Follow the customer or shipment from the context card.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Order editor

Choose products with a persistent line summary, then enter delivery details.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/orders/order-editor/index.tsx`
- Gallery: [Order editor](/gallery/admin/ecommerce/orders/order-editor)
- Blocks: shared/step-navigation, ecommerce/orders/order-product-picker, ecommerce/orders/order-line-summary, shared/form-section-card, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/progress-milestones, shared/list-toolbar
- Regions: editor with secondary summary
- Cards: Product picker switches to delivery fields beside a persistent totals card.
- Fields: SKU, availability and unit price beside add; quantities directly above total.
- Actions: Search SKUs, add or adjust quantities, enter customer details and submit the order.
- Variants: Project-specific values and labels in the named regions.
- Slots: editor, summary
- States: ready, loading, empty, error
- Interactions: Search SKUs, add or adjust quantities, enter customer details and submit the order.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Orders table

Compare order totals and filter the queue by status, date and source.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/orders/orders-table/index.tsx`
- Gallery: [Orders table](/gallery/admin/ecommerce/orders/orders-table)
- Blocks: ecommerce/orders/order-list-controls, shared/results-table, shared/record-row-actions, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/list-toolbar
- Regions: controls, results
- Cards: Ungrouped collection and filter controls precede the comparison table.
- Fields: Linked ID, customer, stage badge, sortable currency total and local menu.
- Actions: Filter the queue, sort totals and open fulfillment through row actions.
- Variants: Project-specific values and labels in the named regions.
- Slots: controls, results
- States: ready, loading, empty, error
- Interactions: Filter the queue, sort totals and open fulfillment through row actions.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Sales order detail

Review the order lines, payment terms and support notes in context.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/orders/sales-order-detail/index.tsx`
- Gallery: [Sales order detail](/gallery/admin/ecommerce/orders/sales-order-detail)
- Blocks: ecommerce/orders/order-detail-summary, ecommerce/orders/order-line-summary, ecommerce/orders/order-context-panel, shared/notes-and-comments, shared/record-detail-header, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/event-timeline
- Regions: summary, lines with secondary context, terms beside notes
- Cards: Order summary precedes line items and related records; terms and notes follow.
- Fields: Quantity and currency amounts share a line; terms and timestamps remain labelled.
- Actions: Post an internal note and follow the related customer or shipment.
- Variants: Project-specific values and labels in the named regions.
- Slots: summary, lines, context, terms, notes
- States: ready, loading, empty, error
- Interactions: Post an internal note and follow the related customer or shipment.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Sales pipeline list

Work through dense order rows with the filter panel kept in view.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/orders/sales-pipeline-list/index.tsx`
- Gallery: [Sales pipeline list](/gallery/admin/ecommerce/orders/sales-pipeline-list)
- Blocks: shared/filter-sidebar, ecommerce/orders/order-list-controls, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/list-toolbar
- Regions: filters alongside records
- Cards: Filter card beside one results card with compact divided rows.
- Fields: Order number over customer and source; stage and total on its trailing edge.
- Actions: Combine the filters, reset the queue and open a matching order.
- Variants: Project-specific values and labels in the named regions.
- Slots: filters, records
- States: ready, loading, empty, error
- Interactions: Combine the filters, reset the queue and open a matching order.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Status board

Move orders between fulfillment queues while comparing totals within each stage.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/orders/status-board/index.tsx`
- Gallery: [Status board](/gallery/admin/ecommerce/orders/status-board)
- Blocks: ecommerce/orders/order-status-board, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions, shared/record-card, shared/stage-board
- Regions: board
- Cards: Order cards nest in counted stage panels, each with a header menu.
- Fields: Linked order ID above customer and total; menu in card header.
- Actions: Move an order using its own menu or sort a single stage by total.
- Variants: Project-specific values and labels in the named regions.
- Slots: board
- States: ready, loading, empty, error
- Interactions: Move an order using its own menu or sort a single stage by total.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Records wrap in their containing region; tables scroll horizontally.

## Ecommerce · Product detail

### Product information and stock

Reviewing one product's attributes and current stock by location.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/product-detail/product-information-and-stock/index.tsx`
- Gallery: [Product information and stock](/gallery/admin/ecommerce/product-detail/product-information-and-stock)
- Blocks: ecommerce/products/product-detail-tabs, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Identity and status in the header with actions on the right, then tabs. The general-information view places media and titled information cards in the main column, with a stock card beside them. Inside the stock card, the quantity summary sits above location rows.
- Cards: Distinct quantity summary card nested in stock card
- Fields: Read-only identity and status, location quantities beneath stock total
- Actions: Product header and section tabs
- Variants: Product information and stock
- Slots: media, information, stockSummary, locations, activity
- States: ready, loading, empty, error
- Interactions: Switch detail tabs and inspect location quantities
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

### Variant-focused overview

Reviewing and managing a product with several variants.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/product-detail/variant-focused-overview/index.tsx`
- Gallery: [Variant-focused overview](/gallery/admin/ecommerce/product-detail/variant-focused-overview)
- Blocks: ecommerce/products/product-detail-tabs, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Identity, status, and variant actions in the header, then tabs. Media sits beside stock metric cards and a lineup of variant cards. Selecting a variant updates the media focus and selected context.
- Cards: Variant controls alongside stock metrics
- Fields: Variant labels, selected media and quantities
- Actions: Product header and variant lineup
- Variants: Variant-focused overview
- Slots: media, stockMetrics, variantLineup, activity
- States: ready, loading, empty, error
- Interactions: Select a variant to change media and stock context
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

## Ecommerce · Product edit

### Grouped product editor

Editing multiple areas of a product in one view.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/product-edit/grouped-product-editor/index.tsx`
- Gallery: [Grouped product editor](/gallery/admin/ecommerce/product-edit/grouped-product-editor)
- Blocks: ecommerce/products/product-basics-form, ecommerce/products/product-pricing-form, ecommerce/products/product-variant-editor, shared/labelled-switch-field, shared/amount-field, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Save and draft actions in the header. Main content groups identity, media, and variants in cards. A secondary column holds pricing and related settings.
- Cards: Identity, media and variants as sibling cards; pricing and settings separately
- Fields: Switch before label; related currency fields grouped
- Actions: Save and draft in page header
- Variants: Grouped product editor
- Slots: identity, media, variants, pricing, settings
- States: ready, loading, empty, error
- Interactions: Edit identity, media, variants, stock and pricing; save or save draft
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

### Product setup wizard

Guiding the operator through a longer product setup or edit.

- Template: `FormPage`
- Implementation: `components/compositions/admin/ecommerce/product-edit/product-setup-wizard/index.tsx`
- Gallery: [Product setup wizard](/gallery/admin/ecommerce/product-edit/product-setup-wizard)
- Blocks: ecommerce/products/product-wizard-step, ecommerce/products/product-basics-form, ecommerce/products/product-pricing-form, ecommerce/products/product-variant-editor, shared/amount-field, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Step progress precedes the active form section. Each step groups related fields and uses shared step navigation.
- Cards: One field group at a time beneath progress
- Fields: Labelled fields in each step, persistent values
- Actions: Back and next below step; save on final step
- Variants: Product setup wizard
- Slots: steps, step, onStep, onFinish, children
- States: ready, loading, empty, error
- Interactions: Edit fields, move backward or forward preserving values, save on the last step
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

## Ecommerce · Product list

### Catalog performance grid

Reviewing catalog performance while browsing products.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/product-list/catalog-performance-grid/index.tsx`
- Gallery: [Catalog performance grid](/gallery/admin/ecommerce/product-list/catalog-performance-grid)
- Blocks: ecommerce/products/product-filter-panel, ecommerce/products/inventory-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Header action, KPI strip, then search and filters above product cards. Each card combines product media and identity with a panel for the selected product's metrics.
- Cards: Metric group above grid; metrics inside selected product card
- Fields: Product metrics grouped below identity
- Actions: Page header and local metrics action
- Variants: Catalog performance grid
- Slots: kpis, filters, cards
- States: ready, loading, empty, error
- Interactions: Filter cards and select a product to view its metrics
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

### Filter sidebar with compact rows

Merchandising tasks that depend on several filters at once.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/product-list/filter-sidebar-with-compact-rows/index.tsx`
- Gallery: [Filter sidebar with compact rows](/gallery/admin/ecommerce/product-list/filter-sidebar-with-compact-rows)
- Blocks: ecommerce/products/product-filter-panel, shared/record-identity-cell, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Persistent filter panel beside compact product rows. Place result count above the rows and group product identity and attributes within each row.
- Cards: Filter panel beside compact separated rows
- Fields: Linked identity before attributes and stock
- Actions: Page header, filter reset and row links
- Variants: Filter sidebar with compact rows
- Slots: filters, count, rows
- States: ready, loading, empty, error
- Interactions: Combine filters and price limit, reset filters, follow a compact row
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

### Inventory card grid

Scanning inventory by product image and seeing stock and pricing together.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/product-list/inventory-card-grid/index.tsx`
- Gallery: [Inventory card grid](/gallery/admin/ecommerce/product-list/inventory-card-grid)
- Blocks: ecommerce/products/product-filter-panel, ecommerce/products/inventory-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Header action and filter toolbar above a grid. Each card groups image and product identity, status and channel tags, then pricing, stock, variant count, and actions.
- Cards: One card per product
- Fields: Media, linked identity, channel/status, price, quantity, variants
- Actions: Page header and card footer
- Variants: Inventory card grid
- Slots: filters, cards
- States: ready, loading, empty, error
- Interactions: Search or filter cards, open a record, manage inventory
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Grid regions stack in source order on narrow screens.

### Thumbnail table

Comparing products across several attributes.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/product-list/thumbnail-table/index.tsx`
- Gallery: [Thumbnail table](/gallery/admin/ecommerce/product-list/thumbnail-table)
- Blocks: ecommerce/products/product-list-table, ecommerce/products/product-filter-panel, shared/record-identity-cell, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: Header action, collection tabs, search and filter toolbar, then a sortable table. The first cell groups the thumbnail and linked product name. Attribute columns follow, with row actions at the end.
- Cards: No card around collection navigation
- Fields: Linked thumbnail before name, configurable middle columns, actions last
- Actions: Page header and row end
- Variants: Catalog or warehouse attribute columns
- Slots: rows, attributes, actions, collections, collection, onCollection, toolbar, sort, onSort
- States: ready, loading, empty, error
- Interactions: Collection controls, search, filters, attribute sorting, column visibility, record links and row actions
- Keyboard: Tab through controls in reading order; Enter or Space activates actions.
- Responsive: Table scrolls horizontally while preserving identity and action columns.

## Ecommerce · Shipments

### Shipment queue

Find a shipment by delivery state, date, service and carrier.

- Template: `ListPage`
- Implementation: `components/compositions/admin/ecommerce/shipments/shipment-queue/index.tsx`
- Gallery: [Shipment queue](/gallery/admin/ecommerce/shipments/shipment-queue)
- Blocks: ecommerce/shipments/shipment-filter-controls, ecommerce/shipments/shipment-status-row, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/list-toolbar
- Regions: controls, shipments
- Cards: Filters above one dispatch card containing timestamped shipment rows.
- Fields: Carrier and service under the linked ID; latest scan, date and status follow.
- Actions: Combine service and carrier filters, search by shipment ID and open its timeline.
- Variants: Project-specific values and labels in the named regions.
- Slots: controls, shipments
- States: ready, loading, empty, error
- Interactions: Combine service and carrier filters, search by shipment ID and open its timeline.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Shipment tracking detail

Check carrier, ETA, route and current stage before reading the scan history.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/ecommerce/shipments/shipment-tracking-detail/index.tsx`
- Gallery: [Shipment tracking detail](/gallery/admin/ecommerce/shipments/shipment-tracking-detail)
- Blocks: ecommerce/shipments/shipment-tracking-summary, ecommerce/shipments/shipment-progress, ecommerce/shipments/shipment-activity-timeline, shared/record-detail-header, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/progress-milestones, shared/event-timeline
- Regions: tracking beside progress, timeline
- Cards: Route and milestone cards precede a full-width event timeline.
- Fields: ETA before route fields; milestones in sequence, scans reverse chronological.
- Actions: Read the current milestone, then open the header action to edit the shipping label.
- Variants: Project-specific values and labels in the named regions.
- Slots: tracking, progress, timeline
- States: ready, loading, empty, error
- Interactions: Read the current milestone, then open the header action to edit the shipping label.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

### Shipping label editor

Prepare a shipping label with route, package measurements and handling notes.

- Template: `FormPage`
- Implementation: `components/compositions/admin/ecommerce/shipments/shipping-label-editor/index.tsx`
- Gallery: [Shipping label editor](/gallery/admin/ecommerce/shipments/shipping-label-editor)
- Blocks: ecommerce/shipments/shipping-label-form-section, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/form-section-card
- Regions: route, packageDetails, notes
- Cards: Routing, package and notes cards in submission order.
- Fields: Origin and destination before weight with units and freeform instructions.
- Actions: Edit package and address fields, validate required inputs and create the label.
- Variants: Project-specific values and labels in the named regions.
- Slots: route, packageDetails, notes, action, submitLabel, receipt
- States: ready, loading, empty, error
- Interactions: Edit package and address fields, validate required inputs and create the label.
- Keyboard: Tab follows region order; buttons and menu items support keyboard activation.
- Responsive: Side-by-side regions stack in reading order on narrow screens.

## Original · Dashboards

### Executive overview

Review organizational performance and trends across teams.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/original/dashboards/executive-overview/index.tsx`
- Gallery: [Executive overview](/gallery/admin/original/dashboards/executive-overview)
- Blocks: shared/kpi-strip, shared/comparison-chart-card, shared/breakdown-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: summary, trend, allocation
- Cards: Metric cards for Active members, Projects, Completed tasks, Delivery trend grouped by period with previous-period comparison, Separate team contribution card beside the trend
- Fields: Metric cards for Active members, Projects, Completed tasks, Delivery trend grouped by period with previous-period comparison, Separate team contribution card beside the trend
- Actions: Change the trend period to compare delivery against the prior period.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: summary, trend, allocation
- States: ready, loading, empty, error
- Interactions: Change the trend period to compare delivery against the prior period.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Metrics and activity

Track team volume and inspect recent work.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/original/dashboards/metrics-and-activity/index.tsx`
- Gallery: [Metrics and activity](/gallery/admin/original/dashboards/metrics-and-activity)
- Blocks: shared/kpi-strip, shared/comparison-chart-card, shared/list-toolbar, shared/results-table, shared/record-row-actions, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: metrics, trend, recent
- Cards: Metric cards for Active members, Projects, Completed tasks, Completed work grouped by period with previous-period comparison, Activity table with Owner, Team and row actions
- Fields: Metric cards for Active members, Projects, Completed tasks, Completed work grouped by period with previous-period comparison, Activity table with Owner, Team and row actions
- Actions: Change the chart period and filter activity by status.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: metrics, trend, recent
- States: ready, loading, empty, error
- Interactions: Change the chart period and filter activity by status.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Original · Settings

### Billing and plan management

Review billing details, change plans and inspect included features.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/original/settings/billing-and-plan-management/index.tsx`
- Gallery: [Billing and plan management](/gallery/admin/original/settings/billing-and-plan-management)
- Blocks: settings/settings-navigation, shared/form-section-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, payment, plan
- Cards: Links to general, billing, connected apps and notifications with current page identified, Payment details with Method, Invoice email, Billing cycle, Current plan and features above the local plan control
- Fields: Links to general, billing, connected apps and notifications with current page identified, Payment details with Method, Invoice email, Billing cycle, Current plan and features above the local plan control
- Actions: Choose a plan to update its price and included seats.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, payment, plan
- States: ready, loading, empty, error
- Interactions: Choose a plan to update its price and included seats.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Connected apps

Review linked applications and change their connections.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/original/settings/connected-apps/index.tsx`
- Gallery: [Connected apps](/gallery/admin/original/settings/connected-apps)
- Blocks: settings/settings-navigation, settings/integration-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, calendar, storage
- Cards: Links to general, billing, connected apps and notifications with current page identified, Integration identity, description, connection state and action for Studio calendar, Integration identity, description, connection state and action for Archive drive
- Fields: Links to general, billing, connected apps and notifications with current page identified, Integration identity, description, connection state and action for Studio calendar, Integration identity, description, connection state and action for Archive drive
- Actions: Connect or disconnect an application and inspect its updated state.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, calendar, storage
- States: ready, loading, empty, error
- Interactions: Connect or disconnect an application and inspect its updated state.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Notification preferences

Manage workspace notification channels.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/original/settings/notification-preferences/index.tsx`
- Gallery: [Notification preferences](/gallery/admin/original/settings/notification-preferences)
- Blocks: settings/settings-navigation, settings/preference-group, shared/labelled-switch-field, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, channels
- Cards: Links to general, billing, connected apps and notifications with current page identified, Labelled channel switches, help, section save action and result
- Fields: Links to general, billing, connected apps and notifications with current page identified, Labelled channel switches, help, section save action and result
- Actions: Toggle email or in-app notifications with the keyboard and save.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, channels
- States: ready, loading, empty, error
- Interactions: Toggle email or in-app notifications with the keyboard and save.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Settings form

Manage workspace identity and locale from a named settings section.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/original/settings/settings-form/index.tsx`
- Gallery: [Settings form](/gallery/admin/original/settings/settings-form)
- Blocks: settings/settings-navigation, shared/form-section-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, fields
- Cards: Links to general, billing, connected apps and notifications with current page identified, Workspace title and locale fields above section save action
- Fields: Links to general, billing, connected apps and notifications with current page identified, Workspace title and locale fields above section save action
- Actions: Navigate settings sections, edit workspace name and locale, and save.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, fields
- States: ready, loading, empty, error
- Interactions: Navigate settings sections, edit workspace name and locale, and save.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Original · Users And Tasks

### Task table

Compare assignments by status, priority and owner.

- Template: `ListPage`
- Implementation: `components/compositions/admin/original/users-and-tasks/task-table/index.tsx`
- Gallery: [Task table](/gallery/admin/original/users-and-tasks/task-table)
- Blocks: shared/list-toolbar, shared/results-table, shared/record-row-actions, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: tasks
- Cards: Task table with Priority, Assignee and row actions
- Fields: Task table with Priority, Assignee and row actions
- Actions: Search tasks, filter status, sort priority and open task details.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: tasks
- States: ready, loading, empty, error
- Interactions: Search tasks, filter status, sort priority and open task details.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### User directory table

Find members by identity, role and membership status.

- Template: `ListPage`
- Implementation: `components/compositions/admin/original/users-and-tasks/user-directory-table/index.tsx`
- Gallery: [User directory table](/gallery/admin/original/users-and-tasks/user-directory-table)
- Blocks: shared/list-toolbar, shared/results-table, shared/record-row-actions, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: directory
- Cards: Member table with Email, Role and row actions
- Fields: Member table with Email, Role and row actions
- Actions: Filter users, sort roles or open a user from the row actions.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: directory
- States: ready, loading, empty, error
- Interactions: Filter users, sort roles or open a user from the row actions.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Pages · Auth

### Recovery card

Enter the email address associated with your account to request recovery.

- Template: `AuthPage`
- Implementation: `components/compositions/admin/pages/auth/recovery-card/index.tsx`
- Gallery: [Recovery card](/gallery/admin/pages/auth/recovery-card)
- Blocks: shared/account-access-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: access
- Cards: Labelled email fields, primary submit, validation and related navigation
- Fields: Labelled email fields, primary submit, validation and related navigation
- Actions: Submit the labelled account fields or follow the related account link.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: access
- States: ready, loading, empty, error
- Interactions: Submit the labelled account fields or follow the related account link.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Registration card

Create a workspace account with a display name, email and password.

- Template: `AuthPage`
- Implementation: `components/compositions/admin/pages/auth/registration-card/index.tsx`
- Gallery: [Registration card](/gallery/admin/pages/auth/registration-card)
- Blocks: shared/account-access-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: access
- Cards: Labelled account fields, primary submit, validation and related navigation
- Fields: Labelled account fields, primary submit, validation and related navigation
- Actions: Submit the labelled account fields or follow the related account link.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: access
- States: ready, loading, empty, error
- Interactions: Submit the labelled account fields or follow the related account link.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Sign-in card

Enter your email and password to access the workspace.

- Template: `AuthPage`
- Implementation: `components/compositions/admin/pages/auth/sign-in-card/index.tsx`
- Gallery: [Sign-in card](/gallery/admin/pages/auth/sign-in-card)
- Blocks: shared/account-access-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: access
- Cards: Labelled account fields, primary submit, validation and related navigation
- Fields: Labelled account fields, primary submit, validation and related navigation
- Actions: Submit the labelled account fields or follow the related account link.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: access
- States: ready, loading, empty, error
- Interactions: Submit the labelled account fields or follow the related account link.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Pages · Errors

### Access or missing page

Explain an access restriction or missing page and provide a route back.

- Template: `AuthPage`
- Implementation: `components/compositions/admin/pages/errors/access-or-missing-page/index.tsx`
- Gallery: [Access or missing page](/gallery/admin/pages/errors/access-or-missing-page)
- Blocks: shared/status-and-recovery-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: example, recovery
- Cards: Gallery status selection for 404, 401, 403, Centered status, explanation and context-specific recovery action
- Fields: Gallery status selection for 404, 401, 403, Centered status, explanation and context-specific recovery action
- Actions: Select a status and follow its recovery action.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: example, recovery
- States: ready, loading, empty, error
- Interactions: Select a status and follow its recovery action.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Service failure or maintenance

Review service interruptions and run the appropriate recovery action.

- Template: `AuthPage`
- Implementation: `components/compositions/admin/pages/errors/service-failure-or-maintenance/index.tsx`
- Gallery: [Service failure or maintenance](/gallery/admin/pages/errors/service-failure-or-maintenance)
- Blocks: shared/status-and-recovery-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: example, recovery
- Cards: Gallery status selection for 500, 503, Centered status, explanation and context-specific recovery action
- Fields: Gallery status selection for 500, 503, Centered status, explanation and context-specific recovery action
- Actions: Select a status and follow its recovery action.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: example, recovery
- States: ready, loading, empty, error
- Interactions: Select a status and follow its recovery action.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Payment Processor · Customers

### Account billing

Review a customer’s payment method alongside invoices and account balance.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/customers/account-billing/index.tsx`
- Gallery: [Account billing](/gallery/admin/payment-processor/customers/account-billing)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: account, methods, invoices
- Cards: Lantern Studio with Billing contact, Open balance, Plan, Default payment method with Type, Number, Expiry, Lantern invoices with Invoice, Client, Amount, Due, status
- Fields: Lantern Studio with Billing contact, Open balance, Plan, Default payment method with Type, Number, Expiry, Lantern invoices with Invoice, Client, Amount, Due, status
- Actions: Open an invoice to review its line-item summary.
- Variants: Bind project records and permitted actions to the account, methods, invoices slots.
- Slots: account, methods, invoices
- States: ready, loading, empty, error
- Interactions: Open an invoice to review its line-item summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Billing customer list

Compare billing customers by open balance, contact and plan.

- Template: `ListPage`
- Implementation: `components/compositions/admin/payment-processor/customers/billing-customer-list/index.tsx`
- Gallery: [Billing customer list](/gallery/admin/payment-processor/customers/billing-customer-list)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: customers
- Cards: Billing customers with Account, Contact, Balance, Plan, status
- Fields: Billing customers with Account, Contact, Balance, Plan, status
- Actions: Filter billing accounts by status or search the contact name.
- Variants: Bind project records and permitted actions to the customers slots.
- Slots: customers
- States: ready, loading, empty, error
- Interactions: Filter billing accounts by status or search the contact name.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Client portfolio

Review client engagements with their billing terms and project payments.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/customers/client-portfolio/index.tsx`
- Gallery: [Client portfolio](/gallery/admin/payment-processor/customers/client-portfolio)
- Blocks: shared/list-toolbar, shared/results-table, shared/form-section-card, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: client, work, payments
- Cards: Cedar Assembly with Account lead, Terms, Balance, Engagements with Project, Owner, Fee, status, Payment history in timestamp order
- Fields: Cedar Assembly with Account lead, Terms, Balance, Engagements with Project, Owner, Fee, status, Payment history in timestamp order
- Actions: Select an engagement to inspect its billing scope.
- Variants: Bind project records and permitted actions to the client, work, payments slots.
- Slots: client, work, payments
- States: ready, loading, empty, error
- Interactions: Select an engagement to inspect its billing scope.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Enterprise account

Review organization-wide billing and related cost centers.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/customers/enterprise-account/index.tsx`
- Gallery: [Enterprise account](/gallery/admin/payment-processor/customers/enterprise-account)
- Blocks: shared/kpi-strip, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: organization, metrics, units
- Cards: Cedar Assembly Group with Agreement, Contract owner, Renewal, Metric cards for Contract value, Cost centers, Seats, Cost centers with Unit, Billing owner, Seats, status
- Fields: Cedar Assembly Group with Agreement, Contract owner, Renewal, Metric cards for Contract value, Cost centers, Seats, Cost centers with Unit, Billing owner, Seats, status
- Actions: Search related cost centers and inspect a unit’s billing owner.
- Variants: Bind project records and permitted actions to the organization, metrics, units slots.
- Slots: organization, metrics, units
- States: ready, loading, empty, error
- Interactions: Search related cost centers and inspect a unit’s billing owner.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Payment Processor · Dashboard

### Account overview

Monitor available funds, processing volume and payment-method mix.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/dashboard/account-overview/index.tsx`
- Gallery: [Account overview](/gallery/admin/payment-processor/dashboard/account-overview)
- Blocks: shared/kpi-strip, shared/comparison-chart-card, shared/breakdown-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: balances, volume, methods
- Cards: Metric cards for Available balance, In transit, Pending fees, Processing volume with period control and current/prior series, Payment methods by Card, Bank transfer, Wallet
- Fields: Metric cards for Available balance, In transit, Pending fees, Processing volume with period control and current/prior series, Payment methods by Card, Bank transfer, Wallet
- Actions: Select a volume comparison period to update chart totals.
- Variants: Bind project records and permitted actions to the balances, volume, methods slots.
- Slots: balances, volume, methods
- States: ready, loading, empty, error
- Interactions: Select a volume comparison period to update chart totals.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Live operations

Follow payment events beside processor health, risk exceptions and routing.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/dashboard/live-operations/index.tsx`
- Gallery: [Live operations](/gallery/admin/payment-processor/dashboard/live-operations)
- Blocks: shared/form-section-card, shared/event-timeline, shared/activity-and-health-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: events, health, risk, routing
- Cards: Payment events in timestamp order, Processor health with Operational status and expandable events, Risk exceptions with 1 review status and expandable events, Routing context with Cards, Bank transfers, Fallback
- Fields: Payment events in timestamp order, Processor health with Operational status and expandable events, Risk exceptions with 1 review status and expandable events, Routing context with Cards, Bank transfers, Fallback
- Actions: Expand a processor or risk event for routing details.
- Variants: Bind project records and permitted actions to the events, health, risk, routing slots.
- Slots: events, health, risk, routing
- States: ready, loading, empty, error
- Interactions: Expand a processor or risk event for routing details.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Performance analytics

Compare conversion and payment volume across reporting periods and markets.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/dashboard/performance-analytics/index.tsx`
- Gallery: [Performance analytics](/gallery/admin/payment-processor/dashboard/performance-analytics)
- Blocks: shared/form-section-card, shared/kpi-strip, shared/breakdown-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: period, metrics, countries, funnel
- Cards: Period selection above headline metrics, Approval rate, volume and completed charges, Market contribution by country, Captured, abandoned and declined checkouts
- Fields: Period selection above headline metrics, Approval rate, volume and completed charges, Market contribution by country, Captured, abandoned and declined checkouts
- Actions: Select a reporting period to refresh headline metrics and country comparisons.
- Variants: Bind project records and permitted actions to the period, metrics, countries, funnel slots.
- Slots: period, metrics, countries, funnel
- States: ready, loading, empty, error
- Interactions: Select a reporting period to refresh headline metrics and country comparisons.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Payment Processor · Developers

### Delivery simulation

Configure a simulated webhook delivery and inspect the resulting attempts.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/developers/delivery-simulation/index.tsx`
- Gallery: [Delivery simulation](/gallery/admin/payment-processor/developers/delivery-simulation)
- Blocks: shared/form-section-card, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: config, results
- Cards: Test event, response selector and local run action, Run identifier with event, result and HTTP response
- Fields: Test event, response selector and local run action, Run identifier with event, result and HTTP response
- Actions: Choose an event and simulated response, then run to append a delivery result.
- Variants: Bind project records and permitted actions to the config, results slots.
- Slots: config, results
- States: ready, loading, empty, error
- Interactions: Choose an event and simulated response, then run to append a delivery result.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Payment workflow

Inspect a test payment as it passes through authorization and settlement.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/developers/payment-workflow/index.tsx`
- Gallery: [Payment workflow](/gallery/admin/payment-processor/developers/payment-workflow)
- Blocks: shared/run-and-approval-status, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: workflow, context
- Cards: Ordered stages with a simulated approval action, Selected event identity, status, result and payment reference
- Fields: Ordered stages with a simulated approval action, Selected event identity, status, result and payment reference
- Actions: Select a stage or approve the pending test authorization to update its event and settlement status.
- Variants: Bind project records and permitted actions to the workflow, context slots.
- Slots: workflow, context
- States: ready, loading, empty, error
- Interactions: Select a stage or approve the pending test authorization to update its event and settlement status.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Webhook setup

Inspect test endpoints and choose their subscribed payment events.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/developers/webhook-setup/index.tsx`
- Gallery: [Webhook setup](/gallery/admin/payment-processor/developers/webhook-setup)
- Blocks: shared/selection-and-detail-panes, shared/labelled-switch-field, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: endpoints
- Cards: Endpoint URL beside subscribed event switches
- Fields: Endpoint URL beside subscribed event switches
- Actions: Select the endpoint and toggle an event subscription in its detail pane.
- Variants: Bind project records and permitted actions to the endpoints slots.
- Slots: endpoints
- States: ready, loading, empty, error
- Interactions: Select the endpoint and toggle an event subscription in its detail pane.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Payment Processor · Invoices

### Collections workspace

Review an overdue invoice, apply a local adjustment and follow collection activity.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/collections-workspace/index.tsx`
- Gallery: [Collections workspace](/gallery/admin/payment-processor/invoices/collections-workspace)
- Blocks: shared/form-section-card, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: balance, adjustment, activity
- Cards: Original amount, current balance and collection status, Credit action scoped to the outstanding amount, Collection activity includes newly applied balance credits
- Fields: Original amount, current balance and collection status, Credit action scoped to the outstanding amount, Collection activity includes newly applied balance credits
- Actions: Enter an adjustment within the outstanding balance to update the balance and history.
- Variants: Bind project records and permitted actions to the balance, adjustment, activity slots.
- Slots: balance, adjustment, activity
- States: ready, loading, empty, error
- Interactions: Enter an adjustment within the outstanding balance to update the balance and history.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Document and payment context

Read the issued invoice with its payment method and settlement history.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/document-and-payment-context/index.tsx`
- Gallery: [Document and payment context](/gallery/admin/payment-processor/invoices/document-and-payment-context)
- Blocks: shared/results-table, shared/activity-and-health-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: document, payment
- Cards: Invoice document with line-item amount and total, Payment context with Paid status and expandable events
- Fields: Invoice document with line-item amount and total, Payment context with Paid status and expandable events
- Actions: Inspect payment events and their processor context.
- Variants: Bind project records and permitted actions to the document, payment slots.
- Slots: document, payment
- States: ready, loading, empty, error
- Interactions: Inspect payment events and their processor context.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Form and preview

Edit invoice fields alongside a live document preview.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/form-and-preview/index.tsx`
- Gallery: [Form and preview](/gallery/admin/payment-processor/invoices/form-and-preview)
- Blocks: shared/form-section-card, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/repeating-field-group
- Regions: parties, items, settlement, preview
- Cards: Sender identity and billing recipient, Service description, quantity and unit rate, Due date and calculated USD balance, Live invoice document mirrors sender, client, due date, service and total
- Fields: Sender identity and billing recipient, Repeatable service lines with description, quantity and unit rate., Due date and calculated USD balance, Live invoice document mirrors sender, client, due date, service and total
- Actions: Edit quantities and rate to recalculate the balance. Save the validated draft., Add or remove invoice lines and recalculate the balance.
- Variants: Bind project records and permitted actions to the parties, items, settlement, preview slots.
- Slots: form, parties, items, settlement, preview
- States: ready, loading, empty, error
- Interactions: Edit quantities and rate to recalculate the balance. Save the validated draft.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Invoice overview

Review receivables and overdue exposure above the invoice register.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/invoice-overview/index.tsx`
- Gallery: [Invoice overview](/gallery/admin/payment-processor/invoices/invoice-overview)
- Blocks: shared/kpi-strip, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions
- Regions: metrics, invoices
- Cards: Metric cards for Outstanding, Overdue, Collected, Invoices with Invoice, Client, Amount, Due, status
- Fields: Metric cards for Outstanding, Overdue, Collected, Invoices with Invoice, Client, Amount, Due, status
- Actions: Filter invoice results by status or open an invoice summary., Open the row action menu and choose View invoice details.
- Variants: Bind project records and permitted actions to the metrics, invoices slots.
- Slots: metrics, invoices
- States: ready, loading, empty, error
- Interactions: Filter invoice results by status or open an invoice summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Invoice table

Scan invoice numbers, customer balances, due dates and payment status.

- Template: `ListPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/invoice-table/index.tsx`
- Gallery: [Invoice table](/gallery/admin/payment-processor/invoices/invoice-table)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions
- Regions: invoices
- Cards: Invoices with Invoice, Client, Amount, Due, status
- Fields: Invoices with Invoice, Client, Amount, Due, status
- Actions: Sort invoices by amount or search for a client., Open the row action menu and choose View invoice details.
- Variants: Bind project records and permitted actions to the invoices slots.
- Slots: invoices
- States: ready, loading, empty, error
- Interactions: Sort invoices by amount or search for a client.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Sectioned draft

Prepare the invoice in sender, client, line-item and settlement sections.

- Template: `FormPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/sectioned-draft/index.tsx`
- Gallery: [Sectioned draft](/gallery/admin/payment-processor/invoices/sectioned-draft)
- Blocks: shared/form-section-card, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/repeating-field-group
- Regions: parties, items, settlement
- Cards: Sender identity and billing recipient, Service description, quantity and unit rate, Due date and calculated USD balance
- Fields: Sender identity and billing recipient, Repeatable service lines with description, quantity and unit rate., Due date and calculated USD balance
- Actions: Edit quantities and rate to recalculate the balance. Save the validated draft., Add or remove invoice lines and recalculate the balance.
- Variants: Bind project records and permitted actions to the parties, items, settlement slots.
- Slots: form, parties, items, settlement
- States: ready, loading, empty, error
- Interactions: Edit quantities and rate to recalculate the balance. Save the validated draft.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Split preview

Select an invoice and read its document while keeping the register visible.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/invoices/split-preview/index.tsx`
- Gallery: [Split preview](/gallery/admin/payment-processor/invoices/split-preview)
- Blocks: shared/selection-and-detail-panes, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: invoices
- Cards: Invoice selection beside complete invoice document
- Fields: Invoice selection beside complete invoice document
- Actions: Select INV-2042 to update the client, line items and total in the document pane.
- Variants: Bind project records and permitted actions to the invoices slots.
- Slots: invoices
- States: ready, loading, empty, error
- Interactions: Select INV-2042 to update the client, line items and total in the document pane.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Payment Processor · Subscriptions

### Catalog and subscriber table

Compare subscription plan, subscriber, recurring amount and next renewal.

- Template: `ListPage`
- Implementation: `components/compositions/admin/payment-processor/subscriptions/catalog-and-subscriber-table/index.tsx`
- Gallery: [Catalog and subscriber table](/gallery/admin/payment-processor/subscriptions/catalog-and-subscriber-table)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions
- Regions: subscriptions
- Cards: Subscriptions with Plan, Subscriber, Amount, Renews, status
- Fields: Subscriptions with Plan, Subscriber, Amount, Renews, status
- Actions: Search by subscriber, sort the renewal column or inspect plan terms., Open the row action menu and choose View subscription details.
- Variants: Bind project records and permitted actions to the subscriptions slots.
- Slots: subscriptions
- States: ready, loading, empty, error
- Interactions: Search by subscriber, sort the renewal column or inspect plan terms.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Plan detail

Review Studio monthly subscribers, transactions, discounts and activity.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/subscriptions/plan-detail/index.tsx`
- Gallery: [Plan detail](/gallery/admin/payment-processor/subscriptions/plan-detail)
- Blocks: shared/detail-navigation, shared/list-toolbar, shared/results-table, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: summary, details
- Cards: Studio monthly with Price, Status, Billing, Tabs for Transactions, Subscribers, Discounts, Activity
- Fields: Studio monthly with Price, Status, Billing, Tabs for Transactions, Subscribers, Discounts, Activity
- Actions: Change detail tabs to inspect plan-specific records.
- Variants: Bind project records and permitted actions to the summary, details slots.
- Slots: summary, details
- States: ready, loading, empty, error
- Interactions: Change detail tabs to inspect plan-specific records.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Plan editor

Edit plan identity, artwork, recurring price and billing interval.

- Template: `FormPage`
- Implementation: `components/compositions/admin/payment-processor/subscriptions/plan-editor/index.tsx`
- Gallery: [Plan editor](/gallery/admin/payment-processor/subscriptions/plan-editor)
- Blocks: shared/form-section-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: details, media, price, billing
- Cards: Required plan name, Selectable cover artwork with preview, Recurring amount in USD, Monthly or annual collection interval
- Fields: Required plan name, Selectable cover artwork with preview, Recurring amount in USD, Monthly or annual collection interval
- Actions: Edit plan fields and save a validated preview plan.
- Variants: Bind project records and permitted actions to the details, media, price, billing slots.
- Slots: form, details, media, price, billing
- States: ready, loading, empty, error
- Interactions: Edit plan fields and save a validated preview plan.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Subscription health

Spot past-due subscriptions and inspect upcoming renewals.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/payment-processor/subscriptions/subscription-health/index.tsx`
- Gallery: [Subscription health](/gallery/admin/payment-processor/subscriptions/subscription-health)
- Blocks: shared/kpi-strip, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions
- Regions: health, subscriptions
- Cards: Metric cards for Active subscriptions, At-risk revenue, Next renewal, Subscriptions with Plan, Subscriber, Amount, Renews, status
- Fields: Metric cards for Active subscriptions, At-risk revenue, Next renewal, Subscriptions with Plan, Subscriber, Amount, Renews, status
- Actions: Filter plan rows to Past due and inspect the affected subscriber., Open the row action menu and choose View subscription details.
- Variants: Bind project records and permitted actions to the health, subscriptions slots.
- Slots: health, subscriptions
- States: ready, loading, empty, error
- Interactions: Filter plan rows to Past due and inspect the affected subscriber.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Payment Processor · Transactions

### Processor investigation

Investigate a captured charge using processor context, risk evidence and notes.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/transactions/processor-investigation/index.tsx`
- Gallery: [Processor investigation](/gallery/admin/payment-processor/transactions/processor-investigation)
- Blocks: shared/activity-and-health-panel, shared/notes-and-comments, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: charge, processor, risk, notes
- Cards: TX-721 · Captured with Amount, Customer, Reference, Processor context with Network, Authorization, Settlement, Risk checks with Low risk status and expandable events, Internal notes with entry below the event history
- Fields: TX-721 · Captured with Amount, Customer, Reference, Processor context with Network, Authorization, Settlement, Risk checks with Low risk status and expandable events, Internal notes with entry below the event history
- Actions: Expand a risk check or append a review note.
- Variants: Bind project records and permitted actions to the charge, processor, risk, notes slots.
- Slots: charge, processor, risk, notes
- States: ready, loading, empty, error
- Interactions: Expand a risk check or append a review note.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Transaction list

Find transactions by reference, status or processing date.

- Template: `ListPage`
- Implementation: `components/compositions/admin/payment-processor/transactions/transaction-list/index.tsx`
- Gallery: [Transaction list](/gallery/admin/payment-processor/transactions/transaction-list)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu, shared/record-row-actions
- Regions: transactions
- Cards: Transactions with Transaction, Amount, Reference, Method, Date, status
- Fields: Transactions with Transaction, Amount, Reference, Method, Date, status
- Actions: Search a reference, filter by date and status, or open a transaction summary., Open the row action menu and choose View transaction details.
- Variants: Bind project records and permitted actions to the transactions slots.
- Slots: transactions
- States: ready, loading, empty, error
- Interactions: Search a reference, filter by date and status, or open a transaction summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Transfer trace

Trace a bank transfer between accounts and inspect payload checks.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/payment-processor/transactions/transfer-trace/index.tsx`
- Gallery: [Transfer trace](/gallery/admin/payment-processor/transactions/transfer-trace)
- Blocks: shared/activity-and-health-panel, shared/form-section-card, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: sender, recipient, checks, trace
- Cards: Sender with Account, Account ending, Amount, Recipient with Account, Account ending, Reference, Payload checks with Validated status and expandable events, Transfer events in timestamp order
- Fields: Sender with Account, Account ending, Amount, Recipient with Account, Account ending, Reference, Payload checks with Validated status and expandable events, Transfer events in timestamp order
- Actions: Expand the transfer validation results to inspect each check.
- Variants: Bind project records and permitted actions to the sender, recipient, checks, trace slots.
- Slots: sender, recipient, checks, trace
- States: ready, loading, empty, error
- Interactions: Expand the transfer validation results to inspect each check.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Project Management · Dashboard

### Delivery overview

Review sprint health, budget, milestones and current delivery work.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/project-management/dashboard/delivery-overview/index.tsx`
- Gallery: [Delivery overview](/gallery/admin/project-management/dashboard/delivery-overview)
- Blocks: shared/activity-and-health-panel, shared/metric-card, shared/progress-milestones, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: sprint, budget, milestones, currentWork
- Cards: Sprint health with On track status and expandable events, Budget available with value and trend over of $40,000 allocation, Ordered delivery milestones with current stage, Current work with Issue, Owner, Due, Priority, status
- Fields: Sprint health with On track status and expandable events, Budget available with value and trend over of $40,000 allocation, Ordered delivery milestones with current stage, Current work with Issue, Owner, Due, Priority, status
- Actions: Expand a sprint event or open a current issue.
- Variants: Bind project records and permitted actions to the sprint, budget, milestones, currentWork slots.
- Slots: sprint, budget, milestones, currentWork
- States: ready, loading, empty, error
- Interactions: Expand a sprint event or open a current issue.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Dependency overview

Trace the critical path and inspect work that needs attention.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/project-management/dashboard/dependency-overview/index.tsx`
- Gallery: [Dependency overview](/gallery/admin/project-management/dashboard/dependency-overview)
- Blocks: shared/dependency-map, shared/activity-and-health-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: canvas, health, path, attention
- Cards: Connected issue nodes with critical-path and zoom controls, Sprint health with On track status and expandable events, Critical path with First, Then, Release gate, Needs attention with 1 blocker status and expandable events
- Fields: Connected issue nodes with critical-path and zoom controls, Sprint health with On track status and expandable events, Critical path with First, Then, Release gate, Needs attention with 1 blocker status and expandable events
- Actions: Select a node, isolate the critical path or zoom the graph.
- Variants: Bind project records and permitted actions to the canvas, health, path, attention slots.
- Slots: canvas, health, path, attention
- States: ready, loading, empty, error
- Interactions: Select a node, isolate the critical path or zoom the graph.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Personal workload

Review assigned issues and track time against your current work.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/project-management/dashboard/personal-workload/index.tsx`
- Gallery: [Personal workload](/gallery/admin/project-management/dashboard/personal-workload)
- Blocks: shared/breakdown-card, shared/metric-card, shared/form-section-card, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: status, hours, tracker, issues
- Cards: Issue status by Planned, In progress, Review, Logged time with value and trend over this week, Issue picker and elapsed-time control, Assigned issues with Issue, Owner, Due, Priority, status
- Fields: Issue status by Planned, In progress, Review, Logged time with value and trend over this week, Issue picker and elapsed-time control, Assigned issues with Issue, Owner, Due, Priority, status
- Actions: Start and stop the tracker to record elapsed time for the issue.
- Variants: Bind project records and permitted actions to the status, hours, tracker, issues slots.
- Slots: status, hours, tracker, issues
- States: ready, loading, empty, error
- Interactions: Start and stop the tracker to record elapsed time for the issue.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Program overview

See how dated work aligns with the current project milestone.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/project-management/dashboard/program-overview/index.tsx`
- Gallery: [Program overview](/gallery/admin/project-management/dashboard/program-overview)
- Blocks: shared/calendar-or-timeline-workspace, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: issueMap, project
- Cards: Program schedule with week navigation, issue labels and scheduled bars, Field atlas with Status, Contributors, Target, Current milestone
- Fields: Program schedule with week navigation, issue labels and scheduled bars, Field atlas with Status, Contributors, Target, Current milestone
- Actions: Select a scheduled issue or move between weeks.
- Variants: Bind project records and permitted actions to the issueMap, project slots.
- Slots: issueMap, project
- States: ready, loading, empty, error
- Interactions: Select a scheduled issue or move between weeks.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Project Management · Inbox

### Email reader

Read the pilot review email and reply in its conversation thread.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/inbox/email-reader/index.tsx`
- Gallery: [Email reader](/gallery/admin/project-management/inbox/email-reader)
- Blocks: shared/message-thread, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: header, thread
- Cards: Pilot review with From, To, Subject, Email body, sender and timestamp followed by reply entry
- Fields: Pilot review with From, To, Subject, Email body, sender and timestamp followed by reply entry
- Actions: Enter a reply and append it to the conversation.
- Variants: Bind project records and permitted actions to the header, thread slots.
- Slots: header, thread
- States: ready, loading, empty, error
- Interactions: Enter a reply and append it to the conversation.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Queue

Triage incoming project notifications by sender and unread state.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/inbox/queue/index.tsx`
- Gallery: [Queue](/gallery/admin/project-management/inbox/queue)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: queue
- Cards: Inbox queue with Notification, From, Time, status
- Fields: Inbox queue with Notification, From, Time, status
- Actions: Filter unread notifications and open a summary.
- Variants: Bind project records and permitted actions to the queue slots.
- Slots: queue
- States: ready, loading, empty, error
- Interactions: Filter unread notifications and open a summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Split reader

Read and triage messages while keeping the inbox visible.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/inbox/split-reader/index.tsx`
- Gallery: [Split reader](/gallery/admin/project-management/inbox/split-reader)
- Blocks: shared/selection-and-detail-panes, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: inbox
- Cards: Persistent inbox and selected message body with read-state action
- Fields: Persistent inbox and selected message body with read-state action
- Actions: Select New field notes and mark it read in the detail pane.
- Variants: Bind project records and permitted actions to the inbox slots.
- Slots: inbox
- States: ready, loading, empty, error
- Interactions: Select New field notes and mark it read in the detail pane.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Project Management · Issues

### Activity-led

Follow changes to PM-41 in time order and add investigation notes.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/issues/activity-led/index.tsx`
- Gallery: [Activity-led](/gallery/admin/project-management/issues/activity-led)
- Blocks: shared/event-timeline, shared/notes-and-comments, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: activity, summary, comments
- Cards: Timestamped issue events with author and change, PM-41 · Review field notes with Owner, Status, Priority, Due, Internal notes with entry below the event history
- Fields: Timestamped issue events with author and change, PM-41 · Review field notes with Owner, Status, Priority, Due, Internal notes with entry below the event history
- Actions: Read the issue history and post a new note.
- Variants: Bind project records and permitted actions to the activity, summary, comments slots.
- Slots: activity, summary, comments
- States: ready, loading, empty, error
- Interactions: Read the issue history and post a new note.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Calendar

Find scheduled issues by date across a working week.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/issues/calendar/index.tsx`
- Gallery: [Calendar](/gallery/admin/project-management/issues/calendar)
- Blocks: shared/calendar-or-timeline-workspace, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: calendar
- Cards: Issue calendar with week navigation, issue labels and scheduled dates
- Fields: Issue calendar with week navigation, issue labels and scheduled dates
- Actions: Select a dated issue to reveal its owner and scheduled interval.
- Variants: Bind project records and permitted actions to the calendar slots.
- Slots: calendar
- States: ready, loading, empty, error
- Interactions: Select a dated issue to reveal its owner and scheduled interval.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Description and subtasks

Read the issue brief, complete subtasks and discuss the result.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/issues/description-and-subtasks/index.tsx`
- Gallery: [Description and subtasks](/gallery/admin/project-management/issues/description-and-subtasks)
- Blocks: shared/notes-and-comments, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: description, subtasks, comments, summary
- Cards: Field notes brief with Goal, Acceptance, Research subtasks with independently selectable items, Internal notes with entry below the event history, PM-41 · Review field notes with Owner, Status, Priority, Due
- Fields: Field notes brief with Goal, Acceptance, Research subtasks with independently selectable items, Internal notes with entry below the event history, PM-41 · Review field notes with Owner, Status, Priority, Due
- Actions: Toggle a subtask or add a new comment.
- Variants: Bind project records and permitted actions to the description, subtasks, comments, summary slots.
- Slots: description, subtasks, comments, summary
- States: ready, loading, empty, error
- Interactions: Toggle a subtask or add a new comment.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Gantt

Compare issue schedules and inspect their dependencies.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/issues/gantt/index.tsx`
- Gallery: [Gantt](/gallery/admin/project-management/issues/gantt)
- Blocks: shared/calendar-or-timeline-workspace, shared/dependency-map, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: schedule, dependencies
- Cards: Issue lanes with week navigation, issue labels and scheduled bars, Connected issue nodes with critical-path and zoom controls
- Fields: Issue lanes with week navigation, issue labels and scheduled bars, Connected issue nodes with critical-path and zoom controls
- Actions: Choose a scheduled bar or inspect graph prerequisites.
- Variants: Bind project records and permitted actions to the schedule, dependencies slots.
- Slots: schedule, dependencies
- States: ready, loading, empty, error
- Interactions: Choose a scheduled bar or inspect graph prerequisites.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Issue list or spreadsheet

Scan issue fields, sort by due date and inspect ownership.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/issues/issue-list-or-spreadsheet/index.tsx`
- Gallery: [Issue list or spreadsheet](/gallery/admin/project-management/issues/issue-list-or-spreadsheet)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: issues
- Cards: Issue register with Issue, Owner, Due, Priority, status
- Fields: Issue register with Issue, Owner, Due, Priority, status
- Actions: Sort a column, narrow the list by status and open an issue summary.
- Variants: Bind project records and permitted actions to the issues slots.
- Slots: issues
- States: ready, loading, empty, error
- Interactions: Sort a column, narrow the list by status and open an issue summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Kanban

Move issues through delivery stages and monitor board health.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/issues/kanban/index.tsx`
- Gallery: [Kanban](/gallery/admin/project-management/issues/kanban)
- Blocks: shared/form-section-card, shared/stage-board, shared/activity-and-health-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: board, health
- Cards: Stage columns with individually movable issue cards, Sprint health with On track status and expandable events
- Fields: Stage columns with individually movable issue cards, Sprint health with On track status and expandable events
- Actions: Move an issue to a new stage and watch the lane count update.
- Variants: Bind project records and permitted actions to the board, health slots.
- Slots: board, health
- States: ready, loading, empty, error
- Interactions: Move an issue to a new stage and watch the lane count update.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Project Management · Projects

### Backlog-led detail

Review Field atlas backlog, contributor allocations and time.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/projects/backlog-led-detail/index.tsx`
- Gallery: [Backlog-led detail](/gallery/admin/project-management/projects/backlog-led-detail)
- Blocks: shared/list-toolbar, shared/results-table, shared/metric-card, shared/notes-and-comments, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: backlog, contributors, time, notes
- Cards: Field atlas backlog with Issue, Owner, Due, Priority, status, Contributors with Research lead, Producer, Tracked effort with value and trend over this sprint, Internal notes with entry below the event history
- Fields: Field atlas backlog with Issue, Owner, Due, Priority, status, Contributors with Research lead, Producer, Tracked effort with value and trend over this sprint, Internal notes with entry below the event history
- Actions: Filter the backlog by priority or owner and add a note.
- Variants: Bind project records and permitted actions to the backlog, contributors, time, notes slots.
- Slots: backlog, contributors, time, notes
- States: ready, loading, empty, error
- Interactions: Filter the backlog by priority or owner and add a note.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Portfolio comparison

Compare project delivery across compact rows.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/projects/portfolio-comparison/index.tsx`
- Gallery: [Portfolio comparison](/gallery/admin/project-management/projects/portfolio-comparison)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: projects
- Cards: Project portfolio with Project, Owner, Target, Progress, status
- Fields: Project portfolio with Project, Owner, Target, Progress, status
- Actions: Search by owner and filter by project health; inspect a project summary.
- Variants: Bind project records and permitted actions to the projects slots.
- Slots: projects
- States: ready, loading, empty, error
- Interactions: Search by owner and filter by project health; inspect a project summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Portfolio list

Browse project ownership, target dates and delivery progress.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/projects/portfolio-list/index.tsx`
- Gallery: [Portfolio list](/gallery/admin/project-management/projects/portfolio-list)
- Blocks: shared/list-toolbar, shared/record-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: projects
- Cards: Project portfolio with Project, Owner, Target, Progress, status
- Fields: Project portfolio with Project, Owner, Target, Progress, status
- Actions: Search by owner and filter by project health; inspect a project summary.
- Variants: Bind project records and permitted actions to the projects slots.
- Slots: projects
- States: ready, loading, empty, error
- Interactions: Search by owner and filter by project health; inspect a project summary.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Schedule-led detail

Plan the Field atlas schedule alongside status, contributors and notes.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/project-management/projects/schedule-led-detail/index.tsx`
- Gallery: [Schedule-led detail](/gallery/admin/project-management/projects/schedule-led-detail)
- Blocks: shared/calendar-or-timeline-workspace, shared/notes-and-comments, shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: schedule, context, notes
- Cards: Field atlas schedule with week navigation, issue labels and scheduled bars, Field atlas with Status, Contributors, Target, Current milestone, Internal notes with entry below the event history
- Fields: Field atlas schedule with week navigation, issue labels and scheduled bars, Field atlas with Status, Contributors, Target, Current milestone, Internal notes with entry below the event history
- Actions: Select a scheduled work item and add a project note.
- Variants: Bind project records and permitted actions to the schedule, context, notes slots.
- Slots: schedule, context, notes
- States: ready, loading, empty, error
- Interactions: Select a scheduled work item and add a project note.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Project Management · Teams And Members

### Member cards

Browse individual members by team, role and availability.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/teams-and-members/member-cards/index.tsx`
- Gallery: [Member cards](/gallery/admin/project-management/teams-and-members/member-cards)
- Blocks: shared/list-toolbar, shared/record-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: directory
- Cards: Team members with Member, Team, Role, Assigned, status
- Fields: Team members with Member, Team, Role, Assigned, status
- Actions: Search a member or team and filter by availability.
- Variants: Bind project records and permitted actions to the directory slots.
- Slots: directory
- States: ready, loading, empty, error
- Interactions: Search a member or team and filter by availability.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Member table

Filter and compare member assignments in a compact directory.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/teams-and-members/member-table/index.tsx`
- Gallery: [Member table](/gallery/admin/project-management/teams-and-members/member-table)
- Blocks: shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: directory
- Cards: Team members with Member, Team, Role, Assigned, status
- Fields: Team members with Member, Team, Role, Assigned, status
- Actions: Search a member or team and filter by availability.
- Variants: Bind project records and permitted actions to the directory slots.
- Slots: directory
- States: ready, loading, empty, error
- Interactions: Search a member or team and filter by availability.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Team directory

Select a team to read its roster and each member’s assignment.

- Template: `ListPage`
- Implementation: `components/compositions/admin/project-management/teams-and-members/team-directory/index.tsx`
- Gallery: [Team directory](/gallery/admin/project-management/teams-and-members/team-directory)
- Blocks: shared/selection-and-detail-panes, shared/list-toolbar, shared/record-card, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: directory
- Cards: Team selection beside member identities, roles and assigned counts
- Fields: Team selection beside member identities, roles and assigned counts
- Actions: Select Studio tools to replace the roster beside the team list.
- Variants: Bind project records and permitted actions to the directory slots.
- Slots: directory
- States: ready, loading, empty, error
- Interactions: Select Studio tools to replace the roster beside the team list.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

### Workload view

Compare team capacity with assigned tasks for each member.

- Template: `DashboardPage`
- Implementation: `components/compositions/admin/project-management/teams-and-members/workload-view/index.tsx`
- Gallery: [Workload view](/gallery/admin/project-management/teams-and-members/workload-view)
- Blocks: shared/kpi-strip, shared/selection-and-detail-panes, shared/list-toolbar, shared/results-table, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: capacity, assignments
- Cards: Metric cards for Allocated, At capacity, Available, Member selector with assigned work table
- Fields: Metric cards for Allocated, At capacity, Available, Member selector with assigned work table
- Actions: Select a member to show their assigned issues and workload.
- Variants: Bind project records and permitted actions to the capacity, assignments slots.
- Slots: capacity, assignments
- States: ready, loading, empty, error
- Interactions: Select a member to show their assigned issues and workload.
- Keyboard: Tab through controls in region order. Use Enter or Space on focused actions.
- Responsive: Side-by-side regions stack at narrow widths. Tables retain their column order in a scrolling viewport.

## Todo · Manage

### activity timeline

Read task changes in chronological order.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/todo/manage/activity-timeline/index.tsx`
- Gallery: [activity timeline](/gallery/admin/todo/manage/activity-timeline)
- Blocks: shared/event-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: history
- Cards: Time-ordered activity entries with actor and affected task
- Fields: Time-ordered activity entries with actor and affected task
- Actions: Inspect task change, actor and timestamp.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: history
- States: ready, loading, empty, error
- Interactions: Inspect task change, actor and timestamp.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### notification center

Filter task notifications and clear unread messages.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/todo/manage/notification-center/index.tsx`
- Gallery: [notification center](/gallery/admin/todo/manage/notification-center)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: messages
- Cards: Message identity, context, read status and local action
- Fields: Message identity, context, read status and local action
- Actions: Mark a notification read and inspect the unread filter.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: messages
- States: ready, loading, empty, error
- Interactions: Mark a notification read and inspect the unread filter.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### settings

Choose reminder and task display preferences.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/todo/manage/settings/index.tsx`
- Gallery: [settings](/gallery/admin/todo/manage/settings)
- Blocks: settings/preference-group, shared/labelled-switch-field, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: preferences
- Cards: Related task switches, help and save confirmation
- Fields: Related task switches, help and save confirmation
- Actions: Toggle a preference and save the group.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: preferences
- States: ready, loading, empty, error
- Interactions: Toggle a preference and save the group.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### trash

Restore locally deleted tasks before permanent removal.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/todo/manage/trash/index.tsx`
- Gallery: [trash](/gallery/admin/todo/manage/trash)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: trash
- Cards: Deleted record identity, time and restore control
- Fields: Deleted record identity, time and restore control
- Actions: Restore a task to remove it from the deleted collection.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: trash
- States: ready, loading, empty, error
- Interactions: Restore a task to remove it from the deleted collection.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Todo · Projects

### Project task collection

Review the editorial project and complete its active tasks.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/todo/projects/project-task-collection/index.tsx`
- Gallery: [Project task collection](/gallery/admin/todo/projects/project-task-collection)
- Blocks: shared/list-toolbar, shared/stage-board, shared/calendar-or-timeline-workspace, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: project, collection
- Cards: Project identity and live summary above its task controls, Task search, scope and view controls above list, board stages or calendar
- Fields: Project identity and live summary above its task controls, Task search, scope and view controls above list, board stages or calendar
- Actions: Change a task to update the project completion count and its board stage.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: project, collection
- States: ready, loading, empty, error
- Interactions: Change a task to update the project completion count and its board stage.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Todo · Tasks

### Task collection

Organize personal tasks by due date, importance and completion.

- Template: `ListPage`
- Implementation: `components/compositions/admin/todo/tasks/task-collection/index.tsx`
- Gallery: [Task collection](/gallery/admin/todo/tasks/task-collection)
- Blocks: shared/list-toolbar, shared/stage-board, shared/calendar-or-timeline-workspace, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: collection
- Cards: Task search, scope and view controls above list, board stages or calendar
- Fields: Task search, scope and view controls above list, board stages or calendar
- Actions: Search tasks, select a scope, switch views, complete tasks or drag between board stages.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: collection
- States: ready, loading, empty, error
- Interactions: Search tasks, select a scope, switch views, complete tasks or drag between board stages.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Task editor

Create a task with a due date and repeatable subtasks.

- Template: `FormPage`
- Implementation: `components/compositions/admin/todo/tasks/task-editor/index.tsx`
- Gallery: [Task editor](/gallery/admin/todo/tasks/task-editor)
- Blocks: shared/form-section-card, shared/repeating-field-group, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: editor, feedback
- Cards: Required title and date above repeatable subtasks and form submit, Task save confirmation
- Fields: Required title and date above repeatable subtasks and form submit, Task save confirmation
- Actions: Add or remove subtasks and save the validated task.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: editor, feedback
- States: ready, loading, empty, error
- Interactions: Add or remove subtasks and save the validated task.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Workspaces · 3D Materials

### Model editing

Edit a model with object navigation, central viewport and transform inspector.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/3d-materials/model-editing/index.tsx`
- Gallery: [Model editing](/gallery/admin/workspaces/3d-materials/model-editing)
- Blocks: shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, viewport, properties
- Cards: Collapsible Model objects tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable transform
- Fields: Collapsible Model objects tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable transform
- Actions: Select a model objects item and edit its transform in the inspector.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, viewport, properties
- States: ready, loading, empty, error
- Interactions: Select a model objects item and edit its transform in the inspector.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Scene assembly

Arrange world assets around the viewport with material settings and an animation timeline.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/3d-materials/scene-assembly/index.tsx`
- Gallery: [Scene assembly](/gallery/admin/workspaces/3d-materials/scene-assembly)
- Blocks: shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/track-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: assets, viewport, materials, animation
- Cards: Collapsible World tree with active item selection, Zoomable scene viewport with selectable objects, Selected identity and editable material settings, Transport and time ruler over sequence and cue lanes
- Fields: Collapsible World tree with active item selection, Zoomable scene viewport with selectable objects, Selected identity and editable material settings, Transport and time ruler over sequence and cue lanes
- Actions: Select a world object and adjust its material or seek its animation cue.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: assets, viewport, materials, animation
- States: ready, loading, empty, error
- Interactions: Select a world object and adjust its material or seek its animation cue.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Terrain editing

Choose a terrain layer and apply terrain tools beside the viewport.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/3d-materials/terrain-editing/index.tsx`
- Gallery: [Terrain editing](/gallery/admin/workspaces/3d-materials/terrain-editing)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: tools, navigation, viewport, properties
- Cards: Ribbon groups: Terrain layers (Raise, Flatten, Smooth), Collapsible Terrain layers tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable terrain brush
- Fields: Ribbon groups: Terrain layers (Raise, Flatten, Smooth), Collapsible Terrain layers tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable terrain brush
- Actions: Select a terrain layers item and edit its terrain brush in the inspector.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: tools, navigation, viewport, properties
- States: ready, loading, empty, error
- Interactions: Select a terrain layers item and edit its terrain brush in the inspector.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Workspaces · Design Illustration

### Canvas or whiteboard

Place and name notes on an open board with drawing and zoom controls.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/design-illustration/canvas-or-whiteboard/index.tsx`
- Gallery: [Canvas or whiteboard](/gallery/admin/workspaces/design-illustration/canvas-or-whiteboard)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/canvas-viewport, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: toolbar, canvas
- Cards: Ribbon groups: Create (Add note, Add text), Open stage with independently selectable notes and zoom
- Fields: Ribbon groups: Create (Add note, Add text), Open stage with independently selectable notes and zoom
- Actions: Add a sticky note or text label, then select and zoom the board.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: toolbar, canvas
- States: ready, loading, empty, error
- Interactions: Add a sticky note or text label, then select and zoom the board.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Interface or layout editor

Select an artboard element and edit its layout properties beside the stage.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/design-illustration/interface-or-layout-editor/index.tsx`
- Gallery: [Interface or layout editor](/gallery/admin/workspaces/design-illustration/interface-or-layout-editor)
- Blocks: shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: navigation, viewport, properties
- Cards: Collapsible Artboard tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable layout
- Fields: Collapsible Artboard tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable layout
- Actions: Select a artboard item and edit its layout in the inspector.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: navigation, viewport, properties
- States: ready, loading, empty, error
- Interactions: Select a artboard item and edit its layout in the inspector.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Layered image or illustration editor

Edit a layered illustration with tools beside the canvas and appearance inspector.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/design-illustration/layered-image-or-illustration-editor/index.tsx`
- Gallery: [Layered image or illustration editor](/gallery/admin/workspaces/design-illustration/layered-image-or-illustration-editor)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: tools, navigation, viewport, properties
- Cards: Ribbon groups: Layers (Solid, Outline, Soft edge), Collapsible Layers tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable appearance
- Fields: Ribbon groups: Layers (Solid, Outline, Soft edge), Collapsible Layers tree with active item selection, Zoomable viewport with selectable objects, Selected identity and editable appearance
- Actions: Select a layers item and edit its appearance in the inspector.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: tools, navigation, viewport, properties
- States: ready, loading, empty, error
- Interactions: Select a layers item and edit its appearance in the inspector.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Photo or design inspector

Apply tonal presets and exposure adjustments beside the visible preview.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/design-illustration/photo-or-design-inspector/index.tsx`
- Gallery: [Photo or design inspector](/gallery/admin/workspaces/design-illustration/photo-or-design-inspector)
- Blocks: shared/canvas-viewport, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: preview, edits, presets
- Cards: Landscape preview with active exposure and saturation, Exposure adjustment, Preset controls
- Fields: Landscape preview with active exposure and saturation, Exposure adjustment, Preset controls
- Actions: Adjust exposure or select a preset to change the preview.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: preview, edits, presets
- States: ready, loading, empty, error
- Interactions: Adjust exposure or select a preset to change the preview.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Workspaces · Documents Notes

### Document editor

Write a document with its editing ribbon and section outline.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/documents-notes/document-editor/index.tsx`
- Gallery: [Document editor](/gallery/admin/workspaces/documents-notes/document-editor)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/page-layer-or-object-navigator, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: tools, outline, document
- Cards: Ribbon groups: Insert (Add paragraph, Add heading), Edit (Uppercase text), Collapsible Editorial guide tree with active item selection, Page title and editable document body
- Fields: Ribbon groups: Insert (Add paragraph, Add heading), Edit (Uppercase text), Collapsible Editorial guide tree with active item selection, Page title and editable document body
- Actions: Select a section, edit the text, or insert a paragraph from the ribbon.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: tools, outline, document
- States: ready, loading, empty, error
- Interactions: Select a section, edit the text, or insert a paragraph from the ribbon.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Document review

Review a document passage and record a decision beside it.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/documents-notes/document-review/index.tsx`
- Gallery: [Document review](/gallery/admin/workspaces/documents-notes/document-review)
- Blocks: shared/document-review-panel, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: document, review
- Cards: Document section selector and passage, Comments and approval for the selected content
- Fields: Document section selector and passage, Comments and approval for the selected content
- Actions: Read a selected section, add a comment and approve it.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: document, review
- States: ready, loading, empty, error
- Interactions: Read a selected section, add a comment and approve it.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Knowledge home or plan

Open recent knowledge plans and track their milestones.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/documents-notes/knowledge-home-or-plan/index.tsx`
- Gallery: [Knowledge home or plan](/gallery/admin/workspaces/documents-notes/knowledge-home-or-plan)
- Blocks: shared/progress-milestones, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: recent, plan, milestones
- Cards: Selectable recent plan cards, Selected plan, related work and advance action, Ordered progress milestones
- Fields: Selectable recent plan cards, Selected plan, related work and advance action, Ordered progress milestones
- Actions: Select a recent plan and advance its milestone.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: recent, plan, milestones
- States: ready, loading, empty, error
- Interactions: Select a recent plan and advance its milestone.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Notebook and knowledge workspace

Navigate a notebook beside its writing surface and linked pages.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/documents-notes/notebook-and-knowledge-workspace/index.tsx`
- Gallery: [Notebook and knowledge workspace](/gallery/admin/workspaces/documents-notes/notebook-and-knowledge-workspace)
- Blocks: shared/page-layer-or-object-navigator, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: pages, document, links
- Cards: Collapsible Studio knowledge tree with active item selection, Page title and editable document body, Contextual link below the selected page
- Fields: Collapsible Studio knowledge tree with active item selection, Page title and editable document body, Contextual link below the selected page
- Actions: Select a notebook page and follow its contextual page link.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: pages, document, links
- States: ready, loading, empty, error
- Interactions: Select a notebook page and follow its contextual page link.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Presentation studio

Format slides above thumbnails, stage and editable speaker notes.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/documents-notes/presentation-studio/index.tsx`
- Gallery: [Presentation studio](/gallery/admin/workspaces/documents-notes/presentation-studio)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/slide-navigator-and-stage, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: formatting, slides
- Cards: Ribbon groups: Paragraph (Align left, Align center), Slide thumbnails beside selected stage, speaker notes below
- Fields: Ribbon groups: Paragraph (Align left, Align center), Slide thumbnails beside selected stage, speaker notes below
- Actions: Select a slide, align its content and edit speaker notes.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: formatting, slides
- States: ready, loading, empty, error
- Interactions: Select a slide, align its content and edit speaker notes.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Workspaces · Media Motion

### Audio studio

Mix source levels and inspect track timing with playback controls.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/media-motion/audio-studio/index.tsx`
- Gallery: [Audio studio](/gallery/admin/workspaces/media-motion/audio-studio)
- Blocks: shared/page-layer-or-object-navigator, shared/track-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: sources, mixer, timeline
- Cards: Collapsible Audio channels tree with active item selection, Channel levels, preview meters and mute switches, Transport and time ruler over sequence and cue lanes
- Fields: Collapsible Audio channels tree with active item selection, Channel levels, preview meters and mute switches, Transport and time ruler over sequence and cue lanes
- Actions: Choose a source, adjust its gain or mute it, then use the transport.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: sources, mixer, timeline
- States: ready, loading, empty, error
- Interactions: Choose a source, adjust its gain or mute it, then use the transport.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Review workspace

Review the active clip beside comments and approval with timeline context below.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/media-motion/review-workspace/index.tsx`
- Gallery: [Review workspace](/gallery/admin/workspaces/media-motion/review-workspace)
- Blocks: shared/canvas-viewport, shared/document-review-panel, shared/track-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: preview, review, timeline
- Cards: Zoomable review preview with selectable objects, Comments and approval for the selected content, Transport and time ruler over sequence and cue lanes
- Fields: Zoomable review preview with selectable objects, Comments and approval for the selected content, Transport and time ruler over sequence and cue lanes
- Actions: Select a clip and record comments or approval for that clip.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: preview, review, timeline
- States: ready, loading, empty, error
- Interactions: Select a clip and record comments or approval for that clip.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Timeline editor

Edit media selections above the timeline with nearby clip properties.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/media-motion/timeline-editor/index.tsx`
- Gallery: [Timeline editor](/gallery/admin/workspaces/media-motion/timeline-editor)
- Blocks: shared/page-layer-or-object-navigator, shared/canvas-viewport, shared/selection-inspector, shared/track-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: media, preview, properties, timeline
- Cards: Collapsible Source clips tree with active item selection, Zoomable frame preview with selectable objects, Selected identity and editable clip properties, Transport and time ruler over sequence and cue lanes
- Fields: Collapsible Source clips tree with active item selection, Zoomable frame preview with selectable objects, Selected identity and editable clip properties, Transport and time ruler over sequence and cue lanes
- Actions: Select a clip, adjust its label, then scrub or play the timed sequence.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: media, preview, properties, timeline
- States: ready, loading, empty, error
- Interactions: Select a clip, adjust its label, then scrub or play the timed sequence.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Transcript-led editor

Edit spoken passages alongside playback and their timed cues.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/media-motion/transcript-led-editor/index.tsx`
- Gallery: [Transcript-led editor](/gallery/admin/workspaces/media-motion/transcript-led-editor)
- Blocks: shared/track-timeline, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: transcript, playback
- Cards: Timestamped passages with selected text editor, Transport and time ruler over sequence and cue lanes
- Fields: Timestamped passages with selected text editor, Transport and time ruler over sequence and cue lanes
- Actions: Choose a passage to seek its cue and edit the selected transcript.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: transcript, playback
- States: ready, loading, empty, error
- Interactions: Choose a passage to seek its cue and edit the selected transcript.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

## Workspaces · Sheets Datatables

### Data workspace

Switch a record collection between table, board and roadmap views.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/sheets-datatables/data-workspace/index.tsx`
- Gallery: [Data workspace](/gallery/admin/workspaces/sheets-datatables/data-workspace)
- Blocks: shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: controls, records
- Cards: View, stage filter and visible fields, Filtered record grid, stage board or dated roadmap
- Fields: View, stage filter and visible fields, Filtered record grid, stage board or dated roadmap
- Actions: Filter records, toggle the owner field and switch collection views.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: controls, records
- States: ready, loading, empty, error
- Interactions: Filter records, toggle the owner field and switch collection views.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Sheet canvas

Explore workbook values alongside a linked chart and formatting tools.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/sheets-datatables/sheet-canvas/index.tsx`
- Gallery: [Sheet canvas](/gallery/admin/workspaces/sheets-datatables/sheet-canvas)
- Blocks: shared/sheet-workspace, shared/breakdown-card, shared/workspace-toolbar-or-ribbon, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: sheet, chart, formatting
- Cards: Cell address and edit bar, grid, sheet tabs and zoom, Chart derived from budget rows, Ribbon groups: Text (Toggle bold)
- Fields: Cell address and edit bar, grid, sheet tabs and zoom, Chart derived from budget rows, Ribbon groups: Text (Toggle bold)
- Actions: Edit Budget quantities to update the chart or change grid formatting.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: sheet, chart, formatting
- States: ready, loading, empty, error
- Interactions: Edit Budget quantities to update the chart or change grid formatting.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.

### Spreadsheet

Edit workbook data from the ribbon, cell bar and sheet tabs.

- Template: `DetailPage`
- Implementation: `components/compositions/admin/workspaces/sheets-datatables/spreadsheet/index.tsx`
- Gallery: [Spreadsheet](/gallery/admin/workspaces/sheets-datatables/spreadsheet)
- Blocks: shared/workspace-toolbar-or-ribbon, shared/sheet-workspace, shared/admin-shell, shared/command-palette, shared/notification-menu
- Regions: ribbon, sheet
- Cards: Ribbon groups: Home (Toggle bold), Insert (Add row, Add column), Cell address and edit bar, grid, sheet tabs and zoom
- Fields: Ribbon groups: Home (Toggle bold), Insert (Add row, Add column), Cell address and edit bar, grid, sheet tabs and zoom
- Actions: Switch ribbon groups, add a row, select a cell, edit its value or switch sheets.
- Variants: Supply project values, labels and handlers through the named slots.
- Slots: ribbon, sheet
- States: ready, loading, empty, error
- Interactions: Switch ribbon groups, add a row, select a cell, edit its value or switch sheets.
- Keyboard: Tab between controls and activate buttons with Enter or Space.
- Responsive: Panels follow the documented region order in one column on narrow screens.
