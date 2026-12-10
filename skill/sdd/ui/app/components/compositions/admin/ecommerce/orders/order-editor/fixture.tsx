"use client"
import { Composition } from "./index"
import { products } from "@/components/compositions/admin/ecommerce/commerce-data"
import { useState } from "react"
import { Input } from "@/components/ui/input"

import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import {
  type LineItem,
  money,
} from "@/components/blocks/admin/ecommerce/records"
import { ProductPicker } from "@/components/blocks/admin/ecommerce/orders/order-product-picker"

export default function Fixture() {
  const [step, setStep] = useState(0)
  const [contact, setContact] = useState("")
  const [lines, setLines] = useState<LineItem[]>([])
  const [result, setResult] = useState("")
  return (
    <Composition
      editor={{
        steps: ["Products", "Details"],
        step: step,
        onStep: setStep,
        finish: "Create order",
        canAdvance: lines.length > 0 && (step === 0 || Boolean(contact.trim())),
        onFinish: () =>
          setResult(
            "Order created for " +
              contact +
              " · " +
              money(lines.reduce((s, l) => s + l.quantity * l.price, 0))
          ),
        children: (
          <>
            {step === 0 ? (
              <ProductPicker
                products={products.map((p) => ({
                  ...p,
                  stock:
                    p.stock -
                    (lines.find((l) => l.sku === p.sku)?.quantity ?? 0),
                }))}
                onAdd={(p) =>
                  setLines((v) =>
                    v.some((l) => l.sku === p.sku)
                      ? v.map((l) =>
                          l.sku === p.sku
                            ? {
                                ...l,
                                quantity: Math.min(l.stock, l.quantity + 1),
                              }
                            : l
                        )
                      : [...v, { ...p, quantity: 1 }]
                  )
                }
              />
            ) : (
              <FormSection title="Delivery details">
                <label>
                  Customer or company
                  <Input
                    value={contact}
                    onChange={(e) => setContact(e.target.value)}
                  />
                </label>
              </FormSection>
            )}
            <span role="status">{result}</span>
          </>
        ),
      }}
      summary={{
        lines: lines,
        onChange: (sku, quantity) =>
          setLines((v) =>
            v
              .map((l) => (l.sku === sku ? { ...l, quantity } : l))
              .filter((l) => l.quantity > 0)
          ),
      }}
    />
  )
}
