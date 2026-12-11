import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/subscriptions/catalog-and-subscriber-table/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Catalog and subscriber table"
      description="Compare subscription plan, subscriber, recurring amount and next renewal."
    >
      <GalleryStates subject="subscriptions records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
