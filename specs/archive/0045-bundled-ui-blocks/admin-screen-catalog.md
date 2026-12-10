# Admin screen composition catalog

Draft for [SDD change 0045](proposal.md). The reference pass opened all 280
distinct sidebar routes across nine sections and reviewed their rendered
surfaces. The options below are proposed SDD compositions. They capture the
placement and behavior of reusable parts and use SDD's theme and components
for implementation. Coverage includes the rendered screens and selected
interactive states. A full state-by-state interaction audit is pending.
[Route ledger](admin-reference-routes.md) · [Block index](admin-block-index.md) ·
[Admin demo](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-1)

## How the agent uses this catalog

1. Establish what the operator needs to do on the screen. Identify the screen
   purpose, the main action, the data to show, and any comparison or editing
   task that needs its own region.
2. Show the applicable options for that purpose. For each, describe the region
   order, the defining interaction, and when it works best. Show the gallery
   preview when available.
3. Record the chosen composition, fields by region, permitted actions, and
   required states in the page spec. For example, choose **Thumbnail table**
   for Products, use the identity cell for image and name, and show Location
   and Reorder Status in the sortable attribute columns.
4. Build using the chosen options and their documented slots. A catalog
   gap goes through design review. Verify the screen against the composition
   and the project's real actions.

Each entry gives an operator a meaningful choice. Page-level options govern
the whole composition. Blocks cover individual regions, so the same activity
feed or settings section can occur in more than one option. Where a reference
has several numbered variants, the options group them by task and defining
structure. A screen with one clear purpose may have one documented option.

## Shared design rules

| What the agent is placing | Standard presentation |
| --- | --- |
| Outer regions and cards | The selected composition identifies the main region, sibling cards, and secondary region. Apply card surfaces to content groups. Use nested cards for distinct summaries, repeated records, or a separately actionable item. Keep the header, navigation, and toolbars in their assigned regions. |
| Canvas and editor surfaces | Use the composition's workspace shell. The canvas or document is the primary surface, with distinct tool, inspector, and timeline regions where prescribed. Use cards or panels for supporting groups such as asset details or review context. |
| Editable on/off setting | Place an accessible switch before its label, with optional help below the label. Use selection checkboxes for rows or choices in a multi-select interaction. Record any other approved checkbox presentation on the relevant composition. |
| Read-only status | Put a short text badge alongside the relevant record or metric. Put a state-changing control in the prescribed action region. |
| Identity with imagery | Keep a small thumbnail and the linked name together in the leading table cell. Use a media region followed by the identity group for an image-led card. |
| Time, amounts, and quantities | Keep units and currency with the value. In a timeline, pair each event with time and context. In a metric card, place the value prominently and keep any comparison period with its delta. |
| Data states | Specify loading, empty, error, and ready states. Keep the card or panel boundaries and relevant recovery action stable between states. Preserve existing behavior during migration. |
| Selection and context | In a split view, keep the selected row visible and update the detail pane. In a modal or sheet, preserve return focus and distinguish the primary action from dismissal. |

These are starting rules. Each screen contract also needs its permitted
variation, keyboard and focus behavior, responsive layout, and example
states before its gallery preview and implementation are approved.

## Ecommerce · 34 routes

See the [Ecommerce inventory](ecommerce-block-inventory.md) for individual
blocks and the detailed Products contracts.

