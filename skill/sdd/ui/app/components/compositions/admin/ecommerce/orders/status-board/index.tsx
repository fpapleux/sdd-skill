"use client"

import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { OrderBoard } from "@/components/blocks/admin/ecommerce/orders/order-status-board"
export function Composition({
  board,
}: {
  board: ComponentProps<typeof OrderBoard>
}) {
  return (
    <AdminComposition id="ecommerce/orders/status-board">
      <OrderBoard {...board} />
    </AdminComposition>
  )
}
