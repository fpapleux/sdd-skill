"use client"
import { DetailPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-detail/variant-focused-overview/fixture"
import { Badge } from "@/components/ui/badge"
export default function Page() {
  return (
    <Preview>
      <DetailPage
        title="Field folio"
        badge={<Badge>Published</Badge>}
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Variant-focused overview" },
        ]}
        actions={<FixtureActions mode="detail" productId="folio" />}
      >
        <Fixture />
      </DetailPage>
    </Preview>
  )
}
