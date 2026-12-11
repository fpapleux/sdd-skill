"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  transactions,
}: {
  transactions: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/transactions/transaction-list">
      <RecordCollection {...transactions} />
    </AdminComposition>
  )
}
