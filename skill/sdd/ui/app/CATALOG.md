# Catalog

Every part a screen may be built from. Pick from this list; if nothing
fits, propose a design change (see `UI-RULES.md`) instead of improvising.
Import paths: `@/components/templates`, `@/components/layout`,
`@/components/patterns`, `@/components/ui/<name>`. The gallery (`/gallery`)
shows each one in the project's theme.

## Templates

Every page renders exactly one. Pages fill the slots; they never add a frame.

| Template        | What it is                                                         | Use for                                     | Not for                                      |
| --------------- | ------------------------------------------------------------------ | ------------------------------------------- | -------------------------------------------- |
| `ListPage`      | Header with main action, optional toolbar, then the list           | A collection of records (customers, orders) | A single record; an overview with figures    |
| `DetailPage`    | Header with actions, main sections, optional side column (`aside`) | One record and its parts                    | Editing (use `FormPage`)                     |
| `FormPage`      | Narrow page holding one `Form`                                     | Create or edit one thing                    | Several unrelated forms (use `SettingsPage`) |
| `DashboardPage` | Wide page: a row of key figures (`stats`), then sections           | Overviews, metrics, charts                  | Long lists (use `ListPage`)                  |
| `SettingsPage`  | Groups: title and help on the left, controls in a card             | Preferences and account settings            | Data entry of records                        |
| `AuthPage`      | One card on a narrow page with an optional footer link             | Sign in, sign up, reset password            | Anything inside the signed-in app            |
| `LandingPage`   | Headline, calls to action, feature grid, more sections             | A public front page, a first-run screen     | Signed-in screens                            |

Slots shared by most templates: `title`, `description`, `breadcrumbs`
(`{ title, href? }[]`, last one without `href`), `actions` (buttons),
`children`.

## Layout layer

The only source of layout, spacing and type. Values are named steps in
`design/theme.css`.

| Piece          | What it is                                                                              | Use for                                                      | Not for / forbidden                   |
| -------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ------------------------------------- |
| `Page`         | The page frame: `width` `narrow`, `default`, `wide`                                     | Inside templates only                                        | Pages (lint): use a template          |
| `Section`      | A titled part of a page: `title`, `description`, `actions`                              | Grouping content under a heading                             | Cards (use `Card`)                    |
| `Stack`        | Column or wrapping row: `direction`, `gap` `sm` `md` `lg`, `align`, `justify`           | Any one-dimensional arrangement                              | Grids of equal cells (use `Grid`)     |
| `Grid`         | Responsive columns: `two`, `three`, `four`, `cards`, `main-aside`, `aside-main`; `gap`  | Card grids, two-column layouts                               | Tables (use `DataTable`)              |
| `Heading`      | Heading at a step: `display`, `title`, `heading`, `subheading`; `as` to fix the outline | Titles inside sections and cards                             | Page titles (templates set them)      |
| `Text`         | Body text: `size` `sm` `md` `lg`, `tone` `default` `muted` `destructive`, `weight`      | Paragraphs, help, metadata                                   | Headings; status labels (use `Badge`) |
| `TextLink`     | A link inside text                                                                      | Inline links                                                 | Buttons (use `Button` with `render`)  |
| `AppShell`     | Side navigation and top bar: `brand`, `nav` (`{ title, href, icon }[]`)                 | Once, in a route group's `layout.tsx`, for the signed-in app | Public pages; inside a page           |
| `AppProviders` | Theme, tooltips and the toast area                                                      | Once, in `app/layout.tsx`                                    | Anywhere else                         |

## Patterns: the single ways

| Pattern             | What it is                                                                                                            | Use for                                              | Not for / forbidden                                                      |
| ------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------ |
| `Form`, `FormField` | A form posting to a server action; each field shows its error from `{ errors }`, the result `message` becomes a toast | Every form                                           | Raw `form` elements, hand-made field layouts                             |
| `ConfirmDialog`     | A confirmation with cancel and confirm; `destructive` for deletes                                                     | Delete, send, publish, anything that can't be undone | Collecting input (use `Dialog` with a `Form`)                            |
| `notify`            | `notify.success`, `.error`, `.info`, `.warning`, `.promise`                                                           | Feedback after an action, from client code           | Errors that must stay visible (use `Alert`); importing `sonner` directly |
| `DataTable`         | Declared `columns`, `rows`, `rowKey`, `status`, `empty`, `error`                                                      | Every table of data                                  | Layout; raw `Table` in pages                                             |
| `DataState`         | `status` `loading`, `empty`, `error`, `ready`, with the empty and error content                                       | Every non-table data view: card grids, charts, lists | Tables (`DataTable` already does it)                                     |

