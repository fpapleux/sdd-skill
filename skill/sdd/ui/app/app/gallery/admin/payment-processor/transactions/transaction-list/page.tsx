import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/transactions/transaction-list/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Transaction list"
      description="Find transactions by reference, status or processing date."
    >
      <GalleryStates subject="transactions records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
