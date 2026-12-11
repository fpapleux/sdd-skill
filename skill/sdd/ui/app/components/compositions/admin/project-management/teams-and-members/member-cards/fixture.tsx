"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      directory={{
        title: "Team members",
        identityLabel: "Member",
        records: [
          {
            id: "1",
            name: "Nora Vale",
            status: "Available",
            facts: [
              ["Team", "Field systems"],
              ["Role", "Research lead"],
              ["Assigned", "3 issues"],
            ],
            description: "Owns discovery and field research.",
          },
          {
            id: "2",
            name: "Ivo Chen",
            status: "At capacity",
            facts: [
              ["Team", "Studio tools"],
              ["Role", "Engineer"],
              ["Assigned", "6 issues"],
            ],
            description: "Maintains the studio intake tools.",
          },
          {
            id: "3",
            name: "Ana Reed",
            status: "Available",
            facts: [
              ["Team", "Field systems"],
              ["Role", "Producer"],
              ["Assigned", "4 issues"],
            ],
            description: "Coordinates pilot launches.",
          },
        ],
        mode: "cards",
        filterDate: false,
      }}
    />
  )
}
