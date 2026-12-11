"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  health,
  subscriptions,
}: {
  health: ComponentProps<typeof KpiStrip>
  subscriptions: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/subscriptions/subscription-health">
      <KpiStrip {...health} />
      <RecordCollection {...subscriptions} />
    </AdminComposition>
  )
}
