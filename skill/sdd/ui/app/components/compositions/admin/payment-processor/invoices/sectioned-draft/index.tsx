"use client"
import { Form } from "@/components/patterns"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { Stack } from "@/components/layout"
export function Composition({
  form,
  parties,
  items,
  settlement,
}: {
  form: Omit<ComponentProps<typeof Form>, "children">
  parties: ComponentProps<typeof FormSection>
  items: ComponentProps<typeof FormSection>
  settlement: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="payment-processor/invoices/sectioned-draft">
      <Form {...form}>
        <Stack>
          <FormSection {...parties} />
          <FormSection {...items} />
          <FormSection {...settlement} />
        </Stack>
      </Form>
    </AdminComposition>
  )
}
