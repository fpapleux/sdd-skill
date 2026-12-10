"use client"
import { Form } from "@/components/patterns"
import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
export function Composition({
  form,
  details,
  media,
  price,
  billing,
}: {
  form: Omit<ComponentProps<typeof Form>, "children">
  details: ComponentProps<typeof FormSection>
  media: ComponentProps<typeof FormSection>
  price: ComponentProps<typeof FormSection>
  billing: ComponentProps<typeof FormSection>
}) {
  return (
    <AdminComposition id="payment-processor/subscriptions/plan-editor">
      <Form {...form}>
        <FormSection {...details} />
        <FormSection {...media} />
        <FormSection {...price} />
        <FormSection {...billing} />
      </Form>
    </AdminComposition>
  )
}
