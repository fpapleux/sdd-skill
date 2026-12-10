"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      issueMap={{
        title: "Program schedule",
        mode: "timeline",
        week: "2026-12-07",
        items: [
          {
            id: "41",
            label: "Field review",
            start: "2026-12-07",
            end: "2026-12-09",
            context: "Nora Vale",
          },
          {
            id: "42",
            label: "Intake mapping",
            start: "2026-12-09",
            end: "2026-12-11",
            context: "Ivo Chen",
          },
          {
            id: "43",
            label: "Pilot preparation",
            start: "2026-12-11",
            end: "2026-12-15",
            context: "Ana Reed",
          },
        ],
      }}
      project={{
        title: "Field atlas",
        facts: [
          ["Status", "On track"],
          ["Contributors", "Nora Vale · Ana Reed"],
          ["Target", "18 December"],
          ["Current milestone", "Pilot preparation"],
        ],
      }}
    />
  )
}
