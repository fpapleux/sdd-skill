"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { MetricSparkline } from "@/components/blocks/admin/ecommerce/dashboard/metric-sparkline-card"
import { FulfillmentBreakdown } from "@/components/blocks/admin/ecommerce/dashboard/fulfillment-breakdown"
import { RecentOrders } from "@/components/blocks/admin/ecommerce/dashboard/recent-orders"
import { ActivityFeed } from "@/components/blocks/admin/ecommerce/dashboard/activity-feed"
export function Composition({
  trend,
  pipeline,
  transactions,
  activity,
}: {
  trend: ComponentProps<typeof MetricSparkline>
  pipeline: ComponentProps<typeof FulfillmentBreakdown>
  transactions: ComponentProps<typeof RecentOrders>
  activity: ComponentProps<typeof ActivityFeed>
}) {
  return (
    <AdminComposition id="ecommerce/dashboard/performance-and-activity">
      <Grid columns="two">
        <MetricSparkline {...trend} />
        <FulfillmentBreakdown {...pipeline} />
      </Grid>
      <Grid columns="main-aside">
        <RecentOrders {...transactions} />
        <ActivityFeed {...activity} />
      </Grid>
    </AdminComposition>
  )
}
