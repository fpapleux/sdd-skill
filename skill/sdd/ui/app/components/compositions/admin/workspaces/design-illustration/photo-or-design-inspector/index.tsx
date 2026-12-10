"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  preview,
  edits,
  presets,
}: {
  preview: ComponentProps<typeof CanvasViewport>
  edits: ComponentProps<typeof Panel>
  presets: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="workspaces/design-illustration/photo-or-design-inspector">
      <Grid columns="main-aside">
        <CanvasViewport {...preview} />
        <Stack>
          <Panel {...edits} />
          <Panel {...presets} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
