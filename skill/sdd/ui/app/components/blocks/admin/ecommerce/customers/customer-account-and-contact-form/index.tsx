"use client"

import { Input } from "@/components/ui/input"
import { FormField } from "@/components/patterns"
import { FormSection } from "@/components/blocks/admin/shared/form-section-card"
import { type Customer } from "@/components/blocks/admin/ecommerce/records"
import { LabelledSwitchField } from "@/components/blocks/admin/shared/labelled-switch-field"

export function AccountForm({
  customer: c,
  offers,
  onOffers,
}: {
  customer: Customer
  offers: boolean
  onOffers: (v: boolean) => void
}) {
  return (
    <div
      data-block="ecommerce/customers/customer-account-and-contact-form"
      className="grid gap-4"
    >
      <FormSection title="Account identity">
        <FormField name="name" label="Full name">
          <Input defaultValue={c.name} />
        </FormField>
      </FormSection>
      <FormSection title="Contact methods">
        <FormField name="email" label="Email">
          <Input type="email" defaultValue={c.email} />
        </FormField>
        <FormField name="phone" label="Phone">
          <Input type="tel" defaultValue={c.phone} />
        </FormField>
        <LabelledSwitchField
          label="Receive store updates"
          checked={offers}
          onChange={onOffers}
        />
      </FormSection>
    </div>
  )
}
