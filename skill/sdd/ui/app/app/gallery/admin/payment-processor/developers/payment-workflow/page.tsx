import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/developers/payment-workflow/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Payment workflow"
      description="Inspect a test payment as it passes through authorization and settlement."
    >
      <GalleryStates subject="developers records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
