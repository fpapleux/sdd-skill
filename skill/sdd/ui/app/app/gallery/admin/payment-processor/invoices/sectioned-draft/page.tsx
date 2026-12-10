import { FormPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/invoices/sectioned-draft/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <FormPage
      title="Sectioned draft"
      description="Prepare the invoice in sender, client, line-item and settlement sections."
    >
      <GalleryStates subject="invoices records">
        <Fixture />
      </GalleryStates>
    </FormPage>
  )
}
