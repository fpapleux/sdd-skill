"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { EventTimeline } from "@/components/blocks/admin/shared/event-timeline"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  activity,
  summary,
  comments,
}: {
  activity: ComponentProps<typeof EventTimeline>
  summary: ComponentProps<typeof FactPanel>
  comments: ComponentProps<typeof Notes>
}) {
  return (
    <AdminComposition id="project-management/issues/activity-led">
      <Grid columns="main-aside">
        <Stack>
          <EventTimeline {...activity} />
          <Notes {...comments} />
        </Stack>
        <FactPanel {...summary} />
      </Grid>
    </AdminComposition>
  )
}
