"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { MetricCard } from "@/components/blocks/admin/shared/metric-card"
import { Milestones } from "@/components/blocks/admin/shared/progress-milestones"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  sprint,
  budget,
  milestones,
  currentWork,
}: {
  sprint: ComponentProps<typeof HealthPanel>
  budget: ComponentProps<typeof MetricCard>
  milestones: ComponentProps<typeof Milestones>
  currentWork: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="project-management/dashboard/delivery-overview">
      <Stack>
        <Grid columns="two">
          <HealthPanel {...sprint} />
          <MetricCard {...budget} />
        </Grid>
        <Milestones {...milestones} />
        <RecordCollection {...currentWork} />
      </Stack>
    </AdminComposition>
  )
}
