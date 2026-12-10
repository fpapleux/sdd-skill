"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      schedule={{
        title: "Issue lanes",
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
      dependencies={{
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
    />
  )
}
