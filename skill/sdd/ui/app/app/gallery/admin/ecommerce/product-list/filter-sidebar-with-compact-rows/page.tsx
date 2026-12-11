"use client"
import { ListPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-list/filter-sidebar-with-compact-rows/fixture"
export default function Page() {
  return (
    <Preview>
      <ListPage
        title="Product assortment"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Filter sidebar with compact rows" },
        ]}
        actions={<FixtureActions mode="list" />}
      >
        <Fixture />
      </ListPage>
    </Preview>
  )
}
