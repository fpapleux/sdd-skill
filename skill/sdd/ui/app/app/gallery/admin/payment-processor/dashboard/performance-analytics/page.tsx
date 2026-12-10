import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/payment-processor/dashboard/performance-analytics/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage
      title="Performance analytics"
      description="Compare conversion and payment volume across reporting periods and markets."
    >
      <GalleryStates subject="dashboard records">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
