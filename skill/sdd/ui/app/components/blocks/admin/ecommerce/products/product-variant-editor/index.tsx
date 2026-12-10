import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
import { Card, CardHeader, CardTitle, CardContent } from "@/components/ui/card"
export interface Variant {
  id: string
  option: string
  value: string
  price: string
  quantity: string
}
export function ProductVariantEditor({
  rows,
  onChange,
}: {
  rows: Variant[]
  onChange: (rows: Variant[]) => void
}) {
  const fields = ["option", "value", "price", "quantity"] as const
  return (
    <Card data-block="ecommerce/products/product-variant-editor">
      <CardHeader>
        <CardTitle>Variants</CardTitle>
      </CardHeader>
      <CardContent className="grid gap-3">
        {rows.map((r, i) => (
          <fieldset
            key={r.id}
            className="grid gap-2 rounded-md border-(length:--border-width) p-3 sm:grid-cols-2"
          >
            <legend>Variant {i + 1}</legend>
            {fields.map((key) => (
              <label key={key} className="capitalize">
                {key}
                <Input
                  type={
                    key === "price" || key === "quantity" ? "number" : "text"
                  }
                  min="0"
                  value={r[key]}
                  onChange={(e) =>
                    onChange(
                      rows.map((row) =>
                        row.id === r.id
                          ? { ...row, [key]: e.target.value }
                          : row
                      )
                    )
                  }
                />
              </label>
            ))}
            <Button
              type="button"
              variant="outline"
              onClick={() => onChange(rows.filter((row) => row.id !== r.id))}
            >
              Remove variant {i + 1}
            </Button>
          </fieldset>
        ))}
        <Button
          type="button"
          variant="outline"
          onClick={() =>
            onChange([
              ...rows,
              {
                id: crypto.randomUUID(),
                option: "",
                value: "",
                price: "",
                quantity: "",
              },
            ])
          }
        >
          Add variant
        </Button>
      </CardContent>
    </Card>
  )
}
