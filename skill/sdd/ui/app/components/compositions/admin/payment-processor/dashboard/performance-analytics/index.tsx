"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  period,
  metrics,
  countries,
  funnel,
}: {
  period: ComponentProps<typeof FormSection>
  metrics: ComponentProps<typeof KpiStrip>
  countries: ComponentProps<typeof Breakdown>
  funnel: ComponentProps<typeof Breakdown>
}) {
  return (
    <AdminComposition id="payment-processor/dashboard/performance-analytics">
      <Stack>
        <FormSection {...period} />
        <KpiStrip {...metrics} />
        <Grid columns="two">
          <Breakdown {...countries} />
          <Breakdown {...funnel} />
        </Grid>
      </Stack>
    </AdminComposition>
  )
}
