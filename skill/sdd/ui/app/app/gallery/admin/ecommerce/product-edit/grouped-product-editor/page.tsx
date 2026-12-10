import { DetailPage } from "@/components/templates"
import {
  Preview,
  FixtureActions,
  type ProductRouteProps,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture from "@/components/compositions/admin/ecommerce/product-edit/grouped-product-editor/fixture"
export default async function Page({ searchParams }: ProductRouteProps) {
  const { product } = await searchParams
  return (
    <Preview productId={product}>
      <DetailPage
        title="Edit product"
        breadcrumbs={[
          { title: "Admin gallery", href: "/gallery/admin" },
          { title: "Grouped product editor" },
        ]}
        actions={<FixtureActions mode="edit" />}
      >
        <Fixture />
      </DetailPage>
    </Preview>
  )
}
