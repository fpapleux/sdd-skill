"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      tasks={{
        title: "Task register",
        identityLabel: "Task",
        detailActionLabel: "View details",
        records: [
          {
            id: "1",
            name: "Verify citations",
            status: "Open",
            facts: [
              ["Priority", "High"],
              ["Assignee", "Mara"],
            ],
            description: "Check sources in the editorial guide.",
          },
          {
            id: "2",
            name: "Send proof",
            status: "Complete",
            facts: [
              ["Priority", "Normal"],
              ["Assignee", "Eli"],
            ],
            description: "Proof delivered to the team.",
          },
        ],
      }}
    />
  )
}
