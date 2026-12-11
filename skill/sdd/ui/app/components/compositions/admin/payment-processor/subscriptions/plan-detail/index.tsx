"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FactPanel } from "@/components/compositions/admin/record-regions"
import { DetailNavigation } from "@/components/blocks/admin/shared/detail-navigation"
export function Composition({
  summary,
  details,
}: {
  summary: ComponentProps<typeof FactPanel>
  details: ComponentProps<typeof DetailNavigation>
}) {
  return (
    <AdminComposition id="payment-processor/subscriptions/plan-detail">
      <FactPanel {...summary} />
      <DetailNavigation {...details} />
    </AdminComposition>
  )
}
