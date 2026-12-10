"use client"
import { Composition } from "./index"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(
    ["Ridgeline", "Valley", "Basin"],
    "Terrain brush",
    "Smooth",
    ["Raise", "Flatten", "Smooth"]
  )

  return (
    <Composition
      tools={{
        title: "Tool rail",
        groups: [
          { name: "Terrain layers", tools: ["Raise", "Flatten", "Smooth"] },
        ],
        onTool: (t) => work.inspector.onEdit("Terrain brush", t),
      }}
      navigation={{
        title: "Navigator",
        group: "Terrain layers",
        ...work.navigator,
      }}
      viewport={{
        title: "Viewport",
        children: (
          <StudioStage
            kind="terrain"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      properties={{ title: "Terrain brush", ...work.inspector }}
    />
  )
}
