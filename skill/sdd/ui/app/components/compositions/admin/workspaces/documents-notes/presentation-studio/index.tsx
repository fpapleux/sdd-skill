"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
import { SlideStudio } from "@/components/blocks/admin/shared/slide-navigator-and-stage"
export function Composition({
  formatting,
  slides,
}: {
  formatting: ComponentProps<typeof WorkspaceRibbon>
  slides: ComponentProps<typeof SlideStudio>
}) {
  return (
    <AdminComposition id="workspaces/documents-notes/presentation-studio">
      <Stack>
        <WorkspaceRibbon {...formatting} />
        <SlideStudio {...slides} />
      </Stack>
    </AdminComposition>
  )
}
