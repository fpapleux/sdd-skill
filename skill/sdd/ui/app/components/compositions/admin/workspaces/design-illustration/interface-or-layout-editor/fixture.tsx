"use client"
import { Composition } from "./index"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(
    ["Navigation", "Hero", "Story card"],
    "Layout",
    "Auto width",
    ["Auto width", "Compact"]
  )

  return (
    <Composition
      navigation={{ title: "Navigator", group: "Artboard", ...work.navigator }}
      viewport={{
        title: "Viewport",
        children: (
          <StudioStage
            kind="interface"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      properties={{ title: "Layout", ...work.inspector }}
    />
  )
}
