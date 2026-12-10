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
3. **Layout comes only from the layout layer.** Widths, gaps and type sizes
   are named steps (`width="narrow"`, `gap="lg"`, `level="title"`,
   `size="sm"`) whose values live in `design/theme.css`. There are no other
   sizes.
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
8. **Semantic colors only.** (lint, in `components/layout`, `patterns` and
   `design`) Use theme tokens (`bg-primary`, `text-muted-foreground`), never
   palette colors (`bg-blue-500`) or hex values; `gap-*`, never `space-x-*`
   or `space-y-*`.
9. **Accessible by default.** Every Dialog, Sheet and Drawer has a title.
   Icon-only buttons have `aria-label`. Icons in buttons use
   `data-icon="inline-start"` or `"inline-end"` and no size classes.
   Overlay triggers use `render` (Base UI), for example
   `<DialogTrigger render={<Button />}>`. A link styled as a button is
   `<Button render={<Link href="..." />} nativeButton={false}>`.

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
