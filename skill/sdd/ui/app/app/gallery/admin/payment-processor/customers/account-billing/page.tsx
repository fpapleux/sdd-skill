import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/customers/account-billing/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Account billing"
      description="Review a customer’s payment method alongside invoices and account balance."
    >
      <GalleryStates subject="customers records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
