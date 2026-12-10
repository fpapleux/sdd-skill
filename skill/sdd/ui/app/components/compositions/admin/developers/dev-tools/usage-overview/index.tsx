"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Stack } from "@/components/layout"
import { Panel } from "@/components/blocks/admin/surfaces"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
export function Composition({
  period,
  metrics,
  breakdown,
}: {
  period: ComponentProps<typeof Panel>
  metrics: ComponentProps<typeof KpiStrip>
  breakdown: ComponentProps<typeof Breakdown>
}) {
  return (
    <AdminComposition id="developers/dev-tools/usage-overview">
      <Stack>
        <Panel {...period} />
        <KpiStrip {...metrics} />
        <Breakdown {...breakdown} />
      </Stack>
    </AdminComposition>
  )
}
