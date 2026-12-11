import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/orders/order-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage title="Create order">
      <GalleryStates subject="orders">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
