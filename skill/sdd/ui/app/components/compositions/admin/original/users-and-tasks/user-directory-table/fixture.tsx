"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      directory={{
        title: "Members",
        identityLabel: "Member",
        detailActionLabel: "View details",
        records: [
          {
            id: "1",
            name: "Mara Reed",
            status: "Active",
            facts: [
              ["Email", "mara@example.test"],
              ["Role", "Editor"],
            ],
            description: "Editorial team owner.",
          },
          {
            id: "2",
            name: "Eli Chen",
            status: "Invited",
            facts: [
              ["Email", "eli@example.test"],
              ["Role", "Reviewer"],
            ],
            description: "Invited to review production work.",
          },
        ],
      }}
    />
  )
}
