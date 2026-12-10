"use client"

import { type ComponentProps } from "react"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
export function FulfillmentBreakdown(props: ComponentProps<typeof Breakdown>) {
  return (
    <div data-block="ecommerce/dashboard/fulfillment-breakdown">
      <Breakdown {...props} status />
    </div>
  )
}
