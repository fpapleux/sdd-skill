"use client"

import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Panel } from "@/components/blocks/admin/surfaces"
export function RunStatus({
  title,
  steps,
  selected,
  onSelect,
  onDecide,
}: {
  title: string
  steps: {
    id: string
    name: string
    status: string
    result: string
    decision?: string
  }[]
  selected: string
  onSelect: (v: string) => void
  onDecide?: (id: string) => void
}) {
  const active = steps.find((s) => s.id === selected)
  return (
    <Panel id="shared/run-and-approval-status" title={title}>
      <ol className="grid gap-2">
        {steps.map((s, i) => (
          <li key={s.id}>
            <Button
              className="h-auto w-full justify-between whitespace-normal"
              variant={s.id === selected ? "secondary" : "ghost"}
              onClick={() => onSelect(s.id)}
              aria-pressed={s.id === selected}
            >
              <span>
                {i + 1}. {s.name}
              </span>
              <Badge variant="outline">{s.status}</Badge>
            </Button>
          </li>
        ))}
      </ol>
      {active && (
        <div aria-live="polite" className="grid gap-3 border-t-(length:--border-width) pt-3">
          <p className="text-sm">{active.result}</p>
          {active.decision && onDecide && (
            <Button onClick={() => onDecide(active.id)}>
              {active.decision}
            </Button>
          )}
        </div>
      )}
    </Panel>
  )
}
