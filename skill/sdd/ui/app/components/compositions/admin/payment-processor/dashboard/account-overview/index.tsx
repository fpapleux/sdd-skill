"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { ComparisonChart } from "@/components/blocks/admin/shared/comparison-chart-card"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  balances,
  volume,
  methods,
}: {
  balances: ComponentProps<typeof KpiStrip>
  volume: ComponentProps<typeof ComparisonChart>
  methods: ComponentProps<typeof Breakdown>
}) {
  return (
    <AdminComposition id="payment-processor/dashboard/account-overview">
      <Stack>
        <KpiStrip {...balances} />
        <Grid columns="two">
          <ComparisonChart {...volume} />
          <Breakdown {...methods} />
        </Grid>
      </Stack>
    </AdminComposition>
  )
}
