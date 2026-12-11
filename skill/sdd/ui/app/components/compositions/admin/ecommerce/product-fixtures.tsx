"use client"

import Image from "next/image"
import {
  useState,
  type ComponentProps,
  type ComponentType,
  type ReactNode,
} from "react"
import { Grid, Stack } from "@/components/layout"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
import { RecordIdentityCell } from "@/components/blocks/admin/shared/record-identity-cell"
import { LabelledSwitchField } from "@/components/blocks/admin/shared/labelled-switch-field"
import { InventoryCard } from "@/components/blocks/admin/ecommerce/products/inventory-card"
import { ProductFilterPanel } from "@/components/blocks/admin/ecommerce/products/product-filter-panel"
import {
  type TableProps,
  type ProductColumn,
} from "@/components/blocks/admin/ecommerce/products/product-list-table"
import { ProductBasicsForm } from "@/components/blocks/admin/ecommerce/products/product-basics-form"
import { ProductVariantEditor } from "@/components/blocks/admin/ecommerce/products/product-variant-editor"
import { ProductPricingForm } from "@/components/blocks/admin/ecommerce/products/product-pricing-form"
import { ProductWizardStep } from "@/components/blocks/admin/ecommerce/products/product-wizard-step"
import {
  filterProducts,
  initialFilters,
  matchProducts,
  money,
  type Product,
} from "@/components/blocks/admin/ecommerce/products/types"
import { FixtureState, usePreview } from "./preview"
import {
  seed,
  useDemoCatalog,
  useDemoProduct,
  initialDraft,
  saveDemoProduct,
  type ProductDraft,
} from "./product-demo"

