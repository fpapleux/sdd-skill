"use client"
import { Composition } from "./index"
import { useObjects } from "@/components/compositions/admin/workspace-preview"
import { StudioStage } from "@/components/compositions/admin/workspace-preview"
export default function Fixture() {
  const work = useObjects(["Body", "Cap", "Base"], "Transform", "0, 0, 0")

  return (
    <Composition
      navigation={{
        title: "Navigator",
        group: "Model objects",
        ...work.navigator,
      }}
      viewport={{
        title: "Viewport",
        children: (
          <StudioStage
            kind="model"
            objects={work.objects}
            selected={work.selected}
            onSelect={work.select}
          />
        ),
      }}
      properties={{ title: "Transform", ...work.inspector }}
    />
  )
}
