"use client"

import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { ShipmentControls } from "@/components/blocks/admin/ecommerce/shipments/shipment-filter-controls"
import { Panel } from "@/components/blocks/admin/surfaces"
export function Composition({
  controls,
  shipments,
}: {
  controls: ComponentProps<typeof ShipmentControls>
  shipments: ComponentProps<typeof Panel>
}) {
  return (
    <AdminComposition id="ecommerce/shipments/shipment-queue">
      <ShipmentControls {...controls} />
      <Panel {...shipments} />
    </AdminComposition>
  )
}
