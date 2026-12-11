---
id: 0045-bundled-ui-blocks
title: Bundled UI blocks and their index
type: feature
size: standard
assurance: production
status: archived
capabilities: ui=UIK
created: 2026-12-09
spec_hash: 2574c178b943
---

# 0045-bundled-ui-blocks — Bundled UI blocks and their index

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
Bundle an admin UI standard with SDD. For each kind of admin screen, the
standard tells the agent which page compositions are allowed, which blocks
they use, and how to present the project's fields and actions. Projects
can change their data and labels while keeping the approved look, feel,
and ergonomics. Start with Ecommerce and cover all nine reference sections.
An operator who has installed the released standard on another computer
can ask their agent to bring an existing SDD UI into conformance.

## Scope
- In:
  - A dedicated structure for bundled blocks under `blocks/admin/`, with
    `blocks/admin/settings/` and `blocks/admin/shared/` for compositions
    used across sections.
  - All nine sections of the admin demo as references.
  - An Ecommerce-first inventory covering Dashboard, Products, Orders,
    Customers, and Shipments. Capture the page variants and their constituent
    blocks, including the layout and interaction details that distinguish them.
  - Implement every composition in the reviewed screen catalog and the
    blocks it references across all nine sections. Sequence implementation
    in batches, starting with Ecommerce.
  - A maintained index keyed by screen purpose, with the allowed compositions
    for each purpose, when to choose each, their blocks, and gallery previews.
    During a session the agent presents the applicable choices to the
    operator and records the selected composition and project-specific slots
    in the screen spec.
  - Each composition records region order, card hierarchy, field presentation,
    action placement, and interaction behavior. Pages provide their own data
    fields, labels, and actions through the allowed slots.
  - Shared presentation rules for field roles and types. An editable on/off
    setting uses a switch followed by its associated label, as in the
    reference's In stock control. Capture other field rules from the
    reference and make any exceptions explicit.
  - Cards provide the hierarchy for admin content. Each composition names
    its outer content cards and any nested cards. Shared navigation and
    page controls keep their designated positions.
  - Agents build each screen from one of the catalogued compositions for
    its purpose. If none fits, the agent raises a catalog gap for design
    approval. Verify the selected layout and its field patterns on the
    rendered screen.
  - A migration workflow for existing SDD UIs. Install and apply the released
    standard, map each screen to an allowed composition, migrate and verify
    the screens, and review the result through SDD design approval. Keep the
    project's behavior and data intact during the UI migration.
- Out:
  - Proposed: registry hosting and installing blocks from an external
    catalog. The selected delivery path is the bundled SDD UI standard.

### Catalog baseline and UI design acceptance

The following snapshots define the catalog entries in scope. Release
verification maps each catalogued composition and required block to its
shipped implementation and gallery example. Implementations can share
components. Check this mapping against these snapshots as well as against
the shipped index.

| Reference | SHA-256 |
| --- | --- |
| [admin-screen-catalog.md](admin-screen-catalog.md) | `66c475c93415d10678d61c683b5498bcdb42ceec50150588c65a1758ea9a84b7` |
| [admin-block-index.md](admin-block-index.md) | `2b7c6a28f4068d5f08ea74f1bb13ed4fc25010621ac97412958e8da797eefd61` |
| [ecommerce-block-inventory.md](ecommerce-block-inventory.md) | `269d76c859dfa6ecad10ceeca2f38a0eff7e30e9e8974136afec62e9d829584a` |

The [screen composition catalog](admin-screen-catalog.md) and its linked
[block index](admin-block-index.md) and
[Ecommerce inventory](ecommerce-block-inventory.md) define the design scope.
Under constitution rule 1, verify the catalog content, UI components, and
agent workflow by design review, a dogfood run, and the sample app checks.

- Each catalogued screen option has a runnable gallery example. Each entry
  gives its purpose, defining layout and placement, blocks, variations, and
  supported interaction states. Release verification checks that index
  references resolve to the shipped files and gallery.
- Implement using the SDD theme, components, and original layouts derived
  from the documented compositions. Keep the approved region order, card
  hierarchy, field presentation, and interaction patterns visible in the
  gallery.
- Dogfood agent selection for a new screen. The agent offers only the
  documented options for the screen purpose, records the operator's choice
  and project fields/actions, and surfaces a catalog gap when none fits.
- Dogfood migration in an older SDD app. Update the kit, map pages to the
  catalog, migrate a screen without losing its working behaviors, and
  present the resulting UI for design review.
- Review a thumbnail product table with two sets of example fields. Both
  keep thumbnail and link together in the first cell, use equivalent
  placement for filters and row actions, and demonstrate data states.
- Review the editable boolean with a switch before its accessible label,
  and the product detail stock summary nested within its stock card.
- Run the repository's manifest check and test suite, then lint, format
  check, type check, and build the sample UI app. Verify representative
  keyboard and responsive behavior in the gallery before release.

## Admin reference sections

