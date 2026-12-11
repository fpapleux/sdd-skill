"use client"
import { PageHeader } from "@/components/templates/page-header"
import { Badge } from "@/components/ui/badge"
import {
  FixtureActions,
  usePreview,
} from "@/components/compositions/admin/ecommerce/preview"
import { useDemoProduct } from "@/components/compositions/admin/ecommerce/product-demo"
import { Composition } from "./index"
import { InformationFixture } from "@/components/compositions/admin/ecommerce/product-fixtures"
export default function Fixture() {
  return <InformationFixture Layout={Composition} />
}

export function ProductHeader() {
  const product = useDemoProduct()
  const ready = usePreview().state === "ready"
  return (
    <PageHeader
      title={ready ? product.name : "Product information and stock"}
      badge={ready && <Badge>{product.active ? "Published" : "Draft"}</Badge>}
      breadcrumbs={[
        { title: "Admin gallery", href: "/gallery/admin" },
        { title: "Product information and stock" },
      ]}
      actions={<FixtureActions mode="detail" productId={product.id} />}
    />
  )
}
