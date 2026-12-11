"use client"
import { FormPage } from "@/components/templates"
import { Preview } from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-edit/product-setup-wizard/fixture"
export default function Page() {
  return (
    <Preview>
      <FormPage
        title="Product setup"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Product setup wizard" },
        ]}
      >
        <Fixture />
      </FormPage>
    </Preview>
  )
}