| Section | Reference scope |
| --- | --- |
| Ecommerce | Dashboard, Products, Orders, Customers, Shipments |
| Project Management | Dashboard, Projects, Teams, Members, Issues, Inbox |
| Payment Processor | Dashboard, Transactions, Customers, Subscriptions, Invoices, Developers |
| AI Chat App | Composers, Conversations, API Platform, Workflows, Automations, Documents, Research, Applications, Skills, Agents |
| Workspaces | Documents & Notes, Sheets & Datatables, Design & Illustration, Media & Motion, 3D & Materials |
| Todo | Tasks, Projects, Manage, including Activity, Settings, Trash, and Notifications |
| Original | Dashboard, Users, Tasks, Settings |
| Developers | Overview, API Keys, Webhooks, Events/Logs |
| Pages | Auth and Errors |

Use the [admin demo](https://shadcnblocks-admin.vercel.app/ecommerce/dashboard-1)
for reference. The [route ledger](admin-reference-routes.md) records all 280
sidebar routes. The [screen composition catalog](admin-screen-catalog.md)
records the proposed choices to present during an operator session, and the
[block index](admin-block-index.md) describes the parts used by those choices.
The [Ecommerce inventory](ecommerce-block-inventory.md) adds domain-specific
blocks and detailed Product compositions.

The shared Settings scope includes General, Profile, Billing, Plans,
Connected Apps, and Notifications. Shared blocks have one index entry
that names every area where the block fits.
[Settings reference](https://shadcnblocks-admin.vercel.app/original/settings)

## Existing SDD UI adoption

The target operator instruction is “Bring this project's admin screens into
conformance with the bundled SDD admin UI standard.” For a project already
using the SDD UI standard, the released kit is applied through the existing
`SDD ui update` workflow. The agent then inventories the existing pages,
records the selected composition for each page, and updates the page code
to use it. It reports any page without a matching composition as a catalog
gap for review. The agent verifies the migrated pages against their chosen
layouts and field rules, then presents the result for design approval.

Verification covers both visual composition and working behavior. For
example, a migrated thumbnail table keeps its existing field values and
working search, filters, sorting, links, and actions while using the
standard's row layout. Existing projects that need initial SDD UI setup are
covered by the [existing-project upgrade proposal](../0018-ui-existing-projects/proposal.md).

## Topics
<!-- Spec Author: the proposal interview (method/interview.md). One row per
topic: the 9 core topics below, plus a conditional topic when an answer
points to it. Answer in the operator's words, or `N/A: <reason>` (at least
3 words). Source: who gave the answer, e.g. "product owner". -->
| Topic | Answer | Source |
| --- | --- | --- |
| why | The value is in the template's design details across all the pages. A product list built by another SDD agent looked different and missed the card hierarchy. | product owner |
| outcome | For each screen purpose, the agent has an allowed set of options. Fields may change while the look, feel, and ergonomics stay consistent. The operator can install the standard on another computer and ask the agent to bring an existing UI into conformance. | product owner |
| users | Agents building or migrating admin pages with SDD, and operators reviewing those pages. | product owner |
| today | SDD ships primitives, layout, patterns, and page templates. The list gallery assembles its search control in the template's toolbar slot. | UI catalog and list gallery |
| scope | Cover all nine sections under blocks/admin/, with dedicated settings and shared folders, a catalog of allowed page compositions, shared field rules, card hierarchy, and an existing-app migration. | product owner |
| priority | Build all catalogued sections and options. Start with Ecommerce. | product owner |
| must-never | An agent invents a different composition when building a catalogued screen. Proposed for review: index entries and shipped blocks must match. | product owner and Codex proposal for review |
| unknowns | N/A: the operator confirmed full catalog scope, with Ecommerce first | product owner |
| stakeholders | N/A: no additional stakeholders identified | current request |
| constraints | Build assemblies from shadcn components and bundle them with SDD. | product owner |
| impact | Agents select an allowed screen composition for new work. Existing SDD UIs can move to the same standard through a page-by-page migration. | product owner and current draft |

## Terms

| Term | Meaning | Source |
| --- | --- | --- |
| Block | A reusable assembly of shadcn components that an agent can use when building a page. | product owner |

## Open questions

- Which compositions should be implemented? → “build it all” includes the
  reviewed catalog across all nine sections, sequenced from Ecommerce
  (operator, 2026-12-10).

## Amendments
<!-- Spec changes after the spec gate (mini: the plan gate), one line each, then `sdd.py approve amend`:
- A1 2026-10-08: <reason> → <what changed> -->

## Approvals
| Gate | Date | Evidence |
| --- | --- | --- |
| spec | 2026-12-10 | Operator in Codex chat, 2026-12-10: “Yes, I approve the spec for change 0045. Go ahead with the plan for all nine sections, starting with Ecommerce.” |
| plan | 2026-12-10 | Operator in Codex chat, 2026-12-10: “Yes, I approve the implementation plan for change 0045. Go ahead in ultra mode for all nine sections, starting with Ecommerce.” |
| results | 2026-12-10 | Operator in Codex chat, 2026-12-10: “OK, I approve the results for change 0045 at 1.8.1. Go ahead and archive the change. Then commit and push and open a PR.” |
