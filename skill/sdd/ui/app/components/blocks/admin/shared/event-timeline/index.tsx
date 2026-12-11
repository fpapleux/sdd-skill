"use client"

import { LocalTime } from "@/components/blocks/admin/surfaces"

export type TimelineEvent = {
  id: string
  title: string
  context: string
  iso: string
  time: string
}
export function EventTimeline({ events }: { events: TimelineEvent[] }) {
  return (
    <ol data-block="shared/event-timeline" className="grid gap-4 border-l-(length:--border-width) pl-4">
      {events.map((e) => (
        <li key={e.id} className="grid gap-1">
          <LocalTime iso={e.iso} label={e.time} />
          <strong className="text-sm">{e.title}</strong>
          <span className="text-sm text-muted-foreground">{e.context}</span>
        </li>
      ))}
    </ol>
  )
}