| Screen purpose | Options to present |
| --- | --- |
| Dashboard · 9 | **Revenue analysis** puts KPIs first, then comparison and channel cards, then compact trend or category cards. **Operational overview** pairs a period summary with fulfillment and a searchable recent-orders section. **Performance and activity** follows trend or pipeline cards with transactions and a timestamped feed. Choose by whether the operator is comparing periods, fulfilling orders, or monitoring activity. [Revenue](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-1) · [Operations](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-6) · [Pipeline](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-7) |
| Products · 10 | Lists choose thumbnail table, inventory card grid, catalog performance grid, or filter sidebar with compact rows. Details choose information and stock or variant-focused overview. Editing chooses grouped cards or a step-led wizard. Use the contracts for exact region and field placement. [Products contracts](ecommerce-block-inventory.md#screen-compositions) |
| Orders · 7 | **Orders table** puts status tabs above a search-and-filter toolbar and sortable table. **Status board** keeps order identity and total in a card under each stage, with stage actions. **Sales pipeline list** pairs a persistent filter sidebar with dense order rows. Details choose **fulfillment tracking** with stage progress or **sales order detail** with line items, terms, notes, and customer and shipment context. The **order editor** combines a searchable product picker with a persistent line summary and a separate details step. [Table](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-1) · [Board](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-2) · [Pipeline](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-3) · [Editor](https://shadcnblocks-admin.vercel.app/ecommerce/add-order) |
| Customers · 4 | **Customer list** puts metrics and segment tabs above search, filters, and customer summaries. **Customer record** places purchase, review, and activity tabs with account, contact, and shipping cards. **Customer editor** uses titled cards for identity, contacts, billing, repeatable shipping addresses, and payment methods. [List](https://shadcnblocks-admin.vercel.app/ecommerce/customer-list-1) · [Record](https://shadcnblocks-admin.vercel.app/ecommerce/customer-detail-1) · [Editor](https://shadcnblocks-admin.vercel.app/ecommerce/add-customer) |
| Shipments · 4 | **Shipment queue** places status tabs and date and service filters above rows. **Shipment tracking detail** puts carrier, ETA, and stage progress together ahead of a timestamped activity timeline. **Shipping label editor** groups shipping fields, package details, and notes in form cards. [Queue](https://shadcnblocks-admin.vercel.app/ecommerce/shipment-list-1) · [Tracking](https://shadcnblocks-admin.vercel.app/ecommerce/shipment-detail-1) · [Label editor](https://shadcnblocks-admin.vercel.app/ecommerce/add-shipping) |

## Project Management · 32 routes

| Screen purpose | Options to present |
| --- | --- |
| Dashboard · 4 | **Personal workload** puts issue-status and work-hour cards beside a time tracker, with issue results below. **Program overview** places a time-based issue map alongside current project context. **Delivery overview** puts sprint health and budget cards above milestones and current work. **Dependency overview** puts graph controls on the dependency canvas and project health, critical path, and attention items in supporting cards. [Workload](https://shadcnblocks-admin.vercel.app/project-management/dashboard-1) · [Program](https://shadcnblocks-admin.vercel.app/project-management/dashboard-2) · [Delivery](https://shadcnblocks-admin.vercel.app/project-management/dashboard-3) · [Dependencies](https://shadcnblocks-admin.vercel.app/project-management/dashboard-4) |
| Projects · 6 | **Portfolio list** keeps status, ownership, dates, and progress together on each project summary. **Portfolio comparison** uses compact project rows for scanning many records. For details choose **schedule-led detail**, with a timeline and a status/contributors/notes sidebar, or **backlog-led detail**, with backlog, contributor, time, and notes regions. [Portfolio](https://shadcnblocks-admin.vercel.app/project-management/project-list-1) · [Compact](https://shadcnblocks-admin.vercel.app/project-management/project-list-4) · [Schedule](https://shadcnblocks-admin.vercel.app/project-management/project-detail-1) · [Backlog](https://shadcnblocks-admin.vercel.app/project-management/project-detail-2) |
| Teams and Members · 6 | **Team directory** selects a team and shows its roster or member cards. **Workload view** pairs members and their assigned tasks with workload summaries. For individual members choose **member cards** for identity and at-a-glance details or **member table** for comparisons and filtering. [Team directory](https://shadcnblocks-admin.vercel.app/project-management/team-list-2) · [Workload](https://shadcnblocks-admin.vercel.app/project-management/team-list-3) · [Cards](https://shadcnblocks-admin.vercel.app/project-management/member-list-2) · [Table](https://shadcnblocks-admin.vercel.app/project-management/member-list-3) |
| Issues · 11 | **Issue list or spreadsheet** groups or sorts compact records by fields. **Kanban** shows one stage per column with compact issue cards and a board-health summary where applicable. **Calendar** puts date controls above dated issues. **Gantt** pairs issue rows with scheduled bars and dependency controls. Detail chooses **activity-led** or **description and subtasks** with comments. [List](https://shadcnblocks-admin.vercel.app/project-management/issue-list-1) · [Board](https://shadcnblocks-admin.vercel.app/project-management/issue-kanban-3) · [Calendar](https://shadcnblocks-admin.vercel.app/project-management/issue-calendar-2) · [Gantt](https://shadcnblocks-admin.vercel.app/project-management/issue-gantt-1) · [Detail](https://shadcnblocks-admin.vercel.app/project-management/issue-detail-2) |
| Inbox · 5 | **Queue** prioritizes triage, with filters and short message or notification summaries. **Split reader** keeps the inbox visible beside the selected item and puts item actions in that pane. **Email reader** uses a message header, body, and reply or thread controls. [Queue](https://shadcnblocks-admin.vercel.app/project-management/inbox-4) · [Split reader](https://shadcnblocks-admin.vercel.app/project-management/inbox-3) · [Email](https://shadcnblocks-admin.vercel.app/project-management/inbox-email-1) |

## Payment Processor · 36 routes

| Screen purpose | Options to present |
| --- | --- |
| Dashboard · 6 | **Account overview** groups balance, volume, and payment-method cards. **Performance analytics** puts period controls and metrics above country, method, or funnel charts. **Live operations** puts payment events next to processor health, risk exceptions, and routing context. [Account](https://shadcnblocks-admin.vercel.app/payment-processor/dashboard-1) · [Analytics](https://shadcnblocks-admin.vercel.app/payment-processor/dashboard-5) · [Routing](https://shadcnblocks-admin.vercel.app/payment-processor/dashboard-6) |
| Transactions · 4 | **Transaction list** uses search and status/date filters with a comparison table and amount, status, and reference columns. Details choose **processor investigation** with context, risk, and notes cards or **transfer trace** with sender, recipient, and payload checks. [List](https://shadcnblocks-admin.vercel.app/payment-processor/transactions) · [Processor detail](https://shadcnblocks-admin.vercel.app/payment-processor/transaction-detail) · [Transfer](https://shadcnblocks-admin.vercel.app/payment-processor/transaction-detail-2) |
| Customers · 6 | **Billing customer list** uses a tabbed or plain table, based on the available categories. Detail chooses **account billing** with payment methods and invoices, **client portfolio** with work and payment context, or **enterprise account** with organization-level summary and related records. [List](https://shadcnblocks-admin.vercel.app/payment-processor/customers-list-2) · [Billing](https://shadcnblocks-admin.vercel.app/payment-processor/customer-detail) · [Portfolio](https://shadcnblocks-admin.vercel.app/payment-processor/customer-detail-2) · [Enterprise](https://shadcnblocks-admin.vercel.app/payment-processor/enterprise-client-detail) |
| Subscriptions · 6 | **Catalog and subscriber table** keeps subscription and subscriber records scannable. **Subscription health** puts renewals, active subscriptions, or at-risk revenue above the table. **Plan detail** uses tabs for transactions, subscribers, discounts, and activity. **Plan editor** groups details, media, pricing, and billing in form cards. [List](https://shadcnblocks-admin.vercel.app/payment-processor/subscriptions) · [Health](https://shadcnblocks-admin.vercel.app/payment-processor/subscriptions-4) · [Detail](https://shadcnblocks-admin.vercel.app/payment-processor/subscription-detail) · [Editor](https://shadcnblocks-admin.vercel.app/payment-processor/create-subscription) |
| Invoices · 11 | Lists choose **invoice overview** with figures above results, **invoice table** for scanning, or **split preview** with the selection alongside its invoice. Editors choose **form and preview** or **sectioned draft** with sender/client, items, and settlement. Detail chooses **document and payment context** or **collections workspace** with adjustments and payment activity. [Overview](https://shadcnblocks-admin.vercel.app/payment-processor/invoice-list) · [Split](https://shadcnblocks-admin.vercel.app/payment-processor/invoice-list-4) · [Preview editor](https://shadcnblocks-admin.vercel.app/payment-processor/create-invoice) · [Draft](https://shadcnblocks-admin.vercel.app/payment-processor/create-invoice-3) · [Collections](https://shadcnblocks-admin.vercel.app/payment-processor/invoice-detail-2) |
| Developers · 3 | **Webhook setup** lists endpoints and event subscriptions. **Payment workflow** puts stage selection in the workflow region and event context beside it. **Delivery simulation** puts run configuration and action above the results table. [Webhooks](https://shadcnblocks-admin.vercel.app/payment-processor/webhooks) · [Workflow](https://shadcnblocks-admin.vercel.app/payment-processor/payment-workflow) · [Simulation](https://shadcnblocks-admin.vercel.app/payment-processor/delivery-simulator) |

## AI Chat App · 81 routes

| Screen purpose | Options to present |
| --- | --- |
| Composers · 7 | **General composer** centers prompt input with model and context controls beside the send action. **Reference-led composer** puts selected material next to prompt entry. **Task or workflow entry** starts with a task mode, then offers its starter actions and prompt. [General](https://shadcnblocks-admin.vercel.app/ai-chat/composer-1) · [References](https://shadcnblocks-admin.vercel.app/ai-chat/composer-2) · [Workflow entry](https://shadcnblocks-admin.vercel.app/ai-chat/composer-4) |
| Conversations · 23 | **Conversation** pairs transcript and follow-up composer, with inline attachments, interactive questions, source links, or feedback as needed. **Execution conversation** adds inline tool results, approval and run status, checkpoints, and queued follow-ups. **Artifact workspace** keeps conversation and live preview, code, document, or terminal side by side, with artifact controls in that pane. **Review and continuation** groups versions, branches, retries, or compacted history around the affected message or artifact. [Transcript](https://shadcnblocks-admin.vercel.app/ai-chat/conversation-1) · [Execution](https://shadcnblocks-admin.vercel.app/ai-chat/conversation-9) · [Artifact](https://shadcnblocks-admin.vercel.app/ai-chat/conversation-7) · [Branching](https://shadcnblocks-admin.vercel.app/ai-chat/conversation-16) |
| API Platform · 20 | **Catalog and documentation** uses a searchable comparison table and a model detail with quick-start and reference tabs. **Usage and billing** puts period controls and metrics above activity charts or credit tables. **Operations and review** pairs filtered request, evaluation, incident, or batch lists with a selected record, time line, payload, or review form. **Playground** keeps input and configuration near the output preview. **Platform settings** groups project, organization, credential, and integration settings by section. [Models](https://shadcnblocks-admin.vercel.app/ai-chat/model-catalog) · [Usage](https://shadcnblocks-admin.vercel.app/ai-chat/usage-insights) · [Requests](https://shadcnblocks-admin.vercel.app/ai-chat/api-requests) · [Playground](https://shadcnblocks-admin.vercel.app/ai-chat/audio-playground) · [Settings](https://shadcnblocks-admin.vercel.app/ai-chat/project-settings) |
| Workflows and automations · 5 | **Workflow builder** places the step workspace beside configuration for the selected step. **Run monitor** puts live stages and their status next to selected execution details. **Run review** groups agent results and decisions around the run. Automation uses a **configuration form** for trigger and action settings or a **run history** with status tabs and an event trail. [Builder](https://shadcnblocks-admin.vercel.app/ai-chat/workflow-1) · [Execution](https://shadcnblocks-admin.vercel.app/ai-chat/workflow-2) · [Review](https://shadcnblocks-admin.vercel.app/ai-chat/workflow-3) · [Run history](https://shadcnblocks-admin.vercel.app/ai-chat/automation-run-history) |
| Documents and research · 8 | **Evidence reader** pairs conversation with a document or source and its references. **Authoring workspace** keeps editor and conversation together, with versions in a review panel. **Library** pairs a search or file table with a selected document. **Research brief** places editable brief and ordered plan in adjacent regions. **Evidence matrix** puts questions or claims in rows and sources in comparison columns. [Evidence reader](https://shadcnblocks-admin.vercel.app/ai-chat/pdf-evidence-chat) · [Authoring](https://shadcnblocks-admin.vercel.app/ai-chat/document-writing-workspace) · [Library](https://shadcnblocks-admin.vercel.app/ai-chat/knowledge-base) · [Brief](https://shadcnblocks-admin.vercel.app/ai-chat/research-brief-builder) · [Matrix](https://shadcnblocks-admin.vercel.app/ai-chat/evidence-comparison-matrix) |
| Applications · 6 | **Inspection or copilot** keeps the customer record or asset visible with contextual observations and actions. **Preview workspace** puts the mobile or media preview in the main region, with controls beside or below it. **Generation pipeline** keeps prompt and step controls near progress and results, with each generated output in a selectable card. [Inspection](https://shadcnblocks-admin.vercel.app/ai-chat/visual-inspection) · [Copilot](https://shadcnblocks-admin.vercel.app/ai-chat/embedded-commerce-copilot) · [Preview](https://shadcnblocks-admin.vercel.app/ai-chat/creative-canvas) · [Pipeline](https://shadcnblocks-admin.vercel.app/ai-chat/generation-pipeline) |
| Skills · 2 | **Skill library** gives a searchable catalog and selection detail for metadata and instructions. **Skills manager** groups installed and recent skill cards with their enablement switches and actions. [Library](https://shadcnblocks-admin.vercel.app/ai-chat/skill-library) · [Manager](https://shadcnblocks-admin.vercel.app/ai-chat/skills-manager) |
| Agents · 10 | **Agent editor** puts configuration, integrations, and skills beside a test or preview region. **Agent operations** pairs activity or execution list with trace details and a timeline. **Agent workspace** groups identity, availability, configuration tabs, and recent activity. **Agent canvas** puts relationships on the canvas and keeps selected-node actions and settings in the inspector region. [Editor](https://shadcnblocks-admin.vercel.app/ai-chat/agent-studio/builder) · [Traces](https://shadcnblocks-admin.vercel.app/ai-chat/agent-traces) · [Workspace](https://shadcnblocks-admin.vercel.app/ai-chat/agent-detail) · [Canvas](https://shadcnblocks-admin.vercel.app/ai-chat/canvas-workbench) |

## Workspaces · 60 routes

| Screen purpose | Options to present |
| --- | --- |
| Documents & Notes · 21 | **Document editor** uses toolbar or ribbon, document content, and optional outline or editing panel. **Notebook and knowledge workspace** places the notebook/page tree or collection next to the writing surface and contextual links. **Document review** pairs the document or PDF with comments, redlines, signing fields, or approval/status context. **Presentation studio** puts slide thumbnails beside the stage, with formatting controls and notes in their regions. **Knowledge home or plan** uses recent or discovery cards, or a detail view with milestones and related work. [Word processor](https://shadcnblocks-admin.vercel.app/workspaces/word-processor) · [Notebook](https://shadcnblocks-admin.vercel.app/workspaces/notebook) · [Redlines](https://shadcnblocks-admin.vercel.app/workspaces/contract-redlines) · [PDF workbench](https://shadcnblocks-admin.vercel.app/workspaces/pdf-workbench) · [Slide studio](https://shadcnblocks-admin.vercel.app/workspaces/slide-studio) · [Docs home](https://shadcnblocks-admin.vercel.app/workspaces/docs-home) |
| Sheets & Datatables · 9 | **Spreadsheet** keeps the ribbon and formula controls above the grid, with sheet tabs and zoom below. **Data workspace** puts view switching, filters, and field controls around the record grid or board. **Sheet canvas** pairs the data region with charts and formatting controls. Use the data workspace's table, board, or roadmap view according to the operator's task. [Spreadsheet](https://shadcnblocks-admin.vercel.app/workspaces/spreadsheet-workbench) · [Database](https://shadcnblocks-admin.vercel.app/workspaces/database-studio) · [Canvas](https://shadcnblocks-admin.vercel.app/workspaces/sheet-canvas) · [Roadmap](https://shadcnblocks-admin.vercel.app/workspaces/roadmap-base) |
| Design & Illustration · 14 | **Layered image or illustration editor** uses tool rail, canvas, and layer or appearance inspector. **Interface or layout editor** puts the page or artboard tree beside the stage and selection properties. **Canvas or whiteboard** places zoom and drawing tools around an open stage. **Photo or design inspector** keeps preview visible beside edit controls and presets. [Layers](https://shadcnblocks-admin.vercel.app/workspaces/image-studio) · [Interface](https://shadcnblocks-admin.vercel.app/workspaces/interface-design) · [Whiteboard](https://shadcnblocks-admin.vercel.app/workspaces/whiteboard) · [Photo](https://shadcnblocks-admin.vercel.app/workspaces/photo-development) |
| Media & Motion · 11 | **Timeline editor** places media or layer selection and preview above tracks, with playback, selection, and property controls close to their surfaces. **Transcript-led editor** puts text review and playback together. **Review workspace** keeps preview, timeline context, and review or approval controls in assigned regions. **Audio studio** places track or source controls next to the mixer and transport, with meters and mastering panels grouped by purpose. [Video](https://shadcnblocks-admin.vercel.app/workspaces/video-editing) · [Transcript](https://shadcnblocks-admin.vercel.app/workspaces/transcript-editor) · [Review](https://shadcnblocks-admin.vercel.app/workspaces/review) · [Music](https://shadcnblocks-admin.vercel.app/workspaces/music-studio) · [Mastering](https://shadcnblocks-admin.vercel.app/workspaces/mastering) |
| 3D & Materials · 5 | **Model editing** keeps the viewport central, object navigation on one side, and transform controls in the inspector. **Scene assembly** organizes objects and assets around the viewport with world/material controls and optional animation timeline. **Terrain editing** keeps scene and terrain tools in designated regions alongside the viewport. [Model](https://shadcnblocks-admin.vercel.app/workspaces/3d-modeling) · [Scene](https://shadcnblocks-admin.vercel.app/workspaces/game-scene) · [Terrain](https://shadcnblocks-admin.vercel.app/workspaces/terrain-editor) |

## Todo · 14 routes

| Screen purpose | Options to present |
| --- | --- |
| Tasks · 5 | **Task collection** uses search, filters, and view controls above list, board, or calendar. Rules for grouping, completion, subtasks, and drag controls follow the selected view. Today, upcoming, and important are scopes for the same collection. **Task editor** groups required task fields and repeatable subtasks before the save action. [Collection](https://shadcnblocks-admin.vercel.app/todo) · [Editor](https://shadcnblocks-admin.vercel.app/todo/tasks/new) |
| Projects · 5 | **Project task collection** puts project identity and summary above its active task group and local actions. Its example projects vary the content and available tasks. [Project tasks](https://shadcnblocks-admin.vercel.app/todo/projects/work) |
| Manage · 4 | Choose **activity timeline** to review changes, **settings** for grouped preferences, **trash** for recoverable records and restore actions, or **notification center** for message status and filtering. [Activity](https://shadcnblocks-admin.vercel.app/todo/activity) · [Settings](https://shadcnblocks-admin.vercel.app/todo/settings) · [Trash](https://shadcnblocks-admin.vercel.app/todo/deleted) · [Notifications](https://shadcnblocks-admin.vercel.app/todo/notifications) |

## Original · 11 routes

| Screen purpose | Options to present |
| --- | --- |
| Dashboards · 3 | **Metrics and activity** puts headline numbers above charts and filtered recent records. **Executive overview** emphasizes KPI summaries and trends in separate cards. [Dashboard 10](https://shadcnblocks-admin.vercel.app/original/dashboard-10) · [Dashboard 11](https://shadcnblocks-admin.vercel.app/original/dashboard-11) · [Dashboard 12](https://shadcnblocks-admin.vercel.app/original/dashboard-12) |
| Users and Tasks · 2 | **User directory table** leads with identity, then role or status and row actions. **Task table** places status, priority, and filter controls around comparison rows. [Users](https://shadcnblocks-admin.vercel.app/original/users) · [Tasks](https://shadcnblocks-admin.vercel.app/original/tasks) |
| Settings · 6 | **Settings form** fixes a settings navigation region beside a titled card with field groups and a section action. **Billing and plan management** groups payment details, current plan, features, and actions by task. **Connected apps** groups integration identity, connection state, and actions in repeated cards. **Notification preferences** groups labelled switches by channel or preference. Store these options under `blocks/admin/settings/`. [General](https://shadcnblocks-admin.vercel.app/original/settings) · [Profile](https://shadcnblocks-admin.vercel.app/original/settings/profile) · [Billing](https://shadcnblocks-admin.vercel.app/original/settings/billing) · [Plans](https://shadcnblocks-admin.vercel.app/original/settings/plans) · [Apps](https://shadcnblocks-admin.vercel.app/original/settings/connected-apps) · [Notifications](https://shadcnblocks-admin.vercel.app/original/settings/notifications) |

## Developers · 4 routes

| Screen purpose | Options to present |
| --- | --- |
| Dev Tools · 4 | **Usage overview** puts time controls near traffic metrics and the breakdown. **Credential management** groups environment, API version, and key lists in sections with local actions. **Webhook management** uses an endpoint table with status and event controls. **Event and log explorer** keeps filters beside the event table and puts selected-event details in a separate region. [Usage](https://shadcnblocks-admin.vercel.app/developers/overview) · [API keys](https://shadcnblocks-admin.vercel.app/developers/api-keys) · [Webhooks](https://shadcnblocks-admin.vercel.app/developers/webhooks) · [Log explorer](https://shadcnblocks-admin.vercel.app/developers/events-&-logs) |

## Pages · 8 routes

| Screen purpose | Options to present |
| --- | --- |
| Auth · 3 | **Sign-in card** groups credentials and the sign-in action, with recovery navigation nearby. **Registration card** uses the same hierarchy for account creation and a return to sign-in. **Recovery card** puts instructions above the identity input and next action. [Login](https://shadcnblocks-admin.vercel.app/login) · [Register](https://shadcnblocks-admin.vercel.app/register) · [Recovery](https://shadcnblocks-admin.vercel.app/forgot-password) |
| Errors · 5 | **Access or missing page** centers the status and explanation with a route back. **Service failure or maintenance** gives the problem and a recovery, retry, or information action. Use the same error-page hierarchy across the five states. [401](https://shadcnblocks-admin.vercel.app/401) · [403](https://shadcnblocks-admin.vercel.app/403) · [404](https://shadcnblocks-admin.vercel.app/404) · [500](https://shadcnblocks-admin.vercel.app/error) · [503](https://shadcnblocks-admin.vercel.app/503) |

## Implementation and review

The reference checks included selecting the Variants tab on a product
detail, switching the Todo collection to Kanban, opening the spreadsheet
Formulas ribbon, checking the side terminal in a conversation, and inspecting
labelled notification switches in settings.
[Product detail](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-2) ·
[Todo](https://shadcnblocks-admin.vercel.app/todo) ·
[Spreadsheet](https://shadcnblocks-admin.vercel.app/workspaces/spreadsheet-workbench) ·
[Conversation](https://shadcnblocks-admin.vercel.app/ai-chat/conversation-6) ·
[Notification settings](https://shadcnblocks-admin.vercel.app/original/settings/notifications)

For each selected option, expand the catalog entry into a composition contract
with required slots, allowed block variants, card nesting, field presentation,
and explicit interaction states. Use a gallery example built from the same
bundled components a project will use. Review it with two plausible field sets
where project schema variation matters. For an existing UI, map pages to these
options and verify their real actions after replacing their composition.
