"use client"

import { Panel } from "@/components/blocks/admin/surfaces"
import { Input } from "@/components/ui/input"
export function SelectionInspector({
  title,
  selection,
  fields,
  onEdit,
}: {
  title: string
  selection: string
  fields: { name: string; value: string; choices?: string[] }[]
  onEdit: (field: string, value: string) => void
}) {
  return (
    <Panel
      id="shared/selection-inspector"
      title={title}
      description={selection}
    >
      <fieldset className="grid gap-3">
        <legend className="mb-2 font-medium">Properties</legend>
        {fields.map((f) => (
          <label key={f.name} className="grid gap-1 text-sm">
            {f.name}
            {f.choices ? (
              <select
                aria-label={f.name}
                className="rounded border-(length:--border-width) bg-background p-2"
                value={f.value}
                onChange={(e) => onEdit(f.name, e.target.value)}
              >
                {f.choices.map((v) => (
                  <option key={v}>{v}</option>
                ))}
              </select>
            ) : (
              <Input
                value={f.value}
                onChange={(e) => onEdit(f.name, e.target.value)}
              />
            )}
          </label>
        ))}
      </fieldset>
    </Panel>
  )
}
