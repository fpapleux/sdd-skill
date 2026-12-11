"use client"
import { Composition } from "./index"
import { useState } from "react"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { useReviewPreview } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(
    ["Opening", "Interview", "Closing"],
    "Status",
    "Draft"
  )
  const [position, seek] = useState(0)
  const review = useReviewPreview()
  return (
    <Composition
      preview={{
        title: "Review preview",
        children: (
          <StudioStage
            kind="video"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      review={{ title: "Clip review", ...review(work.selected) }}
      timeline={{
        title: "Review timeline",
        duration: 12,
        position,
        onSeek: seek,
        selected: work.selected,
        onSelect: work.select,
        tracks: [
          {
            name: "Sequence",
            clips: [
              { id: "Opening", name: "Opening", start: 0, end: 4 },
              { id: "Interview", name: "Interview", start: 4, end: 8 },
              { id: "Closing", name: "Closing", start: 8, end: 12 },
            ],
          },
          {
            name: "Markers",
            clips: [{ id: "Closing", name: "Review cue", start: 8, end: 12 }],
          },
        ],
      }}
    />
  )
}
