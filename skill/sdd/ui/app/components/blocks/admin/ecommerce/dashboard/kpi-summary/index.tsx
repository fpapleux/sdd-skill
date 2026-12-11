"use client"

import { type ComponentProps } from "react"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
export function KpiSummary(props: ComponentProps<typeof KpiStrip>) {
  return (
    <div data-block="ecommerce/dashboard/kpi-summary">
      <KpiStrip {...props} />
    </div>
  )
}
