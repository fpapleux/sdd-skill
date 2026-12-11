# Admin block index

## Customer account and contact form

Account fields, contact methods, and communication preferences

- Best for: Editing account identity and ways to contact a customer
- Placement: Identity and contacts lead the editor.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-account-and-contact-form/index.tsx`

## Customer address editor

Billing fields and repeatable labeled shipping address sections

- Best for: Managing several delivery destinations on one account
- Placement: Billing card followed by repeatable shipping addresses.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-address-editor/index.tsx`

## Customer details panel

Labeled account and contact details, shipping summary, and segment badges

- Best for: Showing the record an operator needs for support or account review
- Placement: Context column beside related purchases and activity.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-details-panel/index.tsx`

## Customer filter controls

Search, segment tabs, date filter, and value-band filter

- Best for: Finding customers by segment or purchase activity
- Placement: Collection choices above the queue toolbar.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-filter-controls/index.tsx`

## Customer saved payment methods

Masked card summaries and method actions

- Best for: Reviewing payment methods associated with an account
- Placement: Payment methods card below address sections.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-saved-payment-methods/index.tsx`

## Customer summary card

Name, identity or contact summary, order count, average order, and latest order

- Best for: Comparing customer accounts in a grid
- Placement: Grid result immediately below customer search.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/customers/customer-summary-card/index.tsx`

## Activity feed

Card, list of timestamped events, and actor labels or avatars

- Best for: Answering what changed recently and who acted
- Placement: Activity region below operational summaries.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/activity-feed/index.tsx`

## Category breakdown

Card, proportional chart, legend, and category shares

- Best for: Showing how revenue, products, or orders split across categories
- Placement: category distribution
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/category-breakdown/index.tsx`

## Channel performance

Card, channel legend, ranked rows, and counts or percentages

- Best for: Comparing the contribution of sales or acquisition channels
- Placement: ranked sales channels
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/channel-performance/index.tsx`

## Comparison chart

Card, chart, period legend, and current total

- Best for: Comparing the same metric across periods
- Placement: period comparison
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/comparison-chart/index.tsx`

## Fulfillment breakdown

Card, status badges, stage counts, and proportional progress

- Best for: Showing how orders are distributed across fulfillment stages
- Placement: fulfillment stages
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/fulfillment-breakdown/index.tsx`

## KPI summary

Card, metric labels and values, prior-period values, and trend indicators

- Best for: Summarizing a handful of headline measures at the top of a dashboard
- Placement: headline measures
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/kpi-summary/index.tsx`

## Metric sparkline card

Card, one value, a trend indicator, and a compact chart

- Best for: Showing a single metric and its recent movement in a small slot
- Placement: compact trend
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/metric-sparkline-card/index.tsx`

## Recent orders

Card, list toolbar, DataTable, status badges, and pagination

- Best for: Bringing a compact view of recent orders into an overview
- Placement: Searchable transaction card below operational summaries.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/dashboard/recent-orders/index.tsx`

## Order context panel

Customer and shipment summaries with links to related records

- Best for: Keeping related records close to the order detail
- Placement: Side column next to order lines and progress.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-context-panel/index.tsx`

## Order detail summary

Order identifiers, dates, source, status, and settlement fields

- Best for: Giving a sales or support operator the core order context
- Placement: First information card in the order detail.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-detail-summary/index.tsx`

## Order fulfillment progress

Stage labels, current state, and progress indicators

- Best for: Showing how far an order has moved through fulfillment
- Placement: Stage progression in the tracking card region.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-fulfillment-progress/index.tsx`

## Order line summary

Line-item rows, quantities, prices, and a totals section

- Best for: Reviewing a draft order or explaining a finalized total
- Placement: Persistent total card beside the order editor or above payment terms.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-line-summary/index.tsx`

## Order list controls

Status tabs, search, date and source filters, and an order count

