"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  invoices,
}: {
  invoices: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/invoice-table">
      <RecordCollection {...invoices} />
    </AdminComposition>
  )
}
