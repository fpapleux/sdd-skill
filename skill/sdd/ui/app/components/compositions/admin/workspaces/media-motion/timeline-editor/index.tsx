"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { SelectionInspector } from "@/components/blocks/admin/shared/selection-inspector"
import { TrackTimeline } from "@/components/blocks/admin/shared/track-timeline"
export function Composition({
  media,
  preview,
  properties,
  timeline,
}: {
  media: ComponentProps<typeof ObjectNavigator>
  preview: ComponentProps<typeof CanvasViewport>
  properties: ComponentProps<typeof SelectionInspector>
  timeline: ComponentProps<typeof TrackTimeline>
}) {
  return (
    <AdminComposition id="workspaces/media-motion/timeline-editor">
      <Stack>
        <Grid columns="aside-main">
          <ObjectNavigator {...media} />
          <Grid columns="main-aside">
            <CanvasViewport {...preview} />
            <SelectionInspector {...properties} />
          </Grid>
        </Grid>
        <TrackTimeline {...timeline} />
      </Stack>
    </AdminComposition>
  )
}
