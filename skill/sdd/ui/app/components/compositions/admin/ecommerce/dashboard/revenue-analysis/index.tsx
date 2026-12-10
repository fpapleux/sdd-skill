"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiSummary } from "@/components/blocks/admin/ecommerce/dashboard/kpi-summary"
import { RevenueComparison } from "@/components/blocks/admin/ecommerce/dashboard/comparison-chart"
import { ChannelPerformance } from "@/components/blocks/admin/ecommerce/dashboard/channel-performance"
import { MetricSparkline } from "@/components/blocks/admin/ecommerce/dashboard/metric-sparkline-card"
import { CategoryBreakdown } from "@/components/blocks/admin/ecommerce/dashboard/category-breakdown"
export function Composition({
  metrics,
  comparison,
  channels,
  trend,
  categories,
}: {
  metrics: ComponentProps<typeof KpiSummary>
  comparison: ComponentProps<typeof RevenueComparison>
  channels: ComponentProps<typeof ChannelPerformance>
  trend: ComponentProps<typeof MetricSparkline>
  categories: ComponentProps<typeof CategoryBreakdown>
}) {
  return (
    <AdminComposition id="ecommerce/dashboard/revenue-analysis">
      <KpiSummary {...metrics} />
      <Grid columns="two">
        <RevenueComparison {...comparison} />
        <ChannelPerformance {...channels} />
      </Grid>
      <Grid columns="two">
        <MetricSparkline {...trend} />
        <CategoryBreakdown {...categories} />
      </Grid>
    </AdminComposition>
  )
}