## Components

All from shadcn (style base-nova, Base UI). Use their variants and sizes;
never pass `className` from page or feature code. Overlay triggers take
`render={<Button ... />}`.

### Actions

| Component      | Use for                                                                                                                    | Not for / forbidden                                                                                                  |
| -------------- | -------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `button`       | Starting an action; variants `default`, `secondary`, `outline`, `ghost`, `destructive`, `link`; sizes `xs` to `lg`, `icon` | Navigation styled by hand: use `render={<Link />}` and `nativeButton={false}`; more than one primary button per view |
| `button-group` | Related actions joined together                                                                                            | Option sets (use `toggle-group`)                                                                                     |
| `toggle`       | One on/off button (bold)                                                                                                   | Settings (use `switch`)                                                                                              |
| `toggle-group` | Two to seven options, one or several on                                                                                    | Long option lists (use `select`)                                                                                     |
| `badge`        | Short status or count                                                                                                      | Buttons; long text                                                                                                   |
| `kbd`          | Keyboard shortcuts                                                                                                         | Code (use `code-block`)                                                                                              |

### Forms and inputs

Inside a `Form`, every control goes in a `FormField`.

| Component       | Use for                                                                   | Not for / forbidden                                               |
| --------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| `field`         | Field, label, description, error, groups and legends; used by `FormField` | Pages building their own field layout                             |
| `label`         | Naming a control outside a `Form`                                         | Headings                                                          |
| `input`         | One line of text, email, number, password                                 | Long text (use `textarea`)                                        |
| `input-group`   | An input with an icon, text or button attached (search)                   | A plain input                                                     |
| `textarea`      | Several lines of text                                                     | One line                                                          |
| `checkbox`      | One option on or off in a form; several options in a `FieldSet`           | Settings that apply at once (use `switch`)                        |
| `radio-group`   | One choice of two to five, all visible                                    | Many choices (use `select`)                                       |
| `switch`        | A setting that applies at once                                            | Choices submitted later with a form, unless it is a settings form |
| `select`        | One choice from a list                                                    | Very long or searchable lists (use `combobox`)                    |
| `native-select` | One choice with the browser's own picker, best on mobile                  | Rich item content                                                 |
| `combobox`      | Picking from a long list by typing, one or several                        | Short lists                                                       |
| `slider`        | A value or range on a scale                                               | Exact numbers (use `input`)                                       |
| `input-otp`     | One-time codes                                                            | Other inputs                                                      |
| `calendar`      | Picking a date or range, inline or in a `popover`                         | Times                                                             |

### Data display

| Component      | Use for                                                                              | Not for / forbidden                          |
| -------------- | ------------------------------------------------------------------------------------ | -------------------------------------------- |
| `card`         | A framed group: header, title, description, action, content, footer                  | Page sections (use `Section`); nesting cards |
| `table`        | Inside `DataTable`                                                                   | Pages (use `DataTable`); layout              |
| `item`         | A row in a list: media, title, description, actions                                  | Tables of many columns                       |
| `avatar`       | A person or team; always with `AvatarFallback`                                       | Logos at large sizes                         |
| `alert`        | A message that stays on the page (`default`, `destructive`)                          | Feedback after an action (use `notify`)      |
| `tabs`         | Switching views of the same thing                                                    | Navigation between pages                     |
| `accordion`    | Sections the reader opens one at a time (FAQ)                                        | Primary content everyone needs               |
| `collapsible`  | Showing or hiding one block of detail                                                | Several sections (use `accordion`)           |
| `progress`     | How far a task has got                                                               | Unknown durations (use `spinner`)            |
| `spinner`      | Work in progress, inline or in a button with `data-icon`                             | Page loading (use `DataState`)               |
| `skeleton`     | Placeholders, through `DataState` and `DataTable`                                    | Pages directly                               |
| `empty`        | Empty states, through `DataState`                                                    | Pages directly                               |
| `separator`    | A line between groups                                                                | Spacing (use `gap`)                          |
| `aspect-ratio` | Media at a fixed shape                                                               | Text content                                 |
| `scroll-area`  | A region with its own scrollbar                                                      | The page itself                              |
| `resizable`    | Panels the user resizes (editor, file browser)                                       | Ordinary layouts                             |
| `carousel`     | Slides shown one at a time                                                           | Content everyone must see                    |
| `chart`        | Charts with Recharts inside `ChartContainer`; colors from `--chart-1` to `--chart-5` | Tables of exact numbers                      |

