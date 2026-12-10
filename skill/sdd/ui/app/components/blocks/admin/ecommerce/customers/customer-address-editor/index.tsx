"use client"

import { Input } from "@/components/ui/input"
import { FormField } from "@/components/patterns"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { RepeatingFields } from "@/components/blocks/admin/shared/repeating-field-group"

export function AddressEditor({
  billing,
  addresses,
  onAdd,
  onRemove,
}: {
  billing: string
  addresses: { id: string; address: string }[]
  onAdd: () => void
  onRemove: (id: string) => void
}) {
  return (
    <div
      data-block="ecommerce/customers/customer-address-editor"
      className="grid gap-4"
    >
      <FormSection title="Billing address">
        <FormField name="billing" label="Billing street and city">
          <Input defaultValue={billing} />
        </FormField>
      </FormSection>
      <FormSection title="Shipping addresses">
        <RepeatingFields
          addLabel="Add shipping address"
          onAdd={onAdd}
          onRemove={onRemove}
          items={addresses.map((a, i) => ({
            id: a.id,
            label: "address " + (i + 1),
            field: (
              <FormField
                name={"ship-" + a.id}
                label={"Shipping address " + (i + 1)}
              >
                <Input defaultValue={a.address} />
              </FormField>
            ),
          }))}
        />
      </FormSection>
    </div>
  )
}
