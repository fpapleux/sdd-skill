"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  customers,
}: {
  customers: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/customers/billing-customer-list">
      <RecordCollection {...customers} />
    </AdminComposition>
  )
}
