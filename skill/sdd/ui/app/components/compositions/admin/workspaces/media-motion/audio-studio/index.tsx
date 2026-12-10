"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { ObjectNavigator } from "@/components/blocks/admin/shared/page-layer-or-object-navigator"
import { Panel } from "@/components/blocks/admin/surfaces"
import { TrackTimeline } from "@/components/blocks/admin/shared/track-timeline"
export function Composition({
  sources,
  mixer,
  timeline,
}: {
  sources: ComponentProps<typeof ObjectNavigator>
  mixer: ComponentProps<typeof Panel>
  timeline: ComponentProps<typeof TrackTimeline>
}) {
  return (
    <AdminComposition id="workspaces/media-motion/audio-studio">
      <Stack>
        <Grid columns="two">
          <ObjectNavigator {...sources} />
          <Panel {...mixer} />
        </Grid>
        <TrackTimeline {...timeline} />
      </Stack>
    </AdminComposition>
  )
}
