"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      metrics={{
        metrics: [
          {
            label: "Active members",
            value: "246",
            comparison: "+12 this week",
          },
          { label: "Projects", value: "38", comparison: "4 launched" },
          {
            label: "Completed tasks",
            value: "66",
            comparison: "+18 this week",
          },
        ],
      }}
      trend={{
        title: "Completed work",
        unit: "tasks",
        periods: [
          {
            name: "This week",
            points: [
              { label: "Mon", current: 18, previous: 12 },
              { label: "Tue", current: 26, previous: 19 },
              { label: "Wed", current: 22, previous: 17 },
            ],
          },
          {
            name: "Last week",
            points: [
              { label: "Mon", current: 12, previous: 9 },
              { label: "Tue", current: 19, previous: 14 },
              { label: "Wed", current: 17, previous: 12 },
            ],
          },
        ],
      }}
      recent={{
        title: "Recent activity",
        identityLabel: "Activity",
        detailActionLabel: "View details",
        records: [
          {
            id: "1",
            name: "Publish guide",
            status: "Complete",
            facts: [
              ["Owner", "Mara"],
              ["Team", "Editorial"],
            ],
            description: "Published revision three.",
          },
          {
            id: "2",
            name: "Review estimate",
            status: "Open",
            facts: [
              ["Owner", "Eli"],
              ["Team", "Production"],
            ],
            description: "Awaiting finance review.",
          },
        ],
      }}
    />
  )
}
