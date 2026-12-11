"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { RecordCollection } from "@/components/compositions/admin/record-regions"
export function Composition({
  config,
  results,
}: {
  config: ComponentProps<typeof FormSection>
  results: ComponentProps<typeof RecordCollection>
}) {
  return (
    <AdminComposition id="payment-processor/developers/delivery-simulation">
      <FormSection {...config} />
      <RecordCollection {...results} />
    </AdminComposition>
  )
}
