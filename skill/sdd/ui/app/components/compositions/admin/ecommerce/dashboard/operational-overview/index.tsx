"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiSummary } from "@/components/blocks/admin/ecommerce/dashboard/kpi-summary"
import { FulfillmentBreakdown } from "@/components/blocks/admin/ecommerce/dashboard/fulfillment-breakdown"
import { RecentOrders } from "@/components/blocks/admin/ecommerce/dashboard/recent-orders"
export function Composition({
  summary,
  fulfillment,
  orders,
}: {
  summary: ComponentProps<typeof KpiSummary>
  fulfillment: ComponentProps<typeof FulfillmentBreakdown>
  orders: ComponentProps<typeof RecentOrders>
}) {
  return (
    <AdminComposition id="ecommerce/dashboard/operational-overview">
      <KpiSummary {...summary} />
      <Grid columns="two">
        <FulfillmentBreakdown {...fulfillment} />
        <RecentOrders {...orders} />
      </Grid>
    </AdminComposition>
  )
}
