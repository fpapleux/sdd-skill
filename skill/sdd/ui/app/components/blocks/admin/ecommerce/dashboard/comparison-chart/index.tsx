"use client"

import { type ComponentProps } from "react"
import { ComparisonChart } from "@/components/blocks/admin/shared/comparison-chart-card"
export function RevenueComparison(
  props: ComponentProps<typeof ComparisonChart>
) {
  return (
    <div data-block="ecommerce/dashboard/comparison-chart">
      <ComparisonChart {...props} />
    </div>
  )
}
