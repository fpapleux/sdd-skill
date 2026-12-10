"use client"
import { Composition } from "./index"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(
    ["Triangle", "Sun", "Ground"],
    "Appearance",
    "Solid",
    ["Solid", "Outline", "Soft edge"]
  )

  return (
    <Composition
      tools={{
        title: "Tool rail",
        groups: [{ name: "Layers", tools: ["Solid", "Outline", "Soft edge"] }],
        onTool: (t) => work.inspector.onEdit("Appearance", t),
      }}
      navigation={{ title: "Navigator", group: "Layers", ...work.navigator }}
      viewport={{
        title: "Viewport",
        children: (
          <StudioStage
            kind="illustration"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      properties={{ title: "Appearance", ...work.inspector }}
    />
  )
}
