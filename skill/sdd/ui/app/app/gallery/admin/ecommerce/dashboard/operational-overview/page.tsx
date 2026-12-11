import { DashboardPage } from "@/components/templates"
import Fixture from "@/components/compositions/admin/ecommerce/dashboard/operational-overview/fixture"
import { GalleryStates } from "@/components/compositions/admin/gallery-states"
export default function Page() {
  return (
    <DashboardPage title="Store operations">
      <GalleryStates subject="metrics">
        <Fixture />
      </GalleryStates>
    </DashboardPage>
  )
}
