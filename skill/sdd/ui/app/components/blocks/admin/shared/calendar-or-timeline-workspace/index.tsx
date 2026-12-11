"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Panel } from "@/components/blocks/admin/surfaces"
export type ScheduledItem = {
  id: string
  label: string
  start: string
  end: string
  context: string
}
const day = 86400000
function date(value: string) {
  return Date.parse(value + "T00:00:00Z")
}
function label(value: number) {
  return new Date(value).toLocaleDateString("en-GB", {
    month: "short",
    day: "numeric",
    timeZone: "UTC",
  })
}
export function ScheduleWorkspace({
  title,
  week,
  mode,
  items,
}: {
  title: string
  week: string
  mode: "calendar" | "timeline"
  items: ScheduledItem[]
}) {
  const [offset, setOffset] = useState(0),
    [selected, setSelected] = useState("")
  const start = date(week) + 7 * offset * day,
    days = Array.from({ length: 7 }, (_, i) => start + i * day)
  const visible = items.filter(
    (i) => date(i.end) >= start && date(i.start) <= days[6]
  )
  const chosen = visible.find((i) => i.id === selected)
  return (
    <Panel
      id="shared/calendar-or-timeline-workspace"
      title={title}
      description={label(start) + " – " + label(days[6])}
    >
      <div className="flex flex-wrap gap-2">
        <Button
          variant="outline"
          size="sm"
          onClick={() => setOffset(offset - 1)}
        >
          Previous week
        </Button>
        <Button variant="outline" size="sm" onClick={() => setOffset(0)}>
          Show initial week
        </Button>
        <Button
          variant="outline"
          size="sm"
          onClick={() => setOffset(offset + 1)}
        >
          Next week
        </Button>
      </div>
      {mode === "calendar" ? (
        <div className="grid grid-cols-2 gap-1 lg:grid-cols-7">
          {days.map((d) => (
            <div key={d} className="min-h-24 rounded-md border-(length:--border-width) p-2">
              <strong className="text-xs">{label(d)}</strong>
              {visible
                .filter((i) => date(i.start) <= d && date(i.end) >= d)
                .map((i) => (
                  <Button
                    key={i.id}
                    variant="secondary"
                    size="sm"
                    aria-pressed={selected === i.id}
                    className="mt-1 h-auto w-full justify-start text-left whitespace-normal"
                    onClick={() => setSelected(i.id)}
                  >
                    {i.label}
                  </Button>
                ))}
            </div>
          ))}
        </div>
      ) : (
        <div className="grid gap-2">
          <div className="grid grid-cols-7 gap-1 text-center text-xs text-muted-foreground">
            {days.map((d) => (
              <span key={d}>{label(d)}</span>
            ))}
          </div>
          {visible.map((i) => (
            <div
              key={i.id}
              className="grid grid-cols-7 rounded-md bg-muted/(--opacity-50) py-1"
            >
              <Button
                variant="secondary"
                size="sm"
                className="h-auto min-w-0 justify-start border-l-(length:--border-strong) border-primary text-left whitespace-normal"
                style={{
                  gridColumn:
                    Math.max(0, (date(i.start) - start) / day) +
                    1 +
                    " / " +
                    (Math.min(6, (date(i.end) - start) / day) + 2),
                }}
                aria-pressed={selected === i.id}
                onClick={() => setSelected(i.id)}
              >
                {i.label}
              </Button>
            </div>
          ))}
        </div>
      )}
      {!visible.length && <p>No scheduled items this week.</p>}
      {chosen && (
        <p role="status" className="text-sm">
          {chosen.label} · {chosen.context} · {label(date(chosen.start))} –{" "}
          {label(date(chosen.end))}
        </p>
      )}
    </Panel>
  )
}
