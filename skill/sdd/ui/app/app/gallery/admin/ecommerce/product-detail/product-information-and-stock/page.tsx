import { DetailPage } from "@/components/templates"
import {
  Preview,
  type ProductRouteProps,
} from "@/components/compositions/admin/ecommerce/preview"
import Fixture, {
  ProductHeader,
} from "@/components/compositions/admin/ecommerce/product-detail/product-information-and-stock/fixture"
export default async function Page({ searchParams }: ProductRouteProps) {
  const { product } = await searchParams
  return (
    <Preview productId={product}>
      <DetailPage
        title="Product information and stock"
        header={<ProductHeader />}
      >
        <Fixture />
      </DetailPage>
    </Preview>
  )
}
