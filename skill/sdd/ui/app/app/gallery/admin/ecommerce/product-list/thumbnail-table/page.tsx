"use client"
import { ListPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-list/thumbnail-table/fixture"
export default function Page() {
  return (
    <Preview>
      <ListPage
        title="Product catalog"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Thumbnail table" },
        ]}
        actions={<FixtureActions mode="list" />}
      >
        <Fixture />
      </ListPage>
    </Preview>
  )
}
