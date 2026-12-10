import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/developers/delivery-simulation/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Delivery simulation"
      description="Configure a simulated webhook delivery and inspect the resulting attempts."
    >
      <GalleryStates subject="developers records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
