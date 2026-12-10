"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      canvas={{
        title: "Delivery dependencies",
        nodes: [
          { id: "field", label: "Field review", requires: [], critical: true },
          {
            id: "map",
            label: "Intake map",
            requires: ["field"],
            critical: true,
          },
          {
            id: "copy",
            label: "Copy review",
            requires: ["field"],
            critical: false,
          },
          {
            id: "pilot",
            label: "Pilot launch",
            requires: ["map", "copy"],
            critical: true,
          },
        ],
      }}
      health={{
        title: "Sprint health",
        status: "On track",
        events: [
          {
            title: "Field review complete",
            time: "09:20",
            detail: "All three field visits have written summaries.",
          },
          {
            title: "Pilot requires intake map",
            time: "11:30",
            detail: "Ivo is scheduled to deliver the map on 11 December.",
          },
        ],
      }}
      path={{
        title: "Critical path",
        facts: [
          ["First", "Field review"],
          ["Then", "Intake map"],
          ["Release gate", "Pilot launch"],
        ],
      }}
      attention={{
        title: "Needs attention",
        status: "1 blocker",
        events: [
          {
            title: "Intake map awaits review",
            time: "Today",
            detail:
              "The pilot owner needs the reviewed intake map before launch.",
          },
        ],
      }}
    />
  )
}
