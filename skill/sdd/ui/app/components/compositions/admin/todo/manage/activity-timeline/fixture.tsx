"use client"
import { Composition } from "./index"

export default function Fixture() {
  return (
    <Composition
      history={{
        events: [
          {
            id: "0",
            title: "Brief completed",
            context: "Mara closed Send brief.",
            iso: "2026-12-10T10:40:00Z",
            time: "10:40 UTC",
          },
          {
            id: "1",
            title: "Outline assigned",
            context: "Eli assigned Review outline to Mara.",
            iso: "2026-12-10T09:12:00Z",
            time: "09:12 UTC",
          },
        ],
      }}
    />
  )
}
