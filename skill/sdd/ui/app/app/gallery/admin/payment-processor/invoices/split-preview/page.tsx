import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/split-preview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Split preview"
      description="Select an invoice and read its document while keeping the register visible."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
