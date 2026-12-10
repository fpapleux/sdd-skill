"use client"
import { Form } from "@/components/patterns"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { InvoiceDocument } from "@/components/compositions/admin/payment-processor/invoice-document"
import { Grid, Stack } from "@/components/layout"
export function Composition({
  form,
  parties,
  items,
  settlement,
  preview,
}: {
  form: Omit<ComponentProps<typeof Form>, "children">
  parties: ComponentProps<typeof FormSection>
  items: ComponentProps<typeof FormSection>
  settlement: ComponentProps<typeof FormSection>
  preview: ComponentProps<typeof InvoiceDocument>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/form-and-preview">
      <Form {...form}>
        <Grid columns="main-aside">
          <Stack>
            <FormSection {...parties} />
            <FormSection {...items} />
            <FormSection {...settlement} />
          </Stack>
          <InvoiceDocument {...preview} />
        </Grid>
      </Form>
    </AdminComposition>
  )
}
