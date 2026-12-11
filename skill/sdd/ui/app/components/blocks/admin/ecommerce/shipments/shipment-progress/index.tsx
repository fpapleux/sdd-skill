"use client"

import { type ComponentProps } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Milestones } from "@/components/blocks/admin/shared/progress-milestones"
export function ShipmentProgress(props: ComponentProps<typeof Milestones>) {
  return (
    <Panel
      id="ecommerce/shipments/shipment-progress"
      title="Shipment milestones"
    >
      <Milestones {...props} />
    </Panel>
  )
}
