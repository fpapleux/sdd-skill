"use client"

import { type ComponentProps } from "react"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
export function CategoryBreakdown(props: ComponentProps<typeof Breakdown>) {
  return (
    <div data-block="ecommerce/dashboard/category-breakdown">
      <Breakdown {...props} />
    </div>
  )
}
