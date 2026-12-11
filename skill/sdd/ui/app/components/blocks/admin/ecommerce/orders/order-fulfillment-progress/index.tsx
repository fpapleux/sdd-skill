"use client"

import { type ComponentProps } from "react"
import { Panel } from "@/components/blocks/admin/surfaces"
import { Milestones } from "@/components/blocks/admin/shared/progress-milestones"
export function FulfillmentProgress(props: ComponentProps<typeof Milestones>) {
  return (
    <Panel
      id="ecommerce/orders/order-fulfillment-progress"
      title="Fulfillment progress"
    >
      <Milestones {...props} />
    </Panel>
  )
}
