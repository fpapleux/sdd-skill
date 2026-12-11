import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/shipments/shipment-queue/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
import Link from "next/link"
import { Button } from "@/components/ui/button"
export default function Page() {
  return (
    <ListPage
      title="Shipment queue"
      actions={
        <Button
          nativeButton={false}
          render={
            <Link href="/gallery/admin/ecommerce/shipments/shipping-label-editor" />
          }
        >
          Create label
        </Button>
      }
    >
      <GalleryStates subject="shipments">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
