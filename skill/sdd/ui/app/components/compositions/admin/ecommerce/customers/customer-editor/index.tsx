"use client"

import type { ComponentProps } from "react"
import { AdminComposition } from "@/components/compositions/admin/composition"
import { Form, type FormAction } from "@/components/patterns"
import { AccountForm } from "@/components/blocks/admin/ecommerce/customers/customer-account-and-contact-form"
import { AddressEditor } from "@/components/blocks/admin/ecommerce/customers/customer-address-editor"
import { SavedMethods } from "@/components/blocks/admin/ecommerce/customers/customer-saved-payment-methods"
export function Composition({
  action,
  submitLabel,
  receipt,
  account,
  addresses,
  payment,
}: {
  action: FormAction
  submitLabel: string
  receipt?: string
  account: ComponentProps<typeof AccountForm>
  addresses: ComponentProps<typeof AddressEditor>
  payment: ComponentProps<typeof SavedMethods>
}) {
  return (
    <AdminComposition id="ecommerce/customers/customer-editor">
      <Form action={action} submitLabel={submitLabel}>
        <AccountForm {...account} />
        <AddressEditor {...addresses} />
        <SavedMethods {...payment} />
        <span role="status">{receipt}</span>
      </Form>
    </AdminComposition>
  )
}