- Best for: Finding orders by their operational status or origin
- Placement: Collection choices above the queue toolbar.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-list-controls/index.tsx`

## Order product picker

Search by product or SKU, stock and price rows, and add actions

- Best for: Selecting products while creating or editing an order
- Placement: Product selection column in the first order entry step.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-product-picker/index.tsx`

## Order status board

Status columns, order cards, and column actions

- Best for: Scanning order queues by stage
- Placement: Nested order cards under current fulfillment stage.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/orders/order-status-board/index.tsx`

## Inventory card

Product image, SKU, status and channel badges, prices, stock, and actions

- Best for: Comparing inventory at a glance in a grid
- Placement: Grid card with media first and local actions last.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/inventory-card/index.tsx`

## Product basics form

Titled identity card with project-supplied form fields. Name, SKU, barcode, category, and description are examples.

- Best for: Creating or editing a catalog item's core information
- Placement: First card in grouped editor or first wizard step.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-basics-form/index.tsx`

## Product detail tabs

Tabs and product information sections for identity, measurements, purchasing, and sales

- Best for: Organizing a product detail page with several kinds of information
- Placement: Below product identity and header actions.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-detail-tabs/index.tsx`

## Product filter panel

Search, product status and type choices, stock, category, price, and sort controls

- Best for: Narrowing a catalog by inventory and merchandising attributes
- Placement: Above a list or beside compact rows when expanded.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-filter-panel/index.tsx`

## Product List Table

Collection tabs above a search and filter toolbar, sortable table, leading thumbnail-and-name cell, and trailing row actions

- Best for: Browsing a catalog where visual recognition and comparison across rows both matter
- Placement: Collection controls, toolbar, column management and table in that order.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-list-table/index.tsx`

## Product pricing form

Base price, discounted price, and currency fields

- Best for: Keeping core pricing inputs together in an edit screen
- Placement: Secondary editor column or pricing step.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-pricing-form/index.tsx`

## Product variant editor

Repeating option and value controls, price and quantity fields, and row actions

- Best for: Managing SKU variants with different attributes, prices, or quantities
- Placement: Repeating editable records below media or in the variants step.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-variant-editor/index.tsx`

## Product wizard step

Shared step progress and navigation around a product form section

- Best for: Splitting a long product form into focused steps
- Placement: Step progress above active section, backward and forward actions below.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/products/product-wizard-step/index.tsx`

## Shipment activity timeline

Timestamped updates, location labels, and event descriptions

- Best for: Reviewing handoffs, scans, and delivery exceptions
- Placement: Activity region below operational summaries.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipment-activity-timeline/index.tsx`

## Shipment filter controls

Status tabs, search, date and service filters, and advanced filter controls

- Best for: Narrowing a shipment queue by service or delivery state
- Placement: Collection choices above the queue toolbar.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipment-filter-controls/index.tsx`

## Shipment progress

Created, confirmed, in-transit, and delivered milestones with current stage

- Best for: Showing the shipment's progress at a glance
- Placement: Stage progression in the tracking card region.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipment-progress/index.tsx`

## Shipment status row

Shipment identity, status, and latest delivery update

- Best for: Scanning many shipments in a list
- Placement: Shipment queue result, latest update after its linked identity.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipment-status-row/index.tsx`

## Shipment tracking summary

Carrier, service, estimated delivery, route, and current hub

- Best for: Answering where a shipment is and when it is expected
- Placement: Carrier and ETA above the stage and history cards.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipment-tracking-summary/index.tsx`

## Shipping label form section

Package details, shipping form fields, and notes

- Best for: Creating or editing a shipping label
- Placement: One form card each for routing, package fields and notes.
- Areas: Ecommerce
- Implementation: `components/blocks/admin/ecommerce/shipments/shipping-label-form-section/index.tsx`

## Integration card

Integration name and identity, connection status, details and connect/manage actions

- Best for: Reviewing available or connected applications
- Placement: Use one card per integration in the settings content region.
- Areas: Original
- Implementation: `components/blocks/admin/settings/integration-card/index.tsx`

## Preference group

Section heading, related switch fields, help and save action

