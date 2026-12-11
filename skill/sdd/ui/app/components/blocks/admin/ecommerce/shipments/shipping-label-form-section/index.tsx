"use client"

import { Input } from "@/components/ui/input"
import { Textarea } from "@/components/ui/textarea"
import { FormField } from "@/components/patterns"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"

export function LabelSection({
  title,
  fields,
}: {
  title: string
  fields: {
    name: string
    label: string
    value?: string
    type?: "number" | "text" | "note"
  }[]
}) {
  return (
    <div data-block="ecommerce/shipments/shipping-label-form-section">
      <FormSection title={title}>
        {fields.map((f) => (
          <FormField key={f.name} name={f.name} label={f.label}>
            {f.type === "note" ? (
              <Textarea defaultValue={f.value} />
            ) : (
              <Input
                type={f.type ?? "text"}
                min={f.type === "number" ? "0.01" : undefined}
                step={f.type === "number" ? "any" : undefined}
                defaultValue={f.value}
              />
            )}
          </FormField>
        ))}
      </FormSection>
    </div>
  )
}
