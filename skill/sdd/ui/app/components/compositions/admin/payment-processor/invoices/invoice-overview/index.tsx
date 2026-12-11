"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { KpiStrip } from "@/components/blocks/admin/shared/kpi-strip"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  metrics,
  invoices,
}: {
  metrics: ComponentProps<typeof KpiStrip>
  invoices: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/invoice-overview">
      <KpiStrip {...metrics} />
      <RecordCollection {...invoices} />
    </AdminComposition>
  )
}
