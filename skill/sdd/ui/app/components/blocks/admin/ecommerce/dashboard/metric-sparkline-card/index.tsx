"use client"

import { type ComponentProps } from "react"
import { MetricCard } from "@/components/blocks/admin/shared/metric-card"
export function MetricSparkline(props: ComponentProps<typeof MetricCard>) {
  return (
    <div data-block="ecommerce/dashboard/metric-sparkline-card">
      <MetricCard {...props} />
    </div>
  )
}