- Best for: Managing notification or account preferences
- Placement: Group related switches above the section save action.
- Areas: Todo, Original
- Implementation: `components/blocks/admin/settings/preference-group/index.tsx`

## Settings navigation

Section navigation, selected region, page title

- Best for: Keeping settings pages consistent across product areas
- Placement: Beside the selected settings section.
- Areas: Original, Todo
- Implementation: `components/blocks/admin/settings/settings-navigation/index.tsx`

## Account access card

Heading, credential or identity fields, primary action, and navigation to related access screens

- Best for: Sign-in, registration, and recovery
- Placement: Within the access template card, place related navigation after submission.
- Areas: Pages
- Implementation: `components/blocks/admin/shared/account-access-card/index.tsx`

## Activity and health panel

Status summary, recent events or exceptions, and detail action

- Best for: Monitoring fulfillment, processor health, runs, or delivery
- Placement: Keep high-level health, events and their details together.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/activity-and-health-panel/index.tsx`

## Admin shell

Sidebar groups, current navigation state, breadcrumb region, page header

- Best for: App-wide orientation and predictable page structure
- Placement: Surrounds preview or project content with current navigation and header utilities.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/admin-shell/index.tsx`

## Amount field

Label, currency indicator, input, and optional help

- Best for: Pricing, billing, and other currency entry
- Placement: Inside the pricing card, next to related amounts.
- Areas: Admin
- Implementation: `components/blocks/admin/shared/amount-field/index.tsx`

## Artifact pane

Document, preview, code or terminal, with tabs, copy or expand controls

- Best for: Working with artifacts alongside a conversation
- Placement: Keep representation controls above the active preview.
- Areas: AI Chat App
- Implementation: `components/blocks/admin/shared/artifact-pane/index.tsx`

## Asset library and preview

Search or grouped assets, selected item, preview or insertion action

- Best for: Reusing media, files, tools, or skills in a workspace
- Placement: Keep the searchable library to the left of the selected preview.
- Areas: AI Chat App, Workspaces
- Implementation: `components/blocks/admin/shared/asset-library-and-preview/index.tsx`

## Breakdown card

Labelled categories, counts or shares, legend or proportional bar

- Best for: Explaining how a total splits by channel, status, or category
- Placement: Distribution below the main metric or alongside its comparison.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/breakdown-card/index.tsx`

## Calendar or timeline workspace

Date navigation, lane or record labels, scheduled items

- Best for: Planning by date with a calendar or a Gantt layout
- Placement: Place period controls above the calendar grid or aligned issue lanes.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/calendar-or-timeline-workspace/index.tsx`

## Canvas viewport

Primary working surface, selection and navigation affordances, zoom

- Best for: Editing visual, media, and 3D work
- Placement: Keep selectable project content and viewport zoom together.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/canvas-viewport/index.tsx`

## Command palette

Keyboard shortcut, search, grouped destinations and commands

- Best for: Finding a page or action across an admin app
- Placement: Header search trigger; keyboard shortcut opens grouped commands.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/command-palette/index.tsx`

## Comparison chart card

Chart, unit, period or series controls, legend, and summary

- Best for: Comparing periods, channels, regions, or performance categories
- Placement: Wide comparison card beside ranked or summary data.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/comparison-chart-card/index.tsx`

## Composer

Prompt input, context attachments, model or mode controls, submission

- Best for: Starting tasks or continuing a conversation
- Placement: Keep the prompt above context, model and submit controls.
- Areas: AI Chat App
- Implementation: `components/blocks/admin/shared/composer/index.tsx`

## Credential summary

Environment, masked value, metadata and authorized controls

- Best for: Presenting credential status in developer settings
- Placement: Within the current environment’s credentials section.
- Areas: Developers
- Implementation: `components/blocks/admin/shared/credential-summary/index.tsx`

## Dependency map

Nodes, connectors, selection and viewport controls

- Best for: Showing relationships and critical paths in a graph
- Placement: Graph controls precede the connected work items and their selected dependency detail.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/dependency-map/index.tsx`

