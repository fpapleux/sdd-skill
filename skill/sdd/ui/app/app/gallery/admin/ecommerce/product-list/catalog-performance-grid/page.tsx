"use client"
import { ListPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-list/catalog-performance-grid/fixture"
export default function Page() {
  return (
    <Preview>
      <ListPage
        title="Catalog performance"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Catalog performance grid" },
        ]}
        actions={<FixtureActions mode="list" />}
      >
        <Fixture />
      </ListPage>
    </Preview>
  )
}
