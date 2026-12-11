"use client"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { InvoiceDocument } from "@/components/compositions/admin/payment-processor/invoice-document"
import { HealthPanel } from "@/components/blocks/admin/shared/activity-and-health-panel"
import { Grid } from "@/components/layout"
export function Composition({
  document,
  payment,
}: {
  document: ComponentProps<typeof InvoiceDocument>
  payment: ComponentProps<typeof HealthPanel>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/document-and-payment-context">
      <Grid columns="main-aside">
        <InvoiceDocument {...document} />
        <HealthPanel {...payment} />
      </Grid>
    </AdminComposition>
  )
}
