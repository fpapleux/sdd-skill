"use client"

import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export function ObjectNavigator({
  title,
  group,
  items,
  selected,
  onSelect,
}: {
  title: string
  group: string
  items: string[]
  selected: string
  onSelect: (v: string) => void
}) {
  return (
    <Panel id="shared/page-layer-or-object-navigator" title={title}>
      <details open>
        <summary className="cursor-pointer text-sm font-medium">
          {group}
        </summary>
        <div className="mt-2 grid gap-1 border-l-(length:--border-width) pl-2">
          {items.map((s) => (
            <Button
              key={s}
              size="sm"
              className="h-auto justify-start text-left whitespace-normal"
              variant={selected === s ? "secondary" : "ghost"}
              aria-pressed={selected === s}
              onClick={() => onSelect(s)}
            >
              {s}
            </Button>
          ))}
        </div>
      </details>
    </Panel>
  )
}
