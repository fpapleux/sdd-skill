import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/subscriptions/plan-detail/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Plan detail"
      description="Review Studio monthly subscribers, transactions, discounts and activity."
    >
      <GalleryStates subject="subscriptions records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