## Detail navigation

Tabs with selected state and labelled panel connection

- Best for: Switching among overview, activity, inventory, and related views
- Placement: Above the related content, inside the primary detail column.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/detail-navigation/index.tsx`

## Document review panel

Comments, changes, approvals or signing context for the selected content

- Best for: Editing or approving text, PDF, and agreements
- Placement: Group comments, comment entry and approval beside the selected content.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/document-review-panel/index.tsx`

## Event timeline

Event title, timestamp, description, and optional actor or location

- Best for: Reviewing shipment history, execution, or record activity
- Placement: Activity card body, newest event first.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/event-timeline/index.tsx`

## Evidence comparison

Claims or questions, labelled source columns, reference affordances

- Best for: Reviewing differences between sources
- Placement: Put claims in rows, source findings in columns and citation detail below.
- Areas: AI Chat App
- Implementation: `components/blocks/admin/shared/evidence-comparison/index.tsx`

## Filter sidebar

Titled filter groups, counts, sort, and reset

- Best for: Managing several simultaneous filters while keeping results in view
- Placement: Persistent secondary column before results.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/filter-sidebar/index.tsx`

## Form section card

Title, help, project-supplied fields, field errors and related actions

- Best for: Grouping identity, pricing, contact, shipping, or preference inputs
- Placement: Outer card enclosing one related group of fields.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/form-section-card/index.tsx`

## KPI strip

Metric labels and values, comparison period and delta

- Best for: Showing headline measures before charts or a list
- Placement: First row under the dashboard header.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/kpi-strip/index.tsx`

## Labelled switch field

Switch followed by its associated label and optional help

- Best for: Editing an on/off setting consistently
- Placement: Switch precedes its associated label and help.
- Areas: Admin
- Implementation: `components/blocks/admin/shared/labelled-switch-field/index.tsx`

## List toolbar

Search, collection or status controls, filters, and list actions

- Best for: Refining results above a list or table
- Placement: Above the results, below collection choices.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/list-toolbar/index.tsx`

## Message thread

Ordered messages, attachments, source links, message actions and follow-up entry

- Best for: Conversational work and inline responses
- Placement: Order messages by time and place follow-up entry below the thread.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/message-thread/index.tsx`

## Metric card

Headline value, supporting context and optional sparkline

- Best for: Highlighting one metric or a compact trend
- Placement: Compact trend slot beside other supporting metrics.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/metric-card/index.tsx`

## Notes and comments

Entry area, posted items, actor and time

- Best for: Adding durable context to a record
- Placement: Dedicated card beside the relevant record details.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/notes-and-comments/index.tsx`

## Notification menu

Unread count, grouped alert previews, open or dismiss actions

- Best for: Checking new alerts in the shell
- Placement: Trailing header trigger with unread count.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/notification-menu/index.tsx`

## Page, layer, or object navigator

Hierarchical items, visible selection, relevant item controls

- Best for: Choosing a document page, layer, object or scene asset
- Placement: Place grouped navigation before the active surface.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/page-layer-or-object-navigator/index.tsx`

## Progress milestones

Ordered stages, current stage, completed and remaining states

- Best for: Showing shipment, order, wizard, or execution progress
- Placement: Immediately below the current stage summary.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/progress-milestones/index.tsx`

## Ranked comparison

Ranked rows, metric values and supporting labels

- Best for: Comparing regions, channels, models, or sources
- Placement: Ranked rows inside the channel or region card.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/ranked-comparison/index.tsx`

## Record card

Media or identity group, status, key facts, and scoped actions

- Best for: Browsing products, teams, customers, or integrations visually
- Placement: One card per collection item; local actions in the heading.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/record-card/index.tsx`

## Record detail header

Breadcrumb or back control, title, status, metadata, primary and secondary actions

- Best for: Orienting the operator before a record's detail regions
- Placement: In the detail page header, above the main card regions.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/record-detail-header/index.tsx`

## Record identity cell

Thumbnail or avatar, linked name, and optional supporting text

