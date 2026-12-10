"use client"
import { Composition } from "./index"
import { usePreviewNotes } from "@/components/compositions/admin/preview-notes"

export default function Fixture() {
  return (
    <Composition
      description={{
        title: "Field notes brief",
        facts: [
          ["Goal", "Synthesize the three field visits"],
          ["Acceptance", "Identify two friction points and one follow-up"],
        ],
      }}
      subtasks={{
        title: "Research subtasks",
        items: [
          { label: "Read visit notes", done: true },
          { label: "Tag friction points", done: false },
          { label: "Draft synthesis", done: false },
        ],
      }}
      comments={usePreviewNotes([])}
      summary={{
        title: "PM-41 · Review field notes",
        facts: [
          ["Owner", "Nora Vale"],
          ["Status", "Review"],
          ["Priority", "High"],
          ["Due", "10 December"],
        ],
      }}
    />
  )
}
