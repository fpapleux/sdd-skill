"use client"

import { type ComponentProps } from "react"
import { Ranked } from "@/components/blocks/admin/shared/ranked-comparison"
export function ChannelPerformance(props: ComponentProps<typeof Ranked>) {
  return (
    <div data-block="ecommerce/dashboard/channel-performance">
      <Ranked {...props} />
    </div>
  )
}
