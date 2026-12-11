import { DetailPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/original/settings/billing-and-plan-management/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DetailPage
      title="Billing and plan management"
      description="Review billing details, change plans and inspect included features."
    >
      <GalleryStates subject="billing and plan management">
        <Fixture />
      </GalleryStates>
    </DetailPage>
  )
}
