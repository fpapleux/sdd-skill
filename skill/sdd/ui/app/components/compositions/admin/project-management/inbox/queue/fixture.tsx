"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      queue={{
        title: "Inbox queue",
        identityLabel: "Notification",
        records: [
          {
            id: "1",
            name: "Pilot review",
            status: "Unread",
            facts: [
              ["From", "Ana Reed"],
              ["Time", "10:20"],
            ],
            description:
              "Please check the pilot handoff before the planning call.",
          },
          {
            id: "2",
            name: "New field notes",
            status: "Unread",
            facts: [
              ["From", "Nora Vale"],
              ["Time", "09:15"],
            ],
            description: "The visit notes are ready for synthesis.",
          },
          {
            id: "3",
            name: "Intake update",
            status: "Read",
            facts: [
              ["From", "Ivo Chen"],
              ["Time", "Yesterday"],
            ],
            description: "The revised intake map is ready for review.",
          },
        ],
        mode: "table",
        filterDate: false,
      }}
    />
  )
}
