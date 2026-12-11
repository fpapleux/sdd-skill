# UI rules

Every screen in this app is built the same way, from the same parts. Read
this file and `CATALOG.md` before building or changing a screen. `npm run
lint` enforces the rules marked (lint).

## Where code lives

| Folder                                    | What it holds                                                                       | May set classes and styles |
| ----------------------------------------- | ----------------------------------------------------------------------------------- | -------------------------- |
| `components/ui/`                          | The shadcn components (style base-nova), as shipped                                 | yes                        |
| `components/layout/`                      | The layout layer: Page, Section, Stack, Grid, Heading, Text, AppShell, AppProviders | yes                        |
| `components/patterns/`                    | The single ways: Form, ConfirmDialog, notify, DataTable, DataState                  | yes                        |
| `components/templates/`                   | Page templates, built only from the layout layer and components                     | no                         |
| `design/`                                 | The design profile: `theme.css` and the project's own components                    | yes                        |
| everything else (`app/`, feature folders) | Page and feature code                                                               | no                         |

## The rules

1. **No `className` and no `style` in page and feature code.** (lint) Use
   component props and variants (`variant="outline"`, `size="sm"`) and the
   layout layer.
2. **No raw HTML elements in page and feature code.** (lint) No `div`,
   `span`, `p`, `h1`, `a`, `img`, `form`, `button`, `table`. Use the layout
   layer (Stack, Grid, Heading, Text, TextLink), components and patterns.
   Only `app/**/layout.tsx` writes `html` and `body`.
3. **Layout comes only from the layout layer in page and feature code.**
   Widths, gaps and type sizes are named steps (`width="narrow"`, `gap="lg"`,
   `level="title"`, `size="sm"`) whose values live in `design/theme.css`.
4. **Every page uses exactly one template.** (lint: each `app/**/page.tsx`
   imports from `@/components/templates`) A page fills a template's slots;
   it never builds its own frame. If no template fits, propose a new one
   through an SDD change.
5. **One way each:**
   - forms: `Form` and `FormField`, posting to a server action that returns
     `{ ok, message, errors }`;
   - confirmation: `ConfirmDialog`, for every action that deletes, sends or
     can't be undone;
   - feedback after an action: `notify` (a toast). A message that must stay
     on the page is an `Alert`;
   - tabular data: `DataTable`.
6. **Every data view has loading, empty and error states.** Tables through
   `DataTable`, everything else (card grids, charts, lists) through
   `DataState`. A route's `loading.tsx` renders `DataState status="loading"`.
7. **Only the standard's libraries.** (lint) Page and feature code imports
   UI from `@/components/ui`, `@/components/layout`, `@/components/patterns`,
   `@/components/templates` and the project's `@/design/...` components;
   icons from `lucide-react`; charts from `recharts` inside `ChartContainer`.
   No other UI or styling library, no `cn()`, no direct `sonner`, no CSS
   imports, no `next/font` outside `app/layout.tsx`.
8. **Use theme values throughout the app.** (lint) Use semantic colors
   (`bg-primary`, `text-muted-foreground`), named type and spacing scales,
   and theme roles for borders, corners, shadows and interactive states.
   Derive related values with `var(--key)` or a theme-backed calculation.
   Keep the active declarations in `design/theme.css`. The app stylesheet
   maps the theme to Tailwind's namespace. Use `gap-*` for flex and grid spacing.
   `npm run lint` checks authored classes, CSS, inline styles and SVG presentation
   attributes in every layer. The SDD CLI validates the theme file separately.
9. **Accessible by default.** Every Dialog, Sheet and Drawer has a title.
   Icon-only buttons have `aria-label`. Icons in buttons use
   `data-icon="inline-start"` or `"inline-end"` and no size classes.
   Overlay triggers use `render` (Base UI), for example
   `<DialogTrigger render={<Button />}>`. A link styled as a button is
   `<Button render={<Link href="..." />} nativeButton={false}>`.

### Data geometry and component behavior

The following properties are measured by their components or describe the
content being drawn. Their exceptions apply at the listed use sites.

| Site | Properties and reason |
| --- | --- |
| Calendar and timeline workspace, track timeline and dependency map blocks | Grid columns, positions and content widths follow dates, dependency nodes or viewport zoom. |
| Canvas viewport and sheet workspace blocks | Content dimensions and font size follow the user's canvas or document zoom. |
| Slide navigator and stage block | Content text alignment follows the selected slide's setting. |
| Admin workspace preview and photo inspector gallery fixture | The preview's SVG corner shapes and path dash describe the depicted objects. Photo exposure and saturation are the demo's adjustable effects. |
| Chart indicators, admin comparison/metric charts and dashboard gallery charts | Series color variables refer to the chart configuration, whose palette values come from the theme. |
| Accordion, combobox, context menu, hover card, popover, select, tooltip, menubar, dropdown, navigation menu and trace | The component API supplies measured popup or panel dimensions and transform origins. |
| Drawer and toast | Gesture progress, geometry of the moving layers, and transition endpoints come from component state. |
| Aspect ratio, toggle group and sidebar | Ratio describes the content shape. The toggle group selects a step of the theme spacing scale. The sidebar skeleton width varies to suggest content length. |
| Native select and forced-colors styles | System foreground and canvas colors preserve OS-drawn controls and high-contrast settings. |

A local `@font-face` or the root layout may load font resources. Select the
family and its fallbacks in the theme.

## Design changes

The theme (`design/theme.css`), the components in `components/ui`,
`components/layout`, `components/patterns` and `components/templates`, and
the project's own components in `design/` make up the approved design.

- **Agents never change them silently.** Not to fix a page, not to tweak a
  color, not to add a variant.
- A design change goes through an SDD change in `specs/changes/`: propose
  it, get it approved, make it, show the operator the gallery
  (`/gallery`), then `sdd approve design`. Until then, SDD reports the
  change as drift and every gate refuses.
- The project's own components and variants go in `design/components/`;
  they are part of the design and are approved with it. Add each one to the
  gallery.

## Admin compositions

Present the catalogued options for the screen purpose. Record the operator's
choice, fields, actions and state bindings in the page specification. The page
owns one template and fills it with the selected composition. Use its named
regions and verify their order and interactions against its gallery preview.
If none fits, report the gap and propose a design change. Admin blocks may
style their internals using semantic tokens under the same rules as patterns.
