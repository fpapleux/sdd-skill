import { Input } from "@/components/ui/input"
export function AmountField({
  label,
  value,
  currency,
  onChange,
}: {
  label: string
  value: string
  currency: string
  onChange: (value: string) => void
}) {
  return (
    <label
      data-block="shared/amount-field"
      className="grid gap-2 text-sm font-medium"
    >
      {label} ({currency})
      <Input
        type="number"
        min="0"
        step="0.01"
        value={value}
        onChange={(event) => onChange(event.target.value)}
      />
    </label>
  )
}
