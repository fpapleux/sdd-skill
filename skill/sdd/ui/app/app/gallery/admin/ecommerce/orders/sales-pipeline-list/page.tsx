import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/orders/sales-pipeline-list/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
export default function Page() {
  return (
    <ListPage
      title="Sales pipeline"
      actions={
        <Button
          nativeButton={false}
          render={<Link href="/gallery/admin/ecommerce/orders/order-editor" />}
        >
          Create order
        </Button>
      }
    >
      <GalleryStates subject="orders">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
