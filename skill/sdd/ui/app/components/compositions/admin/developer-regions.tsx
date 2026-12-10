"use client"
import { ResultsTable } from "@/components/blocks/admin/shared/results-table"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
export type DevelopmentEvent = {
  id: string
  time: string
  severity: string
  event: string
  message: string
}
export function EventTable({
  events,
  onSelect,
}: {
  events: DevelopmentEvent[]
  onSelect: (id: string) => void
}) {
  return (
    <ResultsTable
      rows={events}
      rowKey={(e) => e.id}
      columns={[
        {
          key: "id",
          header: "Event ID",
          cell: (e) => (
            <Button variant="link" onClick={() => onSelect(e.id)}>
              {e.id}
            </Button>
          ),
        },
        { key: "time", header: "Time", cell: (e) => e.time },
        { key: "kind", header: "Event", cell: (e) => e.event },
        {
          key: "severity",
          header: "Severity",
          cell: (e) => <Badge variant="outline">{e.severity}</Badge>,
        },
      ]}
    />
  )
}
export type Endpoint = {
  id: string
  name: string
  url: string
  event: string
  enabled: boolean
}
export function EndpointTable({
  endpoints,
  onToggle,
}: {
  endpoints: Endpoint[]
  onToggle: (id: string) => void
}) {
  return (
    <ResultsTable
      rows={endpoints}
      rowKey={(e) => e.id}
      columns={[
        {
          key: "name",
          header: "Endpoint",
          cell: (e) => (
            <div>
              <strong>{e.name}</strong>
              <p>{e.url}</p>
            </div>
          ),
        },
        { key: "event", header: "Event", cell: (e) => e.event },
        {
          key: "status",
          header: "Status",
          cell: (e) => (e.enabled ? "Active" : "Paused"),
        },
        {
          key: "action",
          header: "Action",
          cell: (e) => (
            <Button variant="outline" onClick={() => onToggle(e.id)}>
              {e.enabled ? "Pause" : "Resume"} {e.name}
            </Button>
          ),
        },
      ]}
    />
  )
}
