import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/dashboard/account-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Account overview"
      description="Monitor available funds, processing volume and payment-method mix."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
