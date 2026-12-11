"use client"

import { Input } from "@/components/ui/input"
import { Panel, Facts } from "@/components/blocks/admin/surfaces"
import {
  type LineItem,
  money,
} from "@/components/blocks/admin/ecommerce/records"

export function LineSummary({
  lines,
  onChange,
}: {
  lines: LineItem[]
  onChange?: (sku: string, quantity: number) => void
}) {
  return (
    <Panel id="ecommerce/orders/order-line-summary" title="Order lines">
      {lines.map((l) => (
        <div key={l.sku} className="grid gap-2 border-b-(length:--border-width) pb-3">
          <strong>{l.name}</strong>
          <div className="flex items-center justify-between text-sm">
            {onChange ? (
              <label>
                Quantity
                <Input
                  className="w-20"
                  type="number"
                  min={0}
                  max={l.stock}
                  value={l.quantity}
                  aria-label={"Quantity of " + l.name}
                  onChange={(e) =>
                    onChange(
                      l.sku,
                      Math.min(l.stock, Math.max(0, Number(e.target.value)))
                    )
                  }
                />
              </label>
            ) : (
              <span>
                {l.quantity} × {money(l.price)}
              </span>
            )}
            <span>{money(l.price * l.quantity)}</span>
          </div>
        </div>
      ))}
      {!lines.length && <p>Add a product to start the order.</p>}
      <Facts
        items={[
          [
            "Total",
            money(lines.reduce((sum, l) => sum + l.price * l.quantity, 0)),
          ],
        ]}
      />
    </Panel>
  )
}
