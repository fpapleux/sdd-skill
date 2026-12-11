import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/dashboard/performance-and-activity/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage title="Performance and activity">
      <GalleryStates subject="metrics">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
