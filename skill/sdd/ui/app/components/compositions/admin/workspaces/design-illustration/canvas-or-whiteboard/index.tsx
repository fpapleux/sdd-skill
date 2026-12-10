"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { WorkspaceRibbon } from "@/components/blocks/admin/shared/workspace-toolbar-or-ribbon"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
export function Composition({
  toolbar,
  canvas,
}: {
  toolbar: ComponentProps<typeof WorkspaceRibbon>
  canvas: ComponentProps<typeof CanvasViewport>
}) {
  return (
    <AdminComposition id="workspaces/design-illustration/canvas-or-whiteboard">
      <Stack>
        <WorkspaceRibbon {...toolbar} />
        <CanvasViewport {...canvas} />
      </Stack>
    </AdminComposition>
  )
}
