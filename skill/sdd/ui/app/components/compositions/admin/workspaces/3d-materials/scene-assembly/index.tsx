"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { SelectionInspector } from "@/components/blocks/admin/shared/selection-inspector"
import { TrackTimeline } from "@/components/blocks/admin/shared/track-timeline"
export function Composition({
  assets,
  viewport,
  materials,
  animation,
}: {
  assets: ComponentProps<typeof ObjectNavigator>
  viewport: ComponentProps<typeof CanvasViewport>
  materials: ComponentProps<typeof SelectionInspector>
  animation: ComponentProps<typeof TrackTimeline>
}) {
  return (
    <AdminComposition id="workspaces/3d-materials/scene-assembly">
      <Stack>
        <Grid columns="aside-main">
          <ObjectNavigator {...assets} />
          <Grid columns="main-aside">
            <CanvasViewport {...viewport} />
            <SelectionInspector {...materials} />
          </Grid>
        </Grid>
        <TrackTimeline {...animation} />
      </Stack>
    </AdminComposition>
  )
}
