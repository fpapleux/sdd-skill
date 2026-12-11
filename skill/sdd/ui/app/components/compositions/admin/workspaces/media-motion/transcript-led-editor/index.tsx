"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { TrackTimeline } from "@/components/blocks/admin/shared/track-timeline"
export function Composition({
  transcript,
  playback,
}: {
  transcript: ComponentProps<typeof Panel>
  playback: ComponentProps<typeof TrackTimeline>
}) {
  return (
    <AdminComposition id="workspaces/media-motion/transcript-led-editor">
      <Grid columns="two">
        <Panel {...transcript} />
        <TrackTimeline {...playback} />
      </Grid>
    </AdminComposition>
  )
}
