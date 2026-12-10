# Ecommerce block inventory

This is the first inventory for [change 0045](proposal.md), based on the
rendered Ecommerce demo. A screen composition fixes the layout and interaction
patterns for a screen purpose. Its blocks provide the individual regions and
components. These are draft entries for the standard.

## Dashboard

Proposed home `blocks/admin/ecommerce/dashboard/`. The demo shows several
ways to combine KPI summaries, charts, tables, and feeds.
[Dashboard 1](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-1) ·
[Dashboard 2](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-2) ·
[Dashboard 3](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-3) ·
[Dashboard 6](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-6) ·
[Dashboard 7](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-7)

| Block | Contains | Best used for |
| --- | --- | --- |
| KPI summary | Card, metric labels and values, prior-period values, and trend indicators | Summarizing a handful of headline measures at the top of a dashboard |
| Comparison chart | Card, chart, period legend, and current total | Comparing the same metric across periods |
| Metric sparkline card | Card, one value, a trend indicator, and a compact chart | Showing a single metric and its recent movement in a small slot |
| Category breakdown | Card, proportional chart, legend, and category shares | Showing how revenue, products, or orders split across categories |
| Channel performance | Card, channel legend, ranked rows, and counts or percentages | Comparing the contribution of sales or acquisition channels |
| Fulfillment breakdown | Card, status badges, stage counts, and proportional progress | Showing how orders are distributed across fulfillment stages |
| Recent orders | Card, list toolbar, DataTable, status badges, and pagination | Bringing a compact view of recent orders into an overview |
| Activity feed | Card, list of timestamped events, and actor labels or avatars | Answering what changed recently and who acted |

## Products

