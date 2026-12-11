"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Grid, Stack } from "@/components/layout"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { ComparisonChart } from "@/components/blocks/admin/shared/comparison-chart-card"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
export function Composition({
  summary,
  trend,
  allocation,
}: {
  summary: ComponentProps<typeof KpiStrip>
  trend: ComponentProps<typeof ComparisonChart>
  allocation: ComponentProps<typeof Breakdown>
}) {
  return (
    <AdminComposition id="original/dashboards/executive-overview">
      <Stack>
        <KpiStrip {...summary} />
        <Grid columns="two">
          <ComparisonChart {...trend} />
          <Breakdown {...allocation} />
        </Grid>
      </Stack>
    </AdminComposition>
  )
}