### Overlays and menus

| Component       | Use for                                                                | Not for / forbidden                 |
| --------------- | ---------------------------------------------------------------------- | ----------------------------------- |
| `dialog`        | A focused task over the page, usually holding a `Form`; always a title | Confirmations (use `ConfirmDialog`) |
| `alert-dialog`  | Inside `ConfirmDialog`                                                 | Pages directly                      |
| `sheet`         | A side panel: filters, secondary details                               | Primary tasks                       |
| `drawer`        | A panel that slides in, mostly on mobile                               | Desktop dialogs                     |
| `popover`       | Extra controls next to their trigger                                   | Plain labels (use `tooltip`)        |
| `hover-card`    | A preview of a linked thing on hover                                   | Anything touch users must reach     |
| `tooltip`       | A short label for an icon button                                       | Essential information               |
| `dropdown-menu` | Actions behind a button; items inside `DropdownMenuGroup`              | Navigation menus of a site          |
| `context-menu`  | Actions on right-click or long press, also offered elsewhere           | The only way to reach an action     |
| `menubar`       | Desktop-style application menus                                        | Websites                            |
| `command`       | Search and run commands; a palette with `CommandDialog`                | Form selects (use `combobox`)       |

### Navigation

| Component         | Use for                                     | Not for / forbidden                |
| ----------------- | ------------------------------------------- | ---------------------------------- |
| `breadcrumb`      | Through the templates' `breadcrumbs` slot   | Pages building their own           |
| `pagination`      | Moving through pages of a long list         | Short lists                        |
| `navigation-menu` | Top navigation of a public site             | The signed-in app (use `AppShell`) |
| `sidebar`         | Through `AppShell`                          | Pages directly                     |
| `direction`       | Right-to-left regions (`DirectionProvider`) | Left-to-right apps                 |

### Feedback

| Component | Use for                                                                    | Not for / forbidden                        |
| --------- | -------------------------------------------------------------------------- | ------------------------------------------ |
| `sonner`  | The toast area, rendered once by `AppProviders`; reach it through `notify` | Importing `sonner` in pages (lint)         |
| `toast`   | Base UI toasts, shipped for completeness                                   | Pages: the standard's feedback is `notify` |

### Conversation (chat and assistants)

| Component          | Use for                                                       | Not for / forbidden                    |
| ------------------ | ------------------------------------------------------------- | -------------------------------------- |
| `message-scroller` | The scrolling list of a conversation; follows new messages    | Ordinary scrolling (use `scroll-area`) |
| `message`          | One turn: avatar, content, footer; `align="end"` for the user | Comments outside a chat                |
| `bubble`           | The surface of a message                                      | Cards                                  |
| `attachment`       | A file attached to a message                                  | File lists outside a chat (use `item`) |
| `marker`           | System notes and dividers in a conversation                   | Page separators                        |
| `trace`            | What an assistant did: steps, tool calls, sources             | Logs outside a chat                    |
| `code-block`       | Code with a copy button                                       | Inline code                            |
| `questionnaire`    | A few questions asked one at a time                           | Ordinary forms (use `Form`)            |

## Forbidden everywhere in page and feature code

- `className`, `classNames`, `style`; raw HTML elements (lint).
- Other UI or styling libraries, `cn()`, CSS imports, direct `sonner` (lint).
- Hand-made versions of anything above: custom empty states, spinners,
  modals, toasts, tables, field layouts.
- Changing a component, a template or the theme to make one page work:
  that is a design change (see `UI-RULES.md`).

## Admin screens

Choose a screen purpose in the [admin composition catalog](ADMIN-CATALOG.md).
Each option has a preview in the [admin gallery](/gallery/admin), fixed regions,
and named slots. Its [block index](ADMIN-BLOCKS.md) identifies reusable parts.