Proposed home `blocks/admin/ecommerce/products/`. The demo shows
searchable lists, inventory grids, tabbed details, and both single-page
and multi-step editing.
[Product list 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-1) ·
[Product list 2](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-2) ·
[Product list 4](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-4) ·
[Product detail](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-1) ·
[Add product](https://shadcnblocks-admin.vercel.app/ecommerce/add-product) ·
[Product wizard](https://shadcnblocks-admin.vercel.app/ecommerce/add-product-2)

### Screen compositions

For a product list, select one of the four listed compositions. For product
detail, select one of the two detail compositions. The selected composition
defines the order, grouping, and interaction of its regions. The page supplies
its data fields, labels, and available actions in the catalogued slots.

| Screen purpose | Allowed composition | Defining layout and behavior | When to use it |
| --- | --- | --- | --- |
| Product list | Thumbnail table | Header action, collection tabs, search and filter toolbar, then a sortable table. The first cell groups the thumbnail and linked product name. Attribute columns follow, with row actions at the end. | Comparing products across several attributes. [Product List 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-1) |
| Product list | Inventory card grid | Header action and filter toolbar above a grid. Each card groups image and product identity, status and channel tags, then pricing, stock, variant count, and actions. | Scanning inventory by product image and seeing stock and pricing together. [Product List 2](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-2) |
| Product list | Catalog performance grid | Header action, KPI strip, then search and filters above product cards. Each card combines product media and identity with a panel for the selected product's metrics. | Reviewing catalog performance while browsing products. [Product List 3](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-3) |
| Product list | Filter sidebar with compact rows | Persistent filter panel beside compact product rows. Place result count above the rows and group product identity and attributes within each row. | Merchandising tasks that depend on several filters at once. [Product List 4](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-4) |
| Product detail | Product information and stock | Identity and status in the header with actions on the right, then tabs. The general-information view places media and titled information cards in the main column, with a stock card beside them. Inside the stock card, the quantity summary sits above location rows. | Reviewing one product's attributes and current stock by location. [Product Detail 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-1) |
| Product detail | Variant-focused overview | Identity, status, and variant actions in the header, then tabs. Media sits beside stock metric cards and a lineup of variant cards. Selecting a variant updates the media focus and selected context. | Reviewing and managing a product with several variants. [Product Detail 2](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-2) |
| Product edit | Grouped product editor | Save and draft actions in the header. Main content groups identity, media, and variants in cards. A secondary column holds pricing and related settings. | Editing multiple areas of a product in one view. [Edit Product](https://shadcnblocks-admin.vercel.app/ecommerce/edit-product/radiance-ritual-set) |
| Product edit | Product setup wizard | Step progress precedes the active form section. Each step groups related fields and uses shared step navigation. | Guiding the operator through a longer product setup or edit. [Edit Product 2](https://shadcnblocks-admin.vercel.app/ecommerce/edit-product-2/radiance-ritual-set) |

### Field and card rules

| Field or region | Presentation rule |
| --- | --- |
| Editable on/off setting | Place an accessible switch before its label, with optional help below the label. The project supplies the label and current state. The In stock control is the reference. [Edit Product](https://shadcnblocks-admin.vercel.app/ecommerce/edit-product/radiance-ritual-set) |
| Read-only status | Show the status as a text badge in the position defined by the composition. An available status-changing action uses the separate labelled control. [Product Detail 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-1) |
| Product identity in a table | Put the small thumbnail immediately before the linked product name in the first cell. Place additional fields in their configured columns. [Product List 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-1) |
| Editable currency amount | Show a labelled amount input with currency context. Group related amounts, such as base and discounted price, within the pricing card. [Edit Product](https://shadcnblocks-admin.vercel.app/ecommerce/edit-product/radiance-ritual-set) |
| Main content, subsections, and actions | Use cards for coherent content groups and repeatable records. Nest a card when it introduces a distinct summary or interactive item, such as the quantity summary inside the stock card. Put screen actions in the header and local actions inside the card they affect. [Product Detail 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-1) · [Product Detail 2](https://shadcnblocks-admin.vercel.app/ecommerce/product-detail-2) |

### Constituent blocks

| Block | Contains | Best used for |
| --- | --- | --- |
| Product List Table | Collection tabs above a search and filter toolbar, sortable table, leading thumbnail-and-name cell, and trailing row actions | Browsing a catalog where visual recognition and comparison across rows both matter |
| Product filter panel | Search, product status and type choices, stock, category, price, and sort controls | Narrowing a catalog by inventory and merchandising attributes |
| Inventory card | Product image, SKU, status and channel badges, prices, stock, and actions | Comparing inventory at a glance in a grid |
| Product detail tabs | Tabs and product information sections for identity, measurements, purchasing, and sales | Organizing a product detail page with several kinds of information |
| Product basics form | Titled identity card with project-supplied form fields. Name, SKU, barcode, category, and description are examples. | Creating or editing a catalog item's core information |
| Product variant editor | Repeating option and value controls, price and quantity fields, and row actions | Managing SKU variants with different attributes, prices, or quantities |
| Product pricing form | Base price, discounted price, and currency fields | Keeping core pricing inputs together in an edit screen |
| Product wizard step | Shared step progress and navigation around a product form section | Splitting a long product form into focused steps |

### Product List Table

The reference puts an add action in the page header, then collection tabs,
search and filters, and a table-management control above the table. The first
cell groups a small product thumbnail and the product name side by side.
Both point to the same detail page. Sortable attribute columns sit between
that cell and the row actions. The stock column pairs a quantity and
availability label with a progress bar.
[Product List 1](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-1)

The proposed block lives at
`blocks/admin/ecommerce/products/product-list-table/`. It assembles the list
controls and table within the existing SDD `ListPage`. Each product row
starts with a linked thumbnail and name in one cell. The project supplies
the product name, image, detail link, and any additional columns and actions.
Tabs, filters, and table management appear when configured. The demo's SKU,
Category, Supplier, Current Stock, and Unit Price make a useful gallery
example. A warehouse can supply location and reorder status in the same
composition.

When a screen calls for a tabular product catalog with thumbnails, the
agent should consider this block from the index. The page spec can name
`Product List Table` in the `ListPage` content and identify the project's
columns and actions. Verify the composition in the gallery and on the
finished screen: each row's first cell contains the thumbnail beside the
linked product name, the configured attributes follow, and any row actions
sit at the end. Use two sets of example columns to verify that the row
composition works with different product fields.

## Orders

Proposed home `blocks/admin/ecommerce/orders/`. The demo pairs order lists
and status boards with detail, fulfillment, and entry views.
[Order list](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-1) ·
[Order board](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-2) ·
[Sales orders](https://shadcnblocks-admin.vercel.app/ecommerce/order-list-3) ·
[Create order](https://shadcnblocks-admin.vercel.app/ecommerce/add-order) ·
[Fulfillment detail](https://shadcnblocks-admin.vercel.app/ecommerce/order-detail-1) ·
[Sales order detail](https://shadcnblocks-admin.vercel.app/ecommerce/order-detail-2)

| Block | Contains | Best used for |
| --- | --- | --- |
| Order list controls | Status tabs, search, date and source filters, and an order count | Finding orders by their operational status or origin |
| Order status board | Status columns, order cards, and column actions | Scanning order queues by stage |
| Order product picker | Search by product or SKU, stock and price rows, and add actions | Selecting products while creating or editing an order |
| Order line summary | Line-item rows, quantities, prices, and a totals section | Reviewing a draft order or explaining a finalized total |
| Order detail summary | Order identifiers, dates, source, status, and settlement fields | Giving a sales or support operator the core order context |
| Order fulfillment progress | Stage labels, current state, and progress indicators | Showing how far an order has moved through fulfillment |
| Order context panel | Customer and shipment summaries with links to related records | Keeping related records close to the order detail |

## Customers

Proposed home `blocks/admin/ecommerce/customers/`. Customer list, detail,
and editing views expose contact, address, and transaction context.
[Customer list](https://shadcnblocks-admin.vercel.app/ecommerce/customer-list-1) ·
[Customer detail](https://shadcnblocks-admin.vercel.app/ecommerce/customer-detail-1) ·
[Add customer](https://shadcnblocks-admin.vercel.app/ecommerce/add-customer)

| Block | Contains | Best used for |
| --- | --- | --- |
| Customer filter controls | Search, segment tabs, date filter, and value-band filter | Finding customers by segment or purchase activity |
| Customer summary card | Name, identity or contact summary, order count, average order, and latest order | Comparing customer accounts in a grid |
| Customer details panel | Labeled account and contact details, shipping summary, and segment badges | Showing the record an operator needs for support or account review |
| Customer account and contact form | Account fields, contact methods, and communication preferences | Editing account identity and ways to contact a customer |
| Customer address editor | Billing fields and repeatable labeled shipping address sections | Managing several delivery destinations on one account |
| Customer saved payment methods | Masked card summaries and method actions | Reviewing payment methods associated with an account |

## Shipments

Proposed home `blocks/admin/ecommerce/shipments/`. The list shows
filtering and delivery states. The detail page shows carrier, route,
progress, and activity.
[Shipment list](https://shadcnblocks-admin.vercel.app/ecommerce/shipment-list-1) ·
[Shipment detail](https://shadcnblocks-admin.vercel.app/ecommerce/shipment-detail-1) ·
[Shipping label form](https://shadcnblocks-admin.vercel.app/ecommerce/add-shipping)

| Block | Contains | Best used for |
| --- | --- | --- |
| Shipment filter controls | Status tabs, search, date and service filters, and advanced filter controls | Narrowing a shipment queue by service or delivery state |
| Shipment status row | Shipment identity, status, and latest delivery update | Scanning many shipments in a list |
| Shipment tracking summary | Carrier, service, estimated delivery, route, and current hub | Answering where a shipment is and when it is expected |
| Shipment progress | Created, confirmed, in-transit, and delivered milestones with current stage | Showing the shipment's progress at a glance |
| Shipment activity timeline | Timestamped updates, location labels, and event descriptions | Reviewing handoffs, scans, and delivery exceptions |
| Shipping label form section | Package details, shipping form fields, and notes | Creating or editing a shipping label |

## Shared blocks surfaced by Ecommerce

Proposed home `blocks/admin/shared/`. The index can reference these
blocks from any Ecommerce subsection that uses them.
[Dashboard shell](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-1) ·
[Product list](https://shadcnblocks-admin.vercel.app/ecommerce/product-list-1) ·
[Sales order detail](https://shadcnblocks-admin.vercel.app/ecommerce/order-detail-2)

| Block | Contains | Best used for |
| --- | --- | --- |
| List toolbar | Search input, filter controls or slots, and room for supported list actions | Giving products, orders, customers, and shipments a consistent way to refine results |
| Record detail header | Breadcrumb or back link, record title, status badges, metadata, and actions | Starting product, order, customer, or shipment details |
| Step progress and navigation | Current step, progress indicator, and back and next controls | Guiding multi-step forms such as product or order entry |
| Record notes panel | Note input and timestamped note list | Capturing internal context on records |
| Command palette | Keyboard shortcut, search input, and grouped commands or destinations | Navigating and running commands across admin areas |
| Notification menu | Header trigger, unread count, and notification list | Providing access to alerts from the admin shell |
