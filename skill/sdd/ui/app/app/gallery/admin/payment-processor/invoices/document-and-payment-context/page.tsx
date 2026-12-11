import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/document-and-payment-context/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Document and payment context"
      description="Read the issued invoice with its payment method and settlement history."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
