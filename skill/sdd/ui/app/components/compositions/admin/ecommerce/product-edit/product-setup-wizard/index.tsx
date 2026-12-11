"use client"
import type { ComponentProps } from "react"
import { ProductWizardStep } from "@/components/blocks/admin/ecommerce/products/product-wizard-step"
import { AdminComposition } from "@/components/compositions/admin/composition"
export function Composition(props: ComponentProps<typeof ProductWizardStep>) {
  return (
    <AdminComposition id="ecommerce/product-edit/product-setup-wizard">
      <ProductWizardStep {...props} />
    </AdminComposition>
  )
}
