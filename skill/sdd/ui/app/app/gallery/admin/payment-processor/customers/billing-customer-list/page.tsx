import { ListPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/customers/billing-customer-list/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <ListPage
      title="Billing customer list"
      description="Compare billing customers by open balance, contact and plan."
    >
      <GalleryStates subject="customers records">
        <Fixture />
      </GalleryStates>
    </ListPage>
  )
}