- Best for: Leading a table row with a recognizable record
- Placement: Leading cell, thumbnail immediately before the linked name.
- Areas: Admin
- Implementation: `components/blocks/admin/shared/record-identity-cell/index.tsx`

## Record row actions

Named menu trigger and actions for that row

- Best for: Exposing local commands at the trailing edge of a record
- Placement: Trailing edge of a record.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/record-row-actions/index.tsx`

## Repeating field group

Repeated labelled inputs, add/remove actions, and local errors

- Best for: Variants, addresses, recipients, line items, or subtasks
- Placement: Repeatable inputs inside their owning form card.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/repeating-field-group/index.tsx`

## Results table

Sortable headers, comparison rows, selection, and pagination when configured

- Best for: Comparing products, customers, orders, transactions, and logs
- Placement: Below search and filters with pagination in its footer.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/results-table/index.tsx`

## Run and approval status

Ordered steps, pending decision, activity state and result

- Best for: Reviewing an automation, workflow, or agent run
- Placement: Place ordered stages before the selected stage context and permitted decision.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/run-and-approval-status/index.tsx`

## Selection and detail panes

Selectable collection, persistent selection, preview or detail region

- Best for: Reading inbox items, invoices, logs, documents, and traces
- Placement: Keep the selection visible alongside the active detail.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/selection-and-detail-panes/index.tsx`

## Selection inspector

Titled property groups and fields for the current selection

- Best for: Editing properties beside the selected item
- Placement: Place the selected item’s property fields beside its working surface.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/selection-inspector/index.tsx`

## Sheet workspace

Grid, formula bar, sheet tabs, selection and zoom

- Best for: Spreadsheet and tabular analysis work
- Placement: Above the grid show the address and editable value. Put sheet tabs and zoom beneath it.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/sheet-workspace/index.tsx`

## Slide navigator and stage

Thumbnail sequence, selected slide, main stage and notes

- Best for: Creating or reviewing presentations
- Placement: Keep slide thumbnails beside the stage with notes beneath the current slide.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/slide-navigator-and-stage/index.tsx`

## Stage board

Stage heading and count, record cards, stage actions, and move controls

- Best for: Handling orders, issues, tasks, or pipeline records by stage
- Placement: One column per stage, with stage controls before its record cards.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/stage-board/index.tsx`

## Status and recovery card

State, message and appropriate recovery action

- Best for: Missing pages, access errors, and service interruptions
- Placement: Center the status and explanation above its recovery or navigation action.
- Areas: Pages
- Implementation: `components/blocks/admin/shared/status-and-recovery-card/index.tsx`

## Step navigation

Current step, progress, back and next, final action

- Best for: Multi-step forms, setup, and onboarding
- Placement: Progress before the active section and controls after it.
- Areas: Admin screens
- Implementation: `components/blocks/admin/shared/step-navigation/index.tsx`

## Tool result or trace panel

Step identity, input/result summary, timing, expandable detail

- Best for: Inspecting execution and troubleshooting
- Placement: Place the selected execution detail beside the stage list.
- Areas: AI Chat App
- Implementation: `components/blocks/admin/shared/tool-result-or-trace-panel/index.tsx`

## Track timeline

Time ruler, playhead, lanes, clips and transport

- Best for: Audio, video, motion, and animation
- Placement: Place transport and the time ruler directly above selectable clips in labelled lanes.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/track-timeline/index.tsx`

## Version and change review

Version selection, preview or diff, review actions

- Best for: Reviewing revisions or handing off changes
- Placement: Place revision selection and the change before the review action.
- Areas: AI Chat App, Workspaces
- Implementation: `components/blocks/admin/shared/version-and-change-review/index.tsx`

## Workspace toolbar or ribbon

Contextual tool groups, active tab, local actions

- Best for: Editing documents, sheets, slides, or media
- Placement: Keep the active tool group and its actions above or beside the working surface.
- Areas: Workspaces
- Implementation: `components/blocks/admin/shared/workspace-toolbar-or-ribbon/index.tsx`
