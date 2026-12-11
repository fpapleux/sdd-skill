"use client"
import { Composition } from "./index"
import { usePreviewNotes } from "@/components/compositions/admin/preview-notes"

export default function Fixture() {
  return (
    <Composition
      activity={{
        events: [
          {
            id: "0",
            title: "Review requested",
            context: "Nora Vale asked Ana to review the field notes.",
            iso: "2026-12-10T09:15:00Z",
            time: "09:15 UTC",
          },
          {
            id: "1",
            title: "Priority updated",
            context: "Ana marked PM-41 as high priority.",
            iso: "2026-12-10T10:20:00Z",
            time: "10:20 UTC",
          },
        ],
      }}
      summary={{
        title: "PM-41 · Review field notes",
        facts: [
          ["Owner", "Nora Vale"],
          ["Status", "Review"],
          ["Priority", "High"],
          ["Due", "10 December"],
        ],
      }}
      comments={usePreviewNotes([])}
    />
  )
}
