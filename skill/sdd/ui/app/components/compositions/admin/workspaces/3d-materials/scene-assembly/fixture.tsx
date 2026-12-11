"use client"
import { Composition } from "./index"
import { useState } from "react"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(["Ground", "Light", "Marker"], "Material", "Clay", [
    "Clay",
    "Moss",
    "Slate",
  ])
  const [position, seek] = useState(0)

  return (
    <Composition
      assets={{ title: "Scene assets", group: "World", ...work.navigator }}
      viewport={{
        title: "Scene viewport",
        children: (
          <StudioStage
            kind="scene"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      materials={{ title: "Material settings", ...work.inspector }}
      animation={{
        title: "Scene animation",
        duration: 12,
        position,
        onSeek: seek,
        selected: work.selected,
        onSelect: work.select,
        tracks: [
          {
            name: "Sequence",
            clips: [
              { id: "Ground", name: "Ground", start: 0, end: 4 },
              { id: "Light", name: "Light", start: 4, end: 8 },
              { id: "Marker", name: "Marker", start: 8, end: 12 },
            ],
          },
          {
            name: "Markers",
            clips: [{ id: "Marker", name: "Review cue", start: 8, end: 12 }],
          },
        ],
      }}
    />
  )
}
