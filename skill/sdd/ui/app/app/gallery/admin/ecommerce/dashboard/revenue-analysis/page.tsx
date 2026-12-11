import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/dashboard/revenue-analysis/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage title="Revenue analysis">
      <GalleryStates subject="metrics">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
