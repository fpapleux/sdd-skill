"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
import { MetricCard } from "@/components/blocks/admin/shared/metric-card"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  status,
  hours,
  tracker,
  issues,
}: {
  status: ComponentProps<typeof Breakdown>
  hours: ComponentProps<typeof MetricCard>
  tracker: ComponentProps<typeof FormSection>
  issues: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="project-management/dashboard/personal-workload">
      <Stack>
        <Grid columns="three">
          <Breakdown {...status} />
          <MetricCard {...hours} />
          <FormSection {...tracker} />
        </Grid>
        <RecordCollection {...issues} />
      </Stack>
    </AdminComposition>
  )
}
