"use client"

import type { ComponentProps } from "react"
import { Grid } from "@/components/layout"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { OrderSummary } from "@/components/blocks/admin/ecommerce/orders/order-detail-summary"
import { LineSummary } from "@/components/blocks/admin/ecommerce/orders/order-line-summary"
import { OrderContext } from "@/components/blocks/admin/ecommerce/orders/order-context-panel"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Notes } from "@/components/blocks/admin/shared/notes-and-comments"
export function Composition({
  summary,
  lines,
  context,
  terms,
  notes,
}: {
  summary: ComponentProps<typeof OrderSummary>
  lines: ComponentProps<typeof LineSummary>
  context: ComponentProps<typeof OrderContext>
  terms: ComponentProps<typeof Panel>
  notes: ComponentProps<typeof Notes>
}) {
  return (
    <AdminComposition id="ecommerce/orders/sales-order-detail">
      <OrderSummary {...summary} />
      <Grid columns="main-aside">
        <LineSummary {...lines} />
        <OrderContext {...context} />
      </Grid>
      <Grid columns="two">
        <Panel {...terms} />
        <Notes {...notes} />
      </Grid>
    </AdminComposition>
  )
}
