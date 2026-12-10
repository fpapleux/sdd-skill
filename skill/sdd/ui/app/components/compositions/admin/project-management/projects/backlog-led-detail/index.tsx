"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  FactPanel,
  RecordCollection,
} from "@/components/compositions/admin/record-regions"
import { MetricCard } from "@/components/blocks/admin/shared/metric-card"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  backlog,
  contributors,
  time,
  notes,
}: {
  backlog: ComponentProps<typeof RecordCollection>
  contributors: ComponentProps<typeof FactPanel>
  time: ComponentProps<typeof MetricCard>
  notes: ComponentProps<typeof Notes>
}) {
  return (
    <AdminComposition id="project-management/projects/backlog-led-detail">
      <Grid columns="main-aside">
        <RecordCollection {...backlog} />
        <Stack>
          <FactPanel {...contributors} />
          <MetricCard {...time} />
          <Notes {...notes} />
        </Stack>
      </Grid>
    </AdminComposition>
  )
}
