"use client"
import { Composition } from "./index"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"

export default function Fixture() {
  return (
    <Composition
      client={{
        title: "Cedar Assembly",
        facts: [
          ["Account lead", "Noa Ross"],
          ["Terms", "Net 30"],
          ["Balance", "$1,680.00"],
        ],
      }}
      work={{
        title: "Engagements",
        identityLabel: "Project",
        records: [
          {
            id: "1",
            name: "Field study",
            status: "Active",
            facts: [
              ["Owner", "Ana Reed"],
              ["Fee", "$1,680.00"],
            ],
            description: "Fourteen research hours for the field study.",
          },
          {
            id: "2",
            name: "Intake review",
            status: "Complete",
            facts: [
              ["Owner", "Ivo Chen"],
              ["Fee", "$960.00"],
            ],
            description: "Eight hours of intake workflow review.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
      payments={{
        title: "Payment history",
        children: (
          <EventTimeline
            events={[
              {
                id: "0",
                title: "Research invoice issued",
                context: "INV-2042 · $1,680.00",
                iso: "2026-12-10T09:00:00Z",
                time: "09:00 UTC",
              },
              {
                id: "1",
                title: "Intake review settled",
                context: "Prior engagement · $960.00",
                iso: "2026-12-10T10:30:00Z",
                time: "10:30 UTC",
              },
            ]}
          />
        ),
      }}
    />
  )
}
