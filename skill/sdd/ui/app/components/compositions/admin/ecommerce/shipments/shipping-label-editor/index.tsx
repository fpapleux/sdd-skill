"use client"

import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Form, type FormAction } from "@/components/patterns"
import { LabelSection } from "@/components/blocks/admin/ecommerce/shipments/shipping-label-form-section"
export function Composition({
  action,
  submitLabel,
  receipt,
  route,
  packageDetails,
  notes,
}: {
  action: FormAction
  submitLabel: string
  receipt?: string
  route: ComponentProps<typeof LabelSection>
  packageDetails: ComponentProps<typeof LabelSection>
  notes: ComponentProps<typeof LabelSection>
}) {
  return (
    <AdminComposition id="ecommerce/shipments/shipping-label-editor">
      <Form action={action} submitLabel={submitLabel}>
        <LabelSection {...route} />
        <LabelSection {...packageDetails} />
        <LabelSection {...notes} />
        <span role="status">{receipt}</span>
      </Form>
    </AdminComposition>
  )
}
