import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"
import { initialFilters, type ProductFilters } from "../types"
export interface FilterProps {
  value: ProductFilters
  onChange: (value: ProductFilters) => void
  categories: string[]
  channels: string[]
  sortOptions?: string[]
  expanded?: boolean
}
export function ProductFilterPanel({
  value,
  onChange,
  categories,
  channels,
  expanded = false,
  sortOptions = ["Name", "Price", "Stock"],
}: FilterProps) {
  const options: [keyof ProductFilters, string, string[]][] = [
    ["availability", "Availability", ["All", "In stock", "Sold out"]],
    ["category", "Category", ["All", ...categories]],
  ]
  if (expanded) options.push(["channel", "Channel", ["All", ...channels]])
  options.push(["sort", "Sort by", sortOptions])
  return (
    <section
      aria-label="Product filters"
      data-block="ecommerce/products/product-filter-panel"
      className={
        expanded
          ? "grid content-start gap-4 rounded-lg border-(length:--border-width) p-4"
          : "flex flex-wrap items-end gap-3"
      }
    >
      <label className="grid gap-1 text-sm">
        Search products
        <Input
          type="search"
          value={value.query}
          onChange={(e) => onChange({ ...value, query: e.target.value })}
        />
      </label>
      {options.map(([key, label, values]) => (
        <label key={key} className="grid gap-1 text-sm">
          {label}
          <select
            className="rounded-md border-(length:--border-width) bg-background px-2 py-1.5"
            value={value[key]}
            onChange={(e) => onChange({ ...value, [key]: e.target.value })}
          >
            {values.map((v) => (
              <option key={v}>{v}</option>
            ))}
          </select>
        </label>
      ))}
      {expanded && (
        <label className="grid gap-1 text-sm">
          Maximum price
          <Input
            type="number"
            min="0"
            value={value.maxPrice}
            onChange={(e) => onChange({ ...value, maxPrice: e.target.value })}
          />
        </label>
      )}
      <Button
        type="button"
        variant="ghost"
        onClick={() => onChange(initialFilters)}
      >
        Reset filters
      </Button>
    </section>
  )
}
