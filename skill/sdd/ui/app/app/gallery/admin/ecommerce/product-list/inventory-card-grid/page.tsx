"use client"
import { ListPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-list/inventory-card-grid/fixture"
export default function Page() {
  return (
    <Preview>
      <ListPage
        title="Inventory"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Inventory card grid" },
        ]}
        actions={<FixtureActions mode="list" />}
      >
        <Fixture />
      </ListPage>
    </Preview>
  )
}
