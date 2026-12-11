"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
import { ListToolbar } from "@/components/blocks/admin/shared/list-toolbar"
import {
  type ProductChoice,
  money,
} from "@/components/blocks/admin/ecommerce/records"

export function ProductPicker({
  products,
  onAdd,
}: {
  products: ProductChoice[]
  onAdd: (p: ProductChoice) => void
}) {
  const [query, setQuery] = useState("")
  const matches = products.filter((p) =>
    (p.name + " " + p.sku).toLowerCase().includes(query.toLowerCase())
  )
  return (
    <Panel id="ecommerce/orders/order-product-picker" title="Choose products">
      <ListToolbar
        label="Search name or SKU"
        query={query}
        onQuery={setQuery}
      />
      {matches.map((p) => (
        <div
          key={p.sku}
          className="flex items-center justify-between gap-3 border-b-(length:--border-width) py-2"
        >
          <div>
            <strong>{p.name}</strong>
            <p className="text-xs text-muted-foreground">
              {p.sku} · {p.stock} in stock · {money(p.price)}
            </p>
          </div>
          <Button
            size="sm"
            disabled={!p.stock}
            aria-label={"Add " + p.name}
            onClick={() => onAdd(p)}
          >
            Add
          </Button>
        </div>
      ))}
      {!matches.length && <p>No products match your search</p>}
    </Panel>
  )
}
