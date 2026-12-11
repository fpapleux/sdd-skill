"use client"
import { Composition } from "./index"
import { useState } from "react"
import { Input } from "@/components/ui/input"
import { Choice } from "@/components/blocks/admin/surfaces"
export default function Fixture() {
  const [severity, setSeverity] = useState("All")
  const [query, setQuery] = useState("")
  const [id, select] = useState("evt-202")
  const events = [
    {
      id: "evt-202",
      time: "09:14 UTC",
      severity: "Info",
      event: "export.done",
      message: "Export delivered to archive.",
    },
    {
      id: "evt-203",
      time: "09:23 UTC",
      severity: "Warning",
      event: "delivery.delay",
      message: "Delivery delayed by queue pressure.",
    },
  ]
  const visible = events.filter(
    (e) =>
      (severity === "All" || e.severity === severity) && e.id.includes(query)
  )
  const selected = visible.find((e) => e.id === id)
  return (
    <Composition
      filters={{
        count: visible.length,
        onReset: () => {
          setSeverity("All")
          setQuery("")
        },
        children: (
          <>
            <Choice
              label="Severity"
              value={severity}
              onChange={setSeverity}
              options={["All", "Info", "Warning"]}
            />
            <label>
              Event ID
              <Input value={query} onChange={(e) => setQuery(e.target.value)} />
            </label>
          </>
        ),
      }}
      events={{ events: visible, onSelect: select }}
      details={{
        title: selected?.id ?? "Event details",
        facts: selected
          ? [
              ["Message", selected.message],
              ["Timestamp", selected.time],
              ["Severity", selected.severity],
            ]
          : [["Selection", "Select a matching event"]],
      }}
    />
  )
}
