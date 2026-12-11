"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  subscriptions,
}: {
  subscriptions: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/subscriptions/catalog-and-subscriber-table">
      <RecordCollection {...subscriptions} />
    </AdminComposition>
  )
}