type LayoutProps<K extends string> = {
  Layout: ComponentType<Record<K, ReactNode>>
}
function useCatalog(tableOrdersRows = false) {
  const catalog = useDemoCatalog()
  const [receipts, setReceipts] = useState<Record<string, number>>({})
  const rows = catalog.map((p) => ({
    ...p,
    quantity: p.quantity + (receipts[p.id] ?? 0),
  }))
  const [filters, setFilters] = useState(initialFilters)
  const { message } = usePreview()
  const filtered = tableOrdersRows
    ? filterProducts(rows, filters)
    : matchProducts(rows, filters)
  const panel = (expanded = false, sortOptions?: string[]) => (
    <ProductFilterPanel
      value={filters}
      onChange={setFilters}
      categories={[...new Set(rows.map((r) => r.category))]}
      channels={[...new Set(rows.map((r) => r.channel))]}
      expanded={expanded}
      sortOptions={sortOptions}
    />
  )
  function adjust(p: Product) {
    setReceipts((previous) => ({
      ...previous,
      [p.id]: (previous[p.id] ?? 0) + 1,
    }))
    message("Received 1 unit of " + p.name)
  }
  return { rows, filtered, panel, adjust, filters, setFilters }
}
function Group({ title, children }: { title: string; children: ReactNode }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>{title}</CardTitle>
      </CardHeader>
      <CardContent>{children}</CardContent>
    </Card>
  )
}
function ProductMedia({ p }: { p: Product }) {
  return (
    <Image
      src={p.image}
      alt={p.name}
      width={480}
      height={300}
      className="h-auto w-full rounded-md object-contain"
    />
  )
}
export function ThumbnailFixture({
  Layout,
}: {
  Layout: ComponentType<TableProps<Product>>
}) {
  const { filtered, panel, adjust, filters, setFilters } = useCatalog(true)
  const [schema, setSchema] = useState("Catalog")
  const [collection, setCollection] = useState("All")

  const columns: ProductColumn<Product>[] =
    schema === "Catalog"
      ? [
          { key: "sku", label: "SKU", value: (r) => r.sku },
          { key: "category", label: "Category", value: (r) => r.category },
          {
            key: "quantity",
            label: "Stock",
            value: (r) => r.quantity,
            cell: (r) => (
              <div>
                {r.quantity} · {r.quantity ? "Available" : "Sold out"}
                <progress
                  className="block h-1 w-20"
                  max={Math.max(r.quantity, 50)}
                  value={r.quantity}
                  aria-label={r.name + " stock"}
                />
              </div>
            ),
          },
        ]
      : [
          { key: "location", label: "Location", value: (r) => r.location },
          {
            key: "reorder",
            label: "Reorder status",
            value: (r) => (r.quantity < 15 ? "Reorder" : "Sufficient"),
          },
        ]
  const sortFields: ProductColumn<Product>[] = [
    { key: "name", label: "Name", value: (r) => r.name },
    { key: "price", label: "Price", value: (r) => r.price },
    { key: "quantity", label: "Stock", value: (r) => r.quantity },
  ]
  const fields = [
    ...sortFields,
    ...columns.filter(
      (column) => !sortFields.some((field) => field.key === column.key)
    ),
  ]
  const choices = fields.flatMap(({ key, label }) => [
    { key, ascending: true, label },
    { key, ascending: false, label: label + " (descending)" },
  ])
  const sort =
    choices.find((choice) => choice.label === filters.sort) ?? choices[0]
  function sortColumn(key: string) {
    const ascending = key !== sort.key || !sort.ascending
    const choice = choices.find(
      (c) => c.key === key && c.ascending === ascending
    )
    if (choice) setFilters({ ...filters, sort: choice.label })
  }
  const toolbar = (
    <Stack>
      {panel(
        false,
        choices.map((choice) => choice.label)
      )}
      <label>
        Column schema{" "}
        <select
          value={schema}
          onChange={(e) => {
            setSchema(e.target.value)
            if (!sortFields.some((field) => field.key === sort.key))
              setFilters({ ...filters, sort: "Name" })
          }}
        >
          <option>Catalog</option>
          <option>Warehouse</option>
        </select>
      </label>
    </Stack>
  )
  return (
    <FixtureState>
      <Layout
        rows={filtered.filter(
          (r) =>
            collection === "All" || (collection === "Published") === r.active
        )}
        collections={["All", "Published", "Draft"]}
        collection={collection}
        onCollection={setCollection}
        toolbar={toolbar}
        attributes={columns}
        sort={sort}
        sortFields={sortFields}
        onSort={sortColumn}
        actions={(r) => (
          <Button
            variant="ghost"
            aria-label={"Receive one " + r.name}
            onClick={() => adjust(r)}
          >
            Receive one
          </Button>
        )}
      />
    </FixtureState>
  )
}
export function InventoryFixture({ Layout }: LayoutProps<"filters" | "cards">) {
  const { filtered, panel, adjust } = useCatalog()
  return (
    <FixtureState>
      <Layout
        filters={panel()}
        cards={
          filtered.length
            ? filtered.map((p) => (
                <InventoryCard
                  key={p.id}
                  product={p}
                  actions={
                    <Button variant="outline" onClick={() => adjust(p)}>
                      Receive one
                    </Button>
                  }
                />
              ))
            : "No matching products"
        }
      />
    </FixtureState>
  )
}
export function PerformanceFixture({
  Layout,
}: LayoutProps<"kpis" | "filters" | "cards">) {
  const { rows, filtered, panel } = useCatalog()
  const [selected, select] = useState(rows[0].id)
  return (
    <FixtureState>
      <Layout
        kpis={
          <Grid columns="three">
            <Group title="Products">{rows.length}</Group>
            <Group title="Units sold">
              {rows.reduce((n, r) => n + r.sales, 0)}
            </Group>
            <Group title="Inventory units">
              {rows.reduce((n, r) => n + r.quantity, 0)}
            </Group>
          </Grid>
        }
        filters={panel()}
        cards={
          filtered.length
            ? filtered.map((p) => (
                <InventoryCard
                  key={p.id}
                  product={p}
                  actions={
                    <Button
                      variant="outline"
                      aria-pressed={p.id === selected}
                      onClick={() => select(p.id)}
                    >
                      View metrics
                    </Button>
                  }
                  metrics={
                    p.id === selected && (
                      <Group title="Product performance">
                        {p.sales} sold · {money(p.sales * p.price, p.currency)}{" "}
                        revenue
                      </Group>
                    )
                  }
                />
              ))
            : "No matching products"
        }
      />
    </FixtureState>
  )
}
export function CompactFixture({
  Layout,
}: LayoutProps<"filters" | "count" | "rows">) {
  const { filtered, panel } = useCatalog()
  return (
    <FixtureState>
      <Layout
        filters={panel(true)}
        count={<p>{filtered.length} products</p>}
        rows={
          <ul className="divide-y">
            {filtered.map((p) => (
              <li
                key={p.id}
                className="flex flex-wrap items-center justify-between gap-3 py-3"
              >
                <RecordIdentityCell {...p} />
                <span>
                  {p.sku} · {p.category}
                </span>
                <Badge variant="outline">{p.quantity} in stock</Badge>
              </li>
            ))}
          </ul>
        }
      />
    </FixtureState>
  )
}
export function InformationFixture({
  Layout,
}: LayoutProps<
  "media" | "information" | "stockSummary" | "locations" | "activity"
>) {
  const p = useDemoProduct()
  return (
    <FixtureState>
      <>
        <Layout
          media={<ProductMedia p={p} />}
          information={
            <Group title={p.name}>
              <Badge>{p.active ? "Published" : "Draft"}</Badge>
              <p>
                {p.sku} · {p.category} · {money(p.price, p.currency)}
              </p>
            </Group>
          }
          stockSummary={
            <p>
              <strong>{p.quantity}</strong> units on hand
            </p>
          }
          locations={
            <ul>
              <li>
                {p.location} · {p.quantity - Math.min(7, p.quantity)}
              </li>
              <li>Showroom · {Math.min(7, p.quantity)}</li>
            </ul>
          }
          activity={
            <Group title="Stock activity">
              Inventory counted at {p.location}.
            </Group>
          }
        />
      </>
    </FixtureState>
  )
}
const folioVariants = [
  { ...seed[0], name: "Moss", sku: "FF-104-M" },
  {
    ...seed[0],
    name: "Clay",
    sku: "FF-104-C",
    image: "/admin-products/folio-clay.png",
    quantity: 12,
  },
  {
    ...seed[0],
    name: "Ocean",
    sku: "FF-104-O",
    image: "/admin-products/folio-ocean.png",
    quantity: 8,
  },
]
export function VariantFixture({
  Layout,
}: LayoutProps<"media" | "stockMetrics" | "variantLineup" | "activity">) {
  const [i, choose] = useState(0)
  const product = folioVariants[i]
  return (
    <FixtureState>
      <Layout
        media={<ProductMedia p={product} />}
        stockMetrics={
          <Group title="Selected variant">
            {product.name} · {product.quantity} units ·{" "}
            {money(product.price, product.currency)}
          </Group>
        }
        variantLineup={
          <Group title="Folio finishes">
            <div className="grid gap-2">
              {folioVariants.map((p, j) => (
                <Button
                  key={p.id}
                  variant={i === j ? "default" : "outline"}
                  aria-pressed={i === j}
                  onClick={() => choose(j)}
                >
                  {p.name} · {p.sku}
                </Button>
              ))}
            </div>
          </Group>
        }
        activity={
          <Group title="Activity">Field folio variants reviewed.</Group>
        }
      />
    </FixtureState>
  )
}
function useEditor(initial: ProductDraft) {
  const { message } = usePreview()
  const [name, setName] = useState(initial.name)
  const [sku, setSku] = useState(initial.sku)
  const [media, setMedia] = useState(initial.media)
  const [stock, setStock] = useState(initial.stock)
  const [pricing, setPricing] = useState(initial.pricing)
  const [variants, setVariants] = useState(initial.variants)
  const identity = (
    <ProductBasicsForm
      fields={
        <>
          <label>
            Product name
            <Input
              required
              name="name"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </label>
          <label>
            SKU
            <Input
              required
              value={sku}
              onChange={(e) => setSku(e.target.value)}
            />
          </label>
        </>
      }
    />
  )
  return {
    name,
    identity,
    media: (
      <Group title="Product media">
        <ProductMedia p={seed.find((p) => p.id === media) ?? seed[0]} />
        <label>
          Choose media{" "}
          <select value={media} onChange={(e) => setMedia(e.target.value)}>
            {seed.map((p) => (
              <option key={p.id} value={p.id}>
                {p.name}
              </option>
            ))}
          </select>
        </label>
      </Group>
    ),
    variants: <ProductVariantEditor rows={variants} onChange={setVariants} />,
    pricing: (
      <ProductPricingForm
        value={pricing}
        onChange={setPricing}
        currencies={["USD", "EUR", "GBP"]}
      />
    ),
    settings: (
      <Group title="Inventory settings">
        <LabelledSwitchField
          label="In stock"
          checked={stock}
          onChange={setStock}
          help="Allow customers to order this product."
        />
      </Group>
    ),
    save: (id: string, draft: boolean) => {
      saveDemoProduct(id, { name, sku, media, stock, pricing, variants }, draft)
      message((draft ? "Draft saved: " : "Product saved: ") + name)
    },
    finish: () => message("Product saved: " + name),
  }
}
type EditorLayout = LayoutProps<
  "identity" | "media" | "variants" | "pricing" | "settings"
