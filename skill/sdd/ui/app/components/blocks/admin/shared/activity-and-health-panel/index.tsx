"use client"

import { Badge } from "@/components/ui/badge"
import { Panel } from "@/components/blocks/admin/surfaces"
export function HealthPanel({
  title,
  status,
  events,
}: {
  title: string
  status: string
  events: { title: string; time: string; detail: string }[]
}) {
  return (
    <Panel
      id="shared/activity-and-health-panel"
      title={title}
      action={<Badge variant="outline">{status}</Badge>}
    >
      {events.map((e) => (
        <details key={e.title} className="rounded-md border-(length:--border-width) p-3">
          <summary className="cursor-pointer text-sm font-medium">
            {e.title}
            <span className="ml-2 text-xs text-muted-foreground">{e.time}</span>
          </summary>
          <p className="pt-2 text-sm">{e.detail}</p>
        </details>
      ))}
    </Panel>
  )
}
