"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { SelectionPanes } from "@/components/blocks/admin/shared/selection-and-detail-panes"
export function Composition({
  endpoints,
}: {
  endpoints: ComponentProps<typeof SelectionPanes>
}) {
  return (
    <AdminComposition id="payment-processor/developers/webhook-setup">
      <SelectionPanes {...endpoints} />
    </AdminComposition>
  )
}
