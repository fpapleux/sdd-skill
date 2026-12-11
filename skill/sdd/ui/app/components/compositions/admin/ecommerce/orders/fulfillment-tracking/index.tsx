"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FulfillmentProgress } from "@/components/blocks/admin/ecommerce/orders/order-fulfillment-progress"
import { OrderSummary } from "@/components/blocks/admin/ecommerce/orders/order-detail-summary"
import { OrderContext } from "@/components/blocks/admin/ecommerce/orders/order-context-panel"
export function Composition({
  progress,
  summary,
  context,
}: {
  progress: ComponentProps<typeof FulfillmentProgress>
  summary: ComponentProps<typeof OrderSummary>
  context: ComponentProps<typeof OrderContext>
}) {
  return (
    <AdminComposition id="ecommerce/orders/fulfillment-tracking">
      <FulfillmentProgress {...progress} />
      <Grid columns="main-aside">
        <OrderSummary {...summary} />
        <OrderContext {...context} />
      </Grid>
    </AdminComposition>
  )
}
