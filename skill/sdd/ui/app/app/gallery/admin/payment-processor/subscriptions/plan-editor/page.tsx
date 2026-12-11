import { FormPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/subscriptions/plan-editor/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <FormPage
      title="Plan editor"
      description="Edit plan identity, artwork, recurring price and billing interval."
    >
      <GalleryStates subject="subscriptions records">
        <Fixture />
      </GalleryStates>
    </FormPage>
  )
}
