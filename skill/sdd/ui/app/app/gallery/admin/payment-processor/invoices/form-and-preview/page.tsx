import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/form-and-preview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Form and preview"
      description="Edit invoice fields alongside a live document preview."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
