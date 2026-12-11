"use client"

import { Badge } from "@/components/ui/badge"
import { Progress } from "@/components/ui/progress"
import { Panel } from "@/components/blocks/admin/surfaces"

export function Breakdown({
  title,
  items,
  status = false,
}: {
  title: string
  items: { label: string; count: number }[]
  status?: boolean
}) {
  const total = items.reduce((s, v) => s + v.count, 0)
  return (
    <Panel id="shared/breakdown-card" title={title}>
      {items.map(({ label, count }) => (
        <div key={label} className="grid gap-2">
          <div className="flex justify-between text-sm">
            {status ? <Badge variant="outline">{label}</Badge> : label}
            <span>
              {count} · {total ? Math.round((count / total) * 100) : 0}%
            </span>
          </div>
          <Progress
            aria-label={label}
            value={total ? (count / total) * 100 : 0}
          />
        </div>
      ))}
    </Panel>
  )
}
