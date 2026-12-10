"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { ScheduleWorkspace } from "@/components/blocks/admin/shared/calendar-or-timeline-workspace"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  schedule,
  context,
  notes,
}: {
  schedule: ComponentProps<typeof ScheduleWorkspace>
  context: ComponentProps<typeof FactPanel>
  notes: ComponentProps<typeof Notes>
}) {
  return (
    <AdminComposition id="project-management/projects/schedule-led-detail">
      <Grid columns="main-aside">
        <ScheduleWorkspace {...schedule} />
        <Stack>
          <FactPanel {...context} />
          <Notes {...notes} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
