import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/dashboard/live-operations/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Live operations"
      description="Follow payment events beside processor health, risk exceptions and routing."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
