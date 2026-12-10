import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/collections-workspace/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Collections workspace"
      description="Review an overdue invoice, apply a local adjustment and follow collection activity."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
