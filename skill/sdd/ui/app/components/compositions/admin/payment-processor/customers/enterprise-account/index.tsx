"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import {
  FactPanel,
  RecordCollection,
} from "@/components/compositions/admin/record-regions"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
export function Composition({
  organization,
  metrics,
  units,
}: {
  organization: ComponentProps<typeof FactPanel>
  metrics: ComponentProps<typeof KpiStrip>
  units: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/customers/enterprise-account">
      <FactPanel {...organization} />
      <KpiStrip {...metrics} />
      <RecordCollection {...units} />
    </AdminComposition>
  )
}
