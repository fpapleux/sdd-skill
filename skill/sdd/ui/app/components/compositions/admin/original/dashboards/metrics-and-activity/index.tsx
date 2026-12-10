"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { ComparisonChart } from "@/components/blocks/admin/shared/comparison-chart-card"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  metrics,
  trend,
  recent,
}: {
  metrics: ComponentProps<typeof KpiStrip>
  trend: ComponentProps<typeof ComparisonChart>
  recent: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="original/dashboards/metrics-and-activity">
      <Stack>
        <KpiStrip {...metrics} />
        <ComparisonChart {...trend} />
        <RecordCollection {...recent} />
      </Stack>
    </AdminComposition>
  )
}