>
export function EditorFixture({ Layout }: EditorLayout) {
  const product = useDemoProduct()
  return (
    <EditorForm
      key={product.id + JSON.stringify(product.editor)}
      Layout={Layout}
      product={product}
    />
  )
}
function EditorForm({
  Layout,
  product,
}: EditorLayout & { product: ReturnType<typeof useDemoProduct> }) {
  const editor = useEditor(product.editor)
  return (
    <FixtureState>
      <form
        id="gallery-product-editor"
        data-product-editor
        onSubmit={(e) => {
          e.preventDefault()
          const submitter = (e.nativeEvent as SubmitEvent).submitter
          editor.save(
            product.id,
            submitter instanceof HTMLButtonElement &&
              submitter.value === "draft"
          )
        }}
      >
        <Layout {...editor} />
      </form>
    </FixtureState>
  )
}
export function WizardFixture({
  Layout,
}: {
  Layout: ComponentType<ComponentProps<typeof ProductWizardStep>>
}) {
  const editor = useEditor(initialDraft(seed[0]))
  const [step, setStep] = useState(0)
  return (
    <FixtureState>
      <Layout
        steps={["Identity", "Pricing", "Variants"]}
        step={step}
        onStep={setStep}
        onFinish={editor.finish}
      >
        {[editor.identity, editor.pricing, editor.variants][step]}
      </Layout>
    </FixtureState>
  )
}
