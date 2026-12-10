"use client"

import { type ReactNode } from "react"
import { Button } from "@/components/ui/button"

export function RepeatingFields({
  items,
  addLabel,
  onAdd,
  onRemove,
}: {
  items: { id: string; label: string; field: ReactNode }[]
  addLabel: string
  onAdd: () => void
  onRemove: (id: string) => void
}) {
  return (
    <div data-block="shared/repeating-field-group" className="grid gap-3">
      {items.map((x) => (
        <div key={x.id} className="flex items-end gap-2">
          <div className="flex-1">{x.field}</div>
          <Button
            type="button"
            variant="outline"
            aria-label={"Remove " + x.label}
            onClick={() => onRemove(x.id)}
          >
            Remove
          </Button>
        </div>
      ))}
      <Button type="button" variant="secondary" onClick={onAdd}>
        {addLabel}
      </Button>
    </div>
  )
}
