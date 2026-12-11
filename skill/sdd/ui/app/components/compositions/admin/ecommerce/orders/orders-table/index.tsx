"use client"

import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { OrderControls } from "@/components/blocks/admin/ecommerce/orders/order-list-controls"
import { type Order } from "@/components/blocks/admin/ecommerce/records"
import { ResultsTable } from "@/components/blocks/admin/shared/results-table"
export function Composition({
  controls,
  results,
}: {
  controls: ComponentProps<typeof OrderControls>
  results: ComponentProps<typeof ResultsTable<Order>>
}) {
  return (
    <AdminComposition id="ecommerce/orders/orders-table">
      <OrderControls {...controls} />
      <ResultsTable {...results} />
    </AdminComposition>
  )
}
