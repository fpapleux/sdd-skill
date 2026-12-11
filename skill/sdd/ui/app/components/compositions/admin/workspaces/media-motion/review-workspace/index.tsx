"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { CanvasViewport } from "@/components/blocks/admin/shared/canvas-viewport"
import { DocumentReview } from "@/components/blocks/admin/shared/document-review-panel"
import { TrackTimeline } from "@/components/blocks/admin/shared/track-timeline"
export function Composition({
  preview,
  review,
  timeline,
}: {
  preview: ComponentProps<typeof CanvasViewport>
  review: ComponentProps<typeof DocumentReview>
  timeline: ComponentProps<typeof TrackTimeline>
}) {
  return (
    <AdminComposition id="workspaces/media-motion/review-workspace">
      <Stack>
        <Grid columns="main-aside">
          <CanvasViewport {...preview} />
          <DocumentReview {...review} />
        </Grid>
        <TrackTimeline {...timeline} />
      </Stack>
    </AdminComposition>
  )
}
