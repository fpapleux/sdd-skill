"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      calendar={{
        title: "Issue calendar",
        mode: "calendar",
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
    />
  )
}
