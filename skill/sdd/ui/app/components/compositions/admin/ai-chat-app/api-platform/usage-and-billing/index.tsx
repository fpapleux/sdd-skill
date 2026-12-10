"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Panel } from "@/components/blocks/admin/surfaces"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { Breakdown } from "@/components/blocks/admin/shared/breakdown-card"
export function Composition({
  period,
  metrics,
  activity,
}: {
  period: ComponentProps<typeof Panel>
  metrics: ComponentProps<typeof KpiStrip>
  activity: ComponentProps<typeof Breakdown>
}) {
  return (
    <AdminComposition id="ai-chat-app/api-platform/usage-and-billing">
      <Panel {...period} />
      <KpiStrip {...metrics} />
      <Breakdown {...activity} />
    </AdminComposition>
  )
}
