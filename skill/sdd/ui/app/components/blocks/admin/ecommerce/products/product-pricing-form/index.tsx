import { AmountField } from "@/components/blocks/admin/shared/amount-field"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
export interface Pricing {
  currency: string
  price: string
  discount: string
}
export function ProductPricingForm({
  value,
  onChange,
  currencies,
}: {
  value: Pricing
  onChange: (v: Pricing) => void
  currencies: string[]
}) {
  return (
    <Card data-block="ecommerce/products/product-pricing-form">
      <CardHeader>
        <CardTitle>Pricing</CardTitle>
      </CardHeader>
      <CardContent className="grid gap-3">
        <label>
          Currency
          <select
            className="ml-2 rounded-md border-(length:--border-width) p-1"
            value={value.currency}
            onChange={(e) => onChange({ ...value, currency: e.target.value })}
          >
            {currencies.map((c) => (
              <option key={c}>{c}</option>
            ))}
          </select>
        </label>
        <AmountField
          label="Base price"
          currency={value.currency}
          value={value.price}
          onChange={(price) => onChange({ ...value, price })}
        />
        <AmountField
          label="Discounted price"
          currency={value.currency}
          value={value.discount}
          onChange={(discount) => onChange({ ...value, discount })}
        />
      </CardContent>
    </Card>
  )
}
