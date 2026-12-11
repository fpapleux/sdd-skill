"use client"
import { Composition } from "./index"
import { useState } from "react"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { Mixer } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(["Voice", "Music", "Ambience"], "Source", "Draft")
  const [position, seek] = useState(0)

  return (
    <Composition
      sources={{ title: "Sources", group: "Audio channels", ...work.navigator }}
      mixer={{
        title: "Mastering",
        children: <Mixer channels={["Voice", "Music", "Ambience"]} />,
      }}
      timeline={{
        title: "Audio transport",
        duration: 12,
        position,
        onSeek: seek,
        selected: work.selected,
        onSelect: work.select,
        tracks: [
          {
            name: "Sequence",
            clips: [
              { id: "Voice", name: "Voice", start: 0, end: 4 },
              { id: "Music", name: "Music", start: 4, end: 8 },
              { id: "Ambience", name: "Ambience", start: 8, end: 12 },
            ],
          },
          {
            name: "Markers",
            clips: [{ id: "Ambience", name: "Review cue", start: 8, end: 12 }],
          },
        ],
      }}
    />
  )
}
