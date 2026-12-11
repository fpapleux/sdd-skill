"use client"

import type { ReactNode, ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { CustomerControls } from "@/components/blocks/admin/ecommerce/customers/customer-filter-controls"
export function Composition({
  metrics,
  controls,
  cards,
}: {
  metrics: ComponentProps<typeof KpiStrip>
  controls: ComponentProps<typeof CustomerControls>
  cards: ReactNode
}) {
  return (
    <AdminComposition id="ecommerce/customers/customer-list">
      <KpiStrip {...metrics} />
      <CustomerControls {...controls} />
      {cards}
    </AdminComposition>
  )
}
