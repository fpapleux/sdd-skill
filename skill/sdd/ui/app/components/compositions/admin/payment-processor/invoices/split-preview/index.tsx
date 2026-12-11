"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { SelectionPanes } from "@/components/blocks/admin/shared/selection-and-detail-panes"
export function Composition({
  invoices,
}: {
  invoices: ComponentProps<typeof SelectionPanes>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/split-preview">
      <SelectionPanes {...invoices} />
    </AdminComposition>
  )
}
