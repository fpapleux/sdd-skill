"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { ScheduleWorkspace } from "@/components/blocks/admin/shared/calendar-or-timeline-workspace"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { Grid } from "@/components/layout"
export function Composition({
  issueMap,
  project,
}: {
  issueMap: ComponentProps<typeof ScheduleWorkspace>
  project: ComponentProps<typeof FactPanel>
}) {
  return (
    <AdminComposition id="project-management/dashboard/program-overview">
      <Grid columns="main-aside">
        <ScheduleWorkspace {...issueMap} />
        <FactPanel {...project} />
      </Grid>
    </AdminComposition>
  )
}
